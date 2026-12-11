"""GĐ 1 – PDF -> Markdown theo trang. Chỉ xử lý tài liệu status=NEW (chạy lại không làm lại).

    python tools/extract.py --session S01 --doc-id a1b2c3d4e5f6 --doc-id ...   # file cụ thể
    python tools/extract.py --session S01 --group 01_VEICHI --limit 5
    python tools/extract.py --session S02 --workers 20                          # toàn bộ NEW
    python tools/extract.py --dry-run                                           # chỉ liệt kê
    python tools/extract.py --session S01 --redo --doc-id ...                   # làm lại file đã EXTRACTED

Đầu ra cho mỗi tài liệu (10_processed/text/<group>/):
  <doc_id>.md    Markdown, mỗi trang mở đầu bằng   <!-- page: N -->
  <doc_id>.json  metadata: số trang, ký tự/trang, trang scan, trang lỗi font, mục lục PDF (toc), ngôn ngữ
Registry: NEW -> EXTRACTED (note ghi needs_ocr / garbled nếu có), hoặc ERROR.

Tài liệu dài được chia thành phần PART_PAGES trang để nhiều CPU cùng xử lý; ghép lại khi đủ phần.
"""
from __future__ import annotations

import argparse
import collections
import contextlib
import io
import json
import multiprocessing as mp
import pathlib
import re
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import ROOT, TESSDATA, load_registry, lp, now_utc, save_registry  # noqa: E402

OUT = ROOT / "10_processed" / "text"
EXTRACTOR = "pymupdf4llm-0.3.4/pymupdf-1.28.2/tesseract-5.4 v3"
PART_PAGES = 60            # pages per worker job
BATCH = 15                 # pages per pymupdf4llm call; on failure fall back page-by-page
GRAPHICS_LIMIT = 4000      # pages with more vector paths (big ladder drawings) -> plain text
HDR_SAMPLE = 80            # pages sampled to learn heading font sizes (same sample for every part)
SCAN_MIN_CHARS = 40        # less text than this + an image => scanned page
GARBLED_RATIO = 0.30       # share of odd characters above which page text is "garbled"
OCR_DPI = 300
OCR_MIN_CHARS = 150        # OCR result kept only if it looks like real text
OCR_MIN_WORD_RATIO = 0.55
OCR_LANG = {"en": "eng", "zh": "chi_sim+eng", "ja": "jpn+eng", "vi": "vie+eng"}

CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")
VI = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
ODD = re.compile(r"[�\u0000-\u0008\u000e-\u001f-]")
COLN = re.compile(r"^Col\d+$")


# ------------------------------------------------------------------ markdown cleanup
def _split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def clean_table(lines: list[str]) -> list[str]:
    rows = [_split_row(l) for l in lines]
    sep_idx = next((i for i, r in enumerate(rows) if r and all(re.fullmatch(r":?-{3,}:?", c or "---") for c in r)), None)
    body = [r for i, r in enumerate(rows) if i != sep_idx]
    cleaned = []
    for r in body:
        r = ["" if COLN.match(c) else c for c in r]
        # merged cells are repeated by the extractor: keep the first, blank the copies (keeps columns aligned)
        r = [c if i == 0 or c != r[i - 1] else "" for i, c in enumerate(r)]
        if any(r):
            cleaned.append(r)
    if not cleaned:
        return []
    ncol = max(len(r) for r in cleaned)
    # drop columns empty in every row
    keep = [j for j in range(ncol) if any(j < len(r) and r[j] for r in cleaned)]
    cleaned = [[r[j] if j < len(r) else "" for j in keep] for r in cleaned]
    cells = [c for r in cleaned for c in r]
    filled = [c for c in cells if c]
    # junk (timing charts, drawings): almost nothing filled, or a single column -> plain text
    if len(cleaned) < 2 or len(keep) < 2 or len(filled) / max(len(cells), 1) < 0.15:
        seen, out = set(), []
        for c in filled:
            t = c.replace("<br>", " ").strip()
            if t and t not in seen:
                seen.add(t)
                out.append(t)
        return [" ".join(out)] if out else []
    out = ["|" + "|".join(cleaned[0]) + "|", "|" + "|".join(["---"] * len(keep)) + "|"]
    out += ["|" + "|".join(r) + "|" for r in cleaned[1:]]
    return out


def clean_md(text: str) -> str:
    lines, out, buf = text.splitlines(), [], []
    for line in lines + [""]:
        if line.lstrip().startswith("|"):
            buf.append(line)
            continue
        if buf:
            out.extend(clean_table(buf))
            buf = []
        out.append(line.rstrip())
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


# ------------------------------------------------------------------ per-page analysis
def page_flags(page, plain: str) -> tuple[bool, bool]:
    n = len(plain.strip())
    scanned = n < SCAN_MIN_CHARS and bool(page.get_images(full=False))
    garbled = n >= SCAN_MIN_CHARS and len(ODD.findall(plain)) / n > GARBLED_RATIO
    return scanned, garbled


def detect_lang(text: str) -> str:
    sample = text[:200_000]
    letters = sum(c.isalpha() for c in sample) or 1
    if len(CJK.findall(sample)) / letters > 0.15:
        jp = len(re.findall(r"[぀-ヿ]", sample))
        return "ja" if jp > 50 else "zh"
    if len(VI.findall(sample)) / letters > 0.02:
        return "vi"
    return "en"


def ocr_page(page, lang: str) -> str:
    """OCR one page; returns "" when the result looks like noise (drawings, diagrams)."""
    try:
        tp = page.get_textpage_ocr(language=lang, dpi=OCR_DPI, full=True, tessdata=str(TESSDATA))
        txt = page.get_text(textpage=tp)
    except Exception:  # noqa: BLE001
        return ""
    toks = txt.split()
    if not toks:
        return ""
    if lang.startswith(("chi", "jpn")):
        good = len(CJK.findall(txt)) + sum(1 for t in toks if re.fullmatch(r"[A-Za-z]{3,}[.,:;)]?", t))
        ok = len(txt.strip()) >= OCR_MIN_CHARS // 3 and good / max(len(toks), 1) >= 0.3
    else:
        words = sum(1 for t in toks if re.fullmatch(r"[(\[]?[A-Za-zÀ-ỹ]{2,}[.,:;)\]]?", t))
        ok = len(txt.strip()) >= OCR_MIN_CHARS and words / len(toks) >= OCR_MIN_WORD_RATIO
    return txt if ok else ""


def md_pages(doc, idxs: list[int], hdr) -> dict[int, str]:
    """pymupdf4llm markdown for the given pages; returns {} for pages it could not do."""
    import pymupdf4llm
    out: dict[int, str] = {}
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            chunks = pymupdf4llm.to_markdown(doc, pages=idxs, page_chunks=True, show_progress=False,
                                             hdr_info=hdr, graphics_limit=GRAPHICS_LIMIT)
            for c in chunks:
                out[int(c["metadata"]["page"]) - 1] = c["text"]
        except Exception:  # noqa: BLE001
            if len(idxs) > 1:
                for i in idxs:
                    out.update(md_pages(doc, [i], hdr))
    return out


# ------------------------------------------------------------------ Office (pptx / docx)
OFFICE_EXTS = {".pptx", ".docx"}
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "dc": "http://purl.org/dc/elements/1.1/",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def _rels(z, part: str) -> dict[str, str]:
    import posixpath
    import xml.etree.ElementTree as ET
    d, f = posixpath.split(part)
    rp = f"{d}/_rels/{f}.rels"
    if rp not in z.namelist():
        return {}
    out = {}
    for r in ET.fromstring(z.read(rp)).findall("rel:Relationship", NS):
        out[r.get("Id")] = posixpath.normpath(posixpath.join(d, r.get("Target")))
    return out


def _pptx_pages(z) -> list[str]:
    import xml.etree.ElementTree as ET
    pres = ET.fromstring(z.read("ppt/presentation.xml"))
    rels = _rels(z, "ppt/presentation.xml")
    slides = [rels[s.get(f"{{{NS['r']}}}id")] for s in pres.findall("p:sldIdLst/p:sldId", NS)]
    pages = []
    for sp in slides:
        def paras(part):
            root = ET.fromstring(z.read(part))
            return [t for t in ("".join(x.text or "" for x in para.iter(f"{{{NS['a']}}}t")).strip()
                                for para in root.iter(f"{{{NS['a']}}}p")) if t]
        lines = paras(sp)
        if lines:
            lines[0] = "## " + lines[0]          # first text box is normally the slide title
        notes = [t for k, t in _rels(z, sp).items() if "notesSlide" in t]
        if notes:
            nl = [l for l in paras(notes[0]) if not l.isdigit()]
            if nl:
                lines += ["", "**Notes:** " + " ".join(nl)]
        pages.append("\n".join(lines))
    return pages


def _docx_pages(z) -> list[str]:
    import xml.etree.ElementTree as ET
    W = f"{{{NS['w']}}}"
    body = ET.fromstring(z.read("word/document.xml")).find("w:body", NS)
    pages, cur = [], []

    def ptext(p):
        return "".join(t.text or "" for t in p.iter(W + "t")).strip()

    for el in body:
        if el.tag == W + "p":
            if el.find(f".//{W}br[@{W}type='page']") is not None or el.find(f".//{W}lastRenderedPageBreak") is not None:
                if cur:
                    pages.append("\n".join(cur))
                    cur = []
            t = ptext(el)
            if not t:
                continue
            st = el.find("w:pPr/w:pStyle", NS)
            m = re.match(r"(?i)heading\s*(\d)", st.get(W + "val", "")) if st is not None else None
            cur.append(("#" * int(m.group(1)) + " " + t) if m else t)
        elif el.tag == W + "tbl":
            rows = [["".join(ptext(p) for p in c.iter(W + "p")).replace("|", "/") for c in r.findall("w:tc", NS)]
                    for r in el.findall("w:tr", NS)]
            if rows:
                ncol = max(len(r) for r in rows)
                rows = [r + [""] * (ncol - len(r)) for r in rows]
                cur += ["|" + "|".join(rows[0]) + "|", "|" + "|".join(["---"] * ncol) + "|"]
                cur += ["|" + "|".join(r) + "|" for r in rows[1:]]
    if cur:
        pages.append("\n".join(cur))
    return pages


def extract_office(doc_id: str, relpath: str, ext: str) -> dict:
    import zipfile
    import xml.etree.ElementTree as ET
    t0 = time.time()
    res = {"doc_id": doc_id, "start": 0, "ok": False}
    try:
        with zipfile.ZipFile(lp(ROOT / relpath)) as z:
            pages = _pptx_pages(z) if ext == ".pptx" else _docx_pages(z)
            meta = {}
            if "docProps/core.xml" in z.namelist():
                core = ET.fromstring(z.read("docProps/core.xml"))
                for k in ("title", "creator", "subject"):
                    e = core.find(f"dc:{k}", NS)
                    if e is not None and (e.text or "").strip():
                        meta[k] = e.text.strip()
        toc = [[1, b.splitlines()[0][3:], i + 1] for i, b in enumerate(pages) if b.startswith("## ")]
        res.update(ok=True, total=len(pages), ocr_lang="", seconds=time.time() - t0,
                   plain_sample="".join(pages)[:40_000], toc=toc, pdf_metadata=meta,
                   pages=[{"n": i + 1, "body": clean_md(b), "scan": False, "garbled": False, "fb": False}
                          for i, b in enumerate(pages)])
    except Exception as e:  # noqa: BLE001
        res["error"] = f"{type(e).__name__}: {e}"[:200]
    return res


def extract_part(job: tuple[str, str, int, int, str]) -> dict:
    """Worker: pages [start, end) of one document. Returns texts + flags, writes nothing.
    ocr_lang: "" = no OCR, "auto" = from the document's text language, or a tesseract code like "vie+eng"."""
    doc_id, relpath, start, end, ocr_lang = job
    if ocr_lang.startswith("office:"):
        return extract_office(doc_id, relpath, ocr_lang[7:])
    import pymupdf
    import pymupdf4llm
    t0 = time.time()
    res = {"doc_id": doc_id, "start": start, "ok": False}
    try:
        doc = pymupdf.open(lp(ROOT / relpath))
        n = doc.page_count
        end = min(end, n)
        step = max(1, n // HDR_SAMPLE)
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                hdr = pymupdf4llm.IdentifyHeaders(doc, pages=list(range(0, n, step))[:HDR_SAMPLE])
            except Exception:  # noqa: BLE001
                hdr = None
        plain = {i: doc[i].get_text() for i in range(start, end)}
        md: dict[int, str] = {}
        for s in range(start, end, BATCH):
            md.update(md_pages(doc, list(range(s, min(s + BATCH, end))), hdr))
        if ocr_lang == "auto":
            sample = "".join(plain.values())
            if len(sample.strip()) < 2000:   # part mostly scanned: look at the start of the document
                sample += "".join(doc[k].get_text() for k in range(min(n, 30)))
            ocr_lang = OCR_LANG.get(detect_lang(sample), "eng")
        pages = []
        for i in range(start, end):
            page = doc[i]
            sc, ga = page_flags(page, plain[i])
            body = clean_md(md.get(i, ""))
            fb = ocr = False
            if len(body) < 0.5 * len(plain[i].strip()):   # markdown lost text -> plain text
                body, fb = clean_md(plain[i]), bool(plain[i].strip())
            if sc and ocr_lang:
                txt = ocr_page(page, ocr_lang)
                if txt:
                    body, ocr = clean_md(txt), True
            pages.append({"n": i + 1, "body": body, "scan": sc, "garbled": ga, "fb": fb, "ocr": ocr})
        res.update(ok=True, total=n, pages=pages, ocr_lang=ocr_lang, plain_sample="".join(plain.values())[:40_000],
                   seconds=time.time() - t0)
        if start == 0:
            res["toc"] = [[lvl, title, page] for lvl, title, page in doc.get_toc(simple=True)]
            res["pdf_metadata"] = {k: v for k, v in (doc.metadata or {}).items() if v}
        doc.close()
    except Exception as e:  # noqa: BLE001
        res["error"] = f"{type(e).__name__}: {e}"[:200]
    return res


# ------------------------------------------------------------------ assemble & register
def assemble(row: dict, parts: list[dict]) -> dict:
    parts.sort(key=lambda p: p["start"])
    pages = [pg for p in parts for pg in p["pages"]]
    first = parts[0]
    n = first["total"]
    head = f"---\ndoc_id: {row['doc_id']}\nsource: {row['path']}\npages: {n}\n---\n"
    text = head + "".join(f"\n<!-- page: {pg['n']} -->\n{pg['body']}\n" for pg in pages)
    chars = [len(pg["body"]) for pg in pages]
    meta = {
        "doc_id": row["doc_id"], "source": row["path"], "pages": n, "extractor": EXTRACTOR,
        "extracted_utc": now_utc(), "cpu_seconds": round(sum(p["seconds"] for p in parts), 1),
        "lang": detect_lang("".join(p["plain_sample"] for p in parts)), "total_chars": sum(chars),
        "chars_per_page": chars,
        "scanned_pages": [pg["n"] for pg in pages if pg["scan"]],
        "garbled_pages": [pg["n"] for pg in pages if pg["garbled"]],
        "plain_fallback_pages": [pg["n"] for pg in pages if pg["fb"]],
        "ocr_pages": [pg["n"] for pg in pages if pg.get("ocr")],
        "ocr_lang": parts[0].get("ocr_lang", ""),
        "empty_pages": [pg["n"] for pg in pages if not pg["body"]],
        "toc": first.get("toc", []), "pdf_metadata": first.get("pdf_metadata", {}),
    }
    outdir = OUT / row["group"]
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"{row['doc_id']}.md").write_text(text, encoding="utf-8")
    (outdir / f"{row['doc_id']}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return meta


def doc_note(meta: dict) -> str:
    n, sc, ga = meta["pages"], len(meta["scanned_pages"]), len(meta["garbled_pages"])
    oc = len(meta.get("ocr_pages", []))
    notes = []
    if n and (sc - oc) / n > 0.5:
        notes.append(f"needs_ocr({sc - oc}/{n})")
    elif sc:
        notes.append(f"scan_pages={sc}")
    if oc:
        notes.append(f"ocr_pages={oc}")
    if ga:
        notes.append(f"garbled_pages={ga}")
    return " ".join(notes)


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", default="manual")
    ap.add_argument("--doc-id", action="append", default=[])
    ap.add_argument("--group")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--ocr-lang", default="auto",
                    help='OCR cho trang scan: auto (theo ngon ngu tai lieu), none, hoac ma tesseract VD "vie+eng"')
    ap.add_argument("--redo", action="store_true", help="also re-extract docs already EXTRACTED")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    reg = load_registry()
    ok_status = {"NEW", "EXTRACTED"} if args.redo else {"NEW"}
    todo = [r for r in reg if r["status"] in ok_status and (r["ext"] == ".pdf" or r["ext"] in OFFICE_EXTS)]
    if args.doc_id:
        todo = [r for r in todo if r["doc_id"] in set(args.doc_id)]
    elif args.redo:
        print("--redo can --doc-id (tranh lam lai ca kho)")
        return 1
    if args.group:
        todo = [r for r in todo if r["group"] == args.group]
    todo.sort(key=lambda r: -int(r["pages"] or 0))   # big first -> better load balance
    if args.limit:
        todo = todo[: args.limit]
    total_pages = sum(int(r["pages"] or 0) for r in todo)
    print(f"Can trich xuat: {len(todo)} file, {total_pages} trang, workers={args.workers}")
    if args.dry_run or not todo:
        for r in todo[:50]:
            print(f"  {r['doc_id']}  {r['pages']:>5s}p  {r['path']}")
        return 0

    by_id = {r["doc_id"]: r for r in todo}
    jobs, need = [], {}
    for r in todo:
        if r["ext"] in OFFICE_EXTS:
            need[r["doc_id"]] = 1
            jobs.append((r["doc_id"], r["path"], 0, 1, "office:" + r["ext"]))
            continue
        n = int(r["pages"] or 1)
        starts = list(range(0, n, PART_PAGES)) or [0]
        need[r["doc_id"]] = len(starts)
        ocr = "" if args.ocr_lang == "none" else args.ocr_lang
        jobs += [(r["doc_id"], r["path"], s, s + PART_PAGES, ocr) for s in starts]
    got: dict[str, list[dict]] = collections.defaultdict(list)
    failed: dict[str, str] = {}

    t0, done, pages_done, since_save = time.time(), 0, 0, 0
    ctx = mp.get_context("spawn")
    with ctx.Pool(args.workers, maxtasksperchild=30) as pool:
        for res in pool.imap_unordered(extract_part, jobs):
            did = res["doc_id"]
            if not res["ok"]:
                failed[did] = res["error"]
            got[did].append(res)
            if len(got[did]) < need[did]:
                continue
            row = by_id[did]
            done += 1
            row["session"] = args.session
            note_old = re.sub(r"\s*\|?\s*(needs_ocr\S*|scan_pages=\d+|ocr_pages=\d+|garbled_pages=\d+|extract: .*)", "", row["note"]).strip(" |")
            if did in failed:
                row["status"] = "ERROR"
                row["note"] = " | ".join(x for x in [note_old, "extract: " + failed[did]] if x)
                print(f"[{done}/{len(todo)}] ERR {did} {failed[did]}", flush=True)
            else:
                meta = assemble(row, got[did])
                pages_done += meta["pages"]
                row["status"] = "EXTRACTED"
                row["lang"] = meta["lang"]
                row["pages"] = row["pages"] or str(meta["pages"])
                note = doc_note(meta)
                row["note"] = " | ".join(x for x in [note_old, note] if x)
                print(f"[{done}/{len(todo)}] OK  {did} {meta['pages']}p cpu={meta['cpu_seconds']}s "
                      f"lang={meta['lang']} fb={len(meta['plain_fallback_pages'])} ocr={len(meta['ocr_pages'])} {note}  {row['path'][-60:]}",
                      flush=True)
            del got[did]
            since_save += 1
            if since_save >= 10:          # checkpoint: an interrupted run keeps finished work
                save_registry(reg)
                since_save = 0
    save_registry(reg)
    dt = time.time() - t0
    print(f"Xong {done} file, {pages_done} trang trong {dt:.0f}s ({pages_done / max(dt, 1):.1f} trang/s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

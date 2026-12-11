"""GĐ 2.1 – Tự phân loại tài liệu + chống trùng lớp 2 và 3. Chạy lại an toàn (ghi đè kết quả đoán).

    python tools/classify.py --session S03            # phân loại + OLD_REV + đề xuất gần trùng
    python tools/classify.py --dry-run                # chỉ in thống kê

Điền vào registry: title, vendor, family, doc_type, doc_code, revision (chỉ cho file EXTRACTED / OLD_REV).
  Lớp 2: cùng doc_code, khác revision -> bản cũ: status OLD_REV, dup_of = doc_id bản mới nhất.
  Lớp 3: gần trùng nội dung (cụm 5 từ) -> tracking/near_dups.csv (CHỈ đề xuất, GĐ 2.2 xác nhận).
Trạng thái CLASSIFIED chỉ được gán ở GĐ 2.2 sau khi rà soát (tracking/classification_review.csv).
Cột `rule` trong file review cho biết luật nào đã quyết định doc_type/family (để rà soát nhanh).
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import pathlib
import re
import sys
import zlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import ROOT, TRACKING, load_registry, save_registry  # noqa: E402

TEXT = ROOT / "10_processed" / "text"
MANIFEST = TRACKING / "download_logs" / "manifest.csv"
REVIEW = TRACKING / "classification_review.csv"
NEAR = TRACKING / "near_dups.csv"
ACTIVE = {"EXTRACTED", "CLASSIFIED", "OLD_REV"}

# ------------------------------------------------------------------ vendor
GROUP_VENDOR = {
    "01_VEICHI": "veichi", "02_MITSUBISHI": "mitsubishi", "03_SIEMENS": "siemens", "04_OMRON": "omron",
    "05_DELTA": "delta", "06_ROCKWELL": "rockwell", "09_PANASONIC": "panasonic", "12_INOVANCE": "inovance",
    "14_AUTOMATIONDIRECT": "automationdirect", "15_CoDeSys": "codesys", "16_BECKHOFF": "beckhoff",
    "17_PLCOPEN": "plcopen", "19_HMI": "weintek", "22_VIETNAM": "generic",
}
CONTENT_VENDOR = [  # for mixed groups (communication, textbooks, projects)
    ("modbus", r"\bmodbus\b"), ("semi", r"\bSEMI E\d+"), ("rockwell", r"RSLogix|Studio ?5000|Allen[- ]Bradley|ControlLogix|CompactLogix|Micro8\d0"),
    ("siemens", r"\bTIA Portal\b|\bSIMATIC\b|\bS7-1[25]00\b"), ("beckhoff", r"TwinCAT|Beckhoff"),
    ("codesys", r"CODESYS|CoDeSys"), ("openplc", r"OpenPLC"), ("automationdirect", r"AutomationDirect|CLICK PLC|Do-more"),
    ("mitsubishi", r"MELSEC|GX Works"), ("plcopen", r"PLCopen"),
]

# ------------------------------------------------------------------ family (first match wins)
FAMILY = {
    "mitsubishi": [("iQ-F/FX5", r"FX5|iQ-F"), ("FX3", r"FX3[SGUC]|FX3U"), ("WinCPU", r"Q10WCPU|MELSECWinCPU"),
                   ("FX1/FX2", r"FX1[SN_]|FX2N|FX2C"), ("FX0/FX", r"FX0|FX ?SERIES|FXCPU|\bFX\b"),
                   ("F-series", r"MELSEC ?F\b|F-20M|F1 ?SERIES|F,F1,F2"), ("iQ-R", r"iQ-R|\bR\d{2}(EN)?CPU"),
                   ("L", r"MELSEC-L|\bL\d{2}CPU"), ("Q", r"MELSEC-Q|QCPU|\bQ\d{1,2}[A-Z]|Q series|\bQA"),
                   ("A/AnS", r"\bAnS\b|\bA\dS|\bA6")],
    "siemens": [("S7-1200/1500", r"S7-1200\s*/\s*1500|1200/1500"), ("S7-1500", r"S7-1500"), ("S7-1200", r"S7-1200"),
                ("S7-200 SMART", r"S7-200 SMART"), ("S7-300/400", r"S7-[34]00"), ("SCE", r"\bSCE\b")],
    "omron": [("CP1E", r"CP1E"), ("CP1H/CP1L", r"CP1[HL]"), ("NJ/NX", r"\bN[JX]\d")],
    "panasonic": [("FPWIN Pro", r"FPWIN ?Pro"), ("FP7", r"FP7"), ("FP0H", r"FP0H"), ("FP0R", r"FP0R"),
                  ("FP-X", r"FP-X"), ("FP-Sigma", r"FP-?Σ|FP-Sigma"), ("sensor/other", r"[Ss]ensor|Cloud|MINAS")],
    "automationdirect": [("BRX/Do-more", r"\bBRX\b|Do-more|\bBX-"), ("CLICK", r"CLICK"),
                         ("Productivity", r"Productivity ?\d"), ("DL205", r"DL ?205|H2-"), ("DL405", r"DL ?405|D4-"),
                         ("DL05/06", r"DL ?0[56]"), ("DL350", r"DL ?350"), ("DirectSOFT", r"DirectSOFT"),
                         ("KEPDirect", r"KEPDirect"), ("WinPLC", r"WinPLC")],
    "veichi": [("VC5", r"VC5"), ("VC1/VC series", r"VC\d|VC Series|VC-"), ("VH", r"VH[26]00")],
    "inovance": [("H3U", r"H3U"), ("Easy", r"Easy\d{3}"), ("AM600", r"AM600")],
    "plcopen": [("Motion", r"[Mm]otion"), ("Safety", r"[Ss]afety"), ("XML", r"\bXML\b"), ("OPC UA", r"OPC ?UA"),
                ("IEC 61131-3", r"61131")],
    "modbus": [("Modbus", r".")],
}

# ------------------------------------------------------------------ doc_type (first match wins)
DOC_TYPES = [
    ("errata", r"\bErrata\b"),
    ("programming", r"programming manual|instructions? reference|instruction(s)? (set|edition|list)|structured programming|"
                    r"programming guideline|basic & applied|application instruction|program design|PID control|"
                    r"function blocks?|programming|instructions? manual.*(F1|F,F1)"),
    ("motion", r"positioning|motion control|\bservo\b|pulse output|\bMINAS\b"),
    ("communication", r"communication|ethernet|modbus|cc-link|profinet|ethercat|rs-?485|rs-?232|\bserial\b|network|"
                      r"connection guide|protocol|eNET"),
    ("io_module", r"analog|temperature|thermocouple|\b\d(AD|DA|PT|TC)\b|input module|output module|i/o (expansion )?module|"
                  r"expansion module|high-speed counter|relay terminal|special function block"),
    ("software", r"GX Works|GX Developer|TIA Portal|DirectSOFT|KEPDirect|FPWIN|DataWorx|support tool|software|"
                 r"setup procedure|recovery procedure|windows"),
    ("hardware", r"hardware|user'?s manual|user manual|user guide|system manual|installation|base unit|power supply|"
                 r"battery|terminal block|bracket|cpu module|before using the product|product guide|memory card|"
                 r"adapter|holder|precaution list|wiring"),
    ("safety_notice", r"safety guidelines|precaution"),
    ("datasheet", r"data ?sheet|leaflet|catalog|datenblatt|specifications"),
]
GROUP_TYPE = {"20_TEXTBOOKS": "textbook", "18_COMMUNICATION": "spec_standard"}

# ------------------------------------------------------------------ doc codes
MIT_PATTERNS = [
    (re.compile(r"\b(JY99\dD\d{5})[\s-]?([A-Z]{1,2})\b"), lambda m: (m.group(1), m.group(2))),
    (re.compile(r"\b(SH|IB)\s?\(NA\)\s?-?\s?(\d{6,7})(ENG)?-([A-Z]{1,2})\b"), lambda m: (f"{m.group(1)}-{m.group(2)}", m.group(4))),
    (re.compile(r"\bBCN-P(\d{4}(?:-\d{4})?)-([A-Z]{1,2})\b"), lambda m: (f"BCN-P{m.group(1)}", m.group(2))),
]
MIT_FILE = [
    (re.compile(r"^j?(y99\dd\d{5}|z990d\d{5})([a-z]{1,2})?(?:_|$)"),
     lambda m: ("J" + m.group(1).upper(), (m.group(2) or "").upper())),
    (re.compile(r"^(sh|ib)(\d{6,7})(?:eng?|e)([a-z]{1,2})(?:_|$)"), lambda m: (f"{m.group(1).upper()}-{m.group(2)}", m.group(3).upper())),
    (re.compile(r"^bcnp(\d{4})(\d{4})?e([a-z]{1,2})(?:_|$)", re.I),
     lambda m: (f"BCN-P{m.group(1)}" + (f"-{m.group(2)}" if m.group(2) else ""), m.group(3).upper())),
]
OMRON = re.compile(r"Cat\. ?No\. ?([A-Z]\d{3,4}-E\d)-(\d{2})")
SIEMENS = re.compile(r"\b(A5E\d{8})-([A-Z]{2})\b")
VERSION = re.compile(r"[-_ ]v(\d+(?:\.\d+)+)", re.I)


def rev_key(rev: str) -> tuple:
    """A < B < ... < Z < AA < AB ; numeric revisions compare as numbers; versions 1.2 < 1.10."""
    if not rev:
        return (0,)
    if re.fullmatch(r"\d+(\.\d+)*", rev):
        return (1, *map(int, rev.split(".")))
    return (2, len(rev), rev)


def first_match(rules, text: str) -> tuple[str, str]:
    for name, pat in rules:
        if re.search(pat, text, re.I if pat.islower() or "(?i)" in pat else 0):
            return name, pat
    return "", ""


def search_ci(rules, text):
    for name, pat in rules:
        if re.search(pat, text, re.I):
            return name, pat
    return "", ""


def load_manifest_urls() -> dict[str, str]:
    """file name -> source URL (from the original download log)."""
    out = {}
    if MANIFEST.exists():
        for r in csv.DictReader(open(MANIFEST, encoding="utf-8-sig")):
            out[pathlib.PureWindowsPath(r["path"]).name.lower()] = r["url"]
    return out


def doc_pages(md: str) -> list[str]:
    return re.split(r"<!-- page: \d+ -->", md)[1:]


def classify(row: dict, meta: dict, pages: list[str], urls: dict[str, str]) -> dict:
    name = row["path"].split("/")[-1]
    stem = name.rsplit(".", 1)[0].lower()
    group = row["group"]
    head = "\n".join(pages[:2])[:6000]
    tail = "\n".join(pages[-3:])[-6000:]
    title = (meta.get("pdf_metadata", {}).get("title") or "").strip()
    if not title or re.search(r"\.(cdr|qxd)|^PowerPoint Presentation$|^document$", title, re.I):
        m = re.search(r"^#{1,4} \**(.+?)\**$", head, re.M)
        title = m.group(1).strip("* ") if m else (head.strip().splitlines() or [""])[0][:120]
    title = re.sub(r"\s+", " ", title)[:150]
    probe = f"{title}\n{name}\n{head}"
    out = {"title": title}

    # vendor
    vendor = GROUP_VENDOR.get(group, "")
    if not vendor:
        vendor = search_ci(CONTENT_VENDOR, f"{title}\n{head}")[0] or "generic"
    out["vendor"] = vendor

    # family
    fam, fam_rule = search_ci(FAMILY.get(vendor, []), f"{title}\n{name}") if vendor in FAMILY else ("", "")
    if not fam and vendor in FAMILY:
        fam, fam_rule = search_ci(FAMILY[vendor], head)
    out["family"] = fam

    # doc_type
    in_pkg = "/_unzipped/" in row["path"]
    if row["ext"] == ".pptx":
        dt, rule = "presentation", "ext=pptx"
    elif group in GROUP_TYPE:
        dt, rule = GROUP_TYPE[group], f"group={group}"
    elif group == "21_PROJECTS" or (in_pkg and re.search(r"EP-MISC|example", row["path"], re.I)):
        dt, rule = "example_project", "project/example package"
    elif re.search(r"Application Note|\bAPPN\d", probe, re.I):
        dt, rule = "app_note", "Application Note"
    elif group == "17_PLCOPEN":
        dt, rule = "spec_standard", "group=17_PLCOPEN"
    else:
        dt, pat = search_ci(DOC_TYPES, f"{title}\n{name}")
        rule = f"title~{pat[:40]}"
        if not dt:
            dt, pat = search_ci(DOC_TYPES, head[:2500])
            rule = f"page1~{pat[:40]}"
        if not dt:
            dt, rule = ("datasheet" if int(row["pages"] or 0) <= 2 else "other"), "fallback"
    out["doc_type"] = dt
    out["rule"] = f"type:{rule} | family:{fam_rule[:30]}"

    # doc_code / revision
    code = rev = ""
    if vendor == "mitsubishi":
        cnt = collections.Counter()
        for pat, fn in MIT_PATTERNS:
            for m in pat.finditer(head + "\n" + tail):
                cnt[fn(m)] += 1
        for pat, fn in MIT_FILE:
            m = pat.search(stem)
            if m:
                fc, fr = fn(m)
                same = [k for k in cnt if k[0] == fc]
                code, rev = (max(same, key=lambda k: cnt[k]) if same else (fc, fr))
                break
        if not code:
            m = re.search(r"(JY99\dD\d{5})([A-Z]{1,2})", name)
            if m:
                code, rev = m.group(1), m.group(2)
            elif cnt:
                code, rev = cnt.most_common(1)[0][0]
    elif vendor == "omron":
        m = OMRON.search(head + name) or re.search(r"(W\d{3})", name)
        if m:
            code, rev = (m.group(1), m.group(2)) if m.re is OMRON else (m.group(1), "")
    elif vendor == "siemens":
        m = SIEMENS.search(head)
        if m:
            code, rev = m.group(1), m.group(2)
    elif vendor == "automationdirect":
        url = urls.get(name.lower(), "")
        m = re.search(r"/manuals/([^/]+)/", url)
        if m:
            code = "AD-" + m.group(1)
            out["note_part"] = f"part={stem}"
    if not code and vendor in ("veichi", "modbus"):
        m = VERSION.search(name) or re.search(r"\bV(\d+\.\d+[a-z]?\d*)\b", title + head[:500])
        if m:
            rev = m.group(1)
    out["doc_code"], out["revision"] = code, rev
    # language from path/file name (text detector only knows en/zh/ja/vi)
    m = re.search(r"/([a-z]{2})-[A-Z]{2}/|[_\-]([a-z]{2})[_.]|\((DE|ES|FR|IT)\)", row["path"] + " " + title)
    lang = next((g.lower() for g in (m.groups() if m else []) if g), "")
    if lang in ("de", "es", "fr", "it", "ja", "zh"):
        out["lang"] = lang
    return out


# ------------------------------------------------------------------ near-duplicates (layer 3)
WORD = re.compile(r"[a-z0-9]+")
SAMPLE_MOD = 8          # keep 1/8 of shingles (hash-based sampling keeps containment estimates unbiased)
COMMON_LIMIT = 25       # shingles seen in more docs than this are boilerplate (safety notes, legal) -> ignored


def shingles(text: str) -> set[int]:
    w = WORD.findall(text.lower())
    out = set()
    for i in range(len(w) - 4):
        h = zlib.crc32(" ".join(w[i:i + 5]).encode())
        if h % SAMPLE_MOD == 0:
            out.add(h)
    return out


def near_duplicates(docs: dict[str, set[int]], info: dict[str, dict]) -> list[dict]:
    df = collections.Counter(h for s in docs.values() for h in s)
    docs = {d: {h for h in s if df[h] <= COMMON_LIMIT} for d, s in docs.items()}
    inv = collections.defaultdict(list)
    for d, s in docs.items():
        for h in s:
            inv[h].append(d)
    pair = collections.Counter()
    for ds in inv.values():
        if len(ds) > 1:
            for i in range(len(ds)):
                for j in range(i + 1, len(ds)):
                    pair[tuple(sorted((ds[i], ds[j])))] += 1
    rows = []
    for (a, b), inter in pair.items():
        sa, sb = len(docs[a]), len(docs[b])
        if min(sa, sb) < 8:
            continue
        small, big = (a, b) if (sa, a) < (sb, b) else (b, a)
        contain = inter / len(docs[small])
        jacc = inter / (sa + sb - inter)
        if contain < 0.8:      # below this: normal topical overlap, not worth reviewing
            continue
        if jacc >= 0.9:
            kind, action = "near_identical", "keep newest/largest; other -> DUP"
        elif contain >= 0.9:
            kind, action = "contained", "smaller is part of larger -> DUP (part_of)"
        else:
            kind, action = "overlap", "review only"
        rows.append({
            "kind": kind, "containment": round(contain, 3), "jaccard": round(jacc, 3),
            "small_doc": small, "small_pages": info[small]["pages"], "small_path": info[small]["path"],
            "big_doc": big, "big_pages": info[big]["pages"], "big_path": info[big]["path"],
            "proposed": action, "decision": "",
        })
    rows.sort(key=lambda r: (-r["containment"], r["small_path"]))
    return rows


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", default="manual")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    reg = load_registry()
    urls = load_manifest_urls()
    # include documents whose DUP/SKIP/OLD_REV status came from the GĐ 2.2 review (note "review:"),
    # so near-duplicate proposals stay stable between runs; sha256 duplicates from ingest are excluded
    rows = [r for r in reg if r["status"] in ACTIVE or ("review:" in r["note"] and r["status"] in ("DUP", "SKIP"))]
    sh: dict[str, set[int]] = {}
    for r in rows:
        base = TEXT / r["group"] / r["doc_id"]
        meta = json.loads(base.with_suffix(".json").read_text(encoding="utf-8"))
        pages = doc_pages(base.with_suffix(".md").read_text(encoding="utf-8"))
        c = classify(r, meta, pages, urls)
        r["_rule"] = c.pop("rule")
        part = c.pop("note_part", "")
        r.update(c)
        if part and part not in r["note"]:
            r["note"] = " | ".join(x for x in [r["note"], part] if x)
        sh[r["doc_id"]] = shingles("\n".join(pages))

    # layer 2: same doc_code, different revision
    by_code = collections.defaultdict(list)
    for r in rows:
        if r["doc_code"] and not r["doc_code"].startswith("AD-"):   # AD codes group chapters, not revisions
            by_code[r["doc_code"]].append(r)
    old_rev = 0
    for code, rs in by_code.items():
        if len(rs) < 2:
            continue
        rs.sort(key=lambda r: (rev_key(r["revision"]), int(r["pages"] or 0)), reverse=True)
        newest = rs[0]
        if newest["status"] == "OLD_REV":
            newest["status"], newest["dup_of"] = "EXTRACTED", ""
        for r in rs[1:]:
            if r["revision"] == newest["revision"]:
                continue   # same revision, different file (e.g. language) -> leave to near-dup review
            if r["status"] != "OLD_REV":
                old_rev += 1
            r["status"], r["dup_of"], r["session"] = "OLD_REV", newest["doc_id"], args.session
            print(f"OLD_REV  {code}: {r['revision']} ({r['doc_id']}) < {newest['revision']} ({newest['doc_id']})")

    info = {r["doc_id"]: r for r in rows}
    near = near_duplicates(sh, info)

    # report
    print(f"\n=== PHAN LOAI {len(rows)} tai lieu ===")
    for f in ("vendor", "doc_type"):
        print(f"{f}: {dict(collections.Counter(r[f] for r in rows).most_common())}")
    fam = collections.Counter(f"{r['vendor']}:{r['family'] or '?'}" for r in rows)
    print("family:", dict(fam.most_common()))
    print(f"co doc_code: {sum(1 for r in rows if r['doc_code'])}, co revision: {sum(1 for r in rows if r['revision'])}")
    print(f"Lop 2 - OLD_REV moi: {old_rev}")
    kinds = collections.Counter(n["kind"] for n in near)
    print(f"Lop 3 - de xuat gan trung: {dict(kinds)} -> {NEAR.relative_to(ROOT)}")
    if args.dry_run:
        return 0

    with open(REVIEW, "w", newline="", encoding="utf-8-sig") as fh:
        fields = ["doc_id", "group", "pages", "status", "vendor", "family", "doc_type", "doc_code", "revision",
                  "lang", "title", "rule", "priority", "path"]
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in sorted(rows, key=lambda r: (r["group"], r["doc_type"], r["path"])):
            w.writerow({**r, "rule": r["_rule"]})
    with open(NEAR, "w", newline="", encoding="utf-8-sig") as fh:
        fields = ["kind", "containment", "jaccard", "small_doc", "small_pages", "small_path",
                  "big_doc", "big_pages", "big_path", "proposed", "decision"]
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(near)
    for r in rows:
        r.pop("_rule", None)
    save_registry(reg)
    print(f"Da ghi registry + {REVIEW.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

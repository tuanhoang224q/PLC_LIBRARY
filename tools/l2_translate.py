"""L2 helper: build a unique-string translation table for 20_structured/instructions,
check translated chunks, and build per-group knowledge proposals (never edits 20_structured).

  extract [--lanes N]   -> tracking/l2/chunk{n}.json (items to translate)
  check                 -> validate tracking/l2/chunk{n}_en.json (ids, no Vietnamese, numbers/identifiers kept)
  merge                 -> tracking/l2/table_en.json
  build GROUP ISSUE     -> tracking/proposals/<ISSUE>.json for one instruction group
"""
from __future__ import annotations
import argparse, collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTR = ROOT / "20_structured/instructions"
OUT = ROOT / "tracking/l2"
SCOPE = "l2"   # l2: instructions; l3: error_codes, memory_maps, crossref
STRUCT = ROOT / "20_structured"
VI = re.compile("[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]", re.I)
IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*")
NUM = re.compile(r"\d+(?:\.\d+)?")


def files():
    if SCOPE == "l4":
        yield from sorted((ROOT / "30_templates").glob("**/program.ladder.json"))
        return
    if SCOPE == "l3":
        yield from sorted(STRUCT.glob("error_codes/*/*.json"))
        yield from sorted(STRUCT.glob("memory_maps/*.json"))
        yield from sorted(STRUCT.glob("crossref/*.json"))
        return
    for path in sorted(INSTR.glob("*/*.json")):
        if path.name != "aliases_en.json":
            yield path


def records(data):
    """Yield (record_id, source_hint, pointer_prefix, obj) for a file's top-level objects."""
    if isinstance(data, list):
        for i, row in enumerate(data):
            yield f"crossref:{row.get('concept')}", row, f"/{i}"
    else:
        yield data.get("id"), data, ""


def leaves(obj, pointer=""):
    if isinstance(obj, dict):
        for key, val in obj.items():
            yield from leaves(val, f"{pointer}/{key}")
    elif isinstance(obj, list):
        for i, val in enumerate(obj):
            yield from leaves(val, f"{pointer}/{i}")
    elif isinstance(obj, str):
        yield pointer, obj


def needs(text):
    return bool(VI.search(text)) or "\x07" in text


def kind_of(pointer):
    return re.sub(r"/\d+", "/*", pointer)


def extract(lanes):
    items, seen = [], {}
    for path in files():
        data = json.loads(path.read_text(encoding="utf-8"))
        for rid, obj, prefix in records(data):
            src = (obj.get("sources") or [{}])[0]
            for pointer, text in leaves(obj):
                if needs(text) and text not in seen:
                    seen[text] = f"s{len(items) + 1:05d}"
                    items.append({"id": seen[text], "field": kind_of(pointer), "record": rid,
                                  "doc_id": src.get("doc_id"), "page": src.get("page_start"), "vi": text})
    total = sum(len(i["vi"]) for i in items)
    OUT.mkdir(parents=True, exist_ok=True)
    per, acc, lane, chunks = total / lanes, 0, 0, [[] for _ in range(lanes)]
    for item in items:
        chunks[min(lane, lanes - 1)].append(item)
        acc += len(item["vi"])
        if acc >= per * (lane + 1):
            lane += 1
    for n, chunk in enumerate(chunks, 1):
        (OUT / f"chunk{n}.json").write_text(json.dumps(chunk, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"chunk{n}: {len(chunk)} strings, {sum(len(i['vi']) for i in chunk)} chars")
    print("unique strings:", len(items))


def problems(vi, en):
    out = []
    if not isinstance(en, str) or not en.strip():
        return ["empty"]
    if VI.search(en):
        out.append("vietnamese")
    if "\x07" in en:
        out.append("bell")
    a, b = set(NUM.findall(re.sub(r"(?<=\d)[.,](?=\d)", ".", vi))), set(NUM.findall(re.sub(r"(?<=\d)[.,](?=\d)", ".", en)))
    # "khac 0" -> "nonzero" and "mot" -> "1" legitimately add/drop a lone 0 or 1
    if (a - {"0", "1"}) - b or b - a - {"0", "1"}:
        out.append("numbers")
    codey = {t for t in IDENT.findall(vi) if re.search(r"[_0-9]|[a-z][A-Z]", t)}
    missing = sorted(t for t in codey if t not in en)
    if missing:
        out.append("identifiers:" + ",".join(missing[:5]))
    return out


def answers():
    out = {}
    for f in sorted(OUT.glob("chunk[0-9]_en.json")) + sorted(OUT.glob("out*/*.json")):
        try:
            out.update(json.loads(f.read_text(encoding="utf-8")))
        except ValueError:
            print("bad json:", f)
    return out


def all_items():
    items = []
    for chunk in sorted(OUT.glob("chunk[0-9].json")):
        items += json.loads(chunk.read_text(encoding="utf-8"))
    return items


def slices(size):
    en = answers()
    todo = [i for i in all_items() if i["id"] not in en or problems(i["vi"], en[i["id"]])]
    folder = OUT / "in"
    folder.mkdir(exist_ok=True)
    for old in folder.glob("slice_*.json"):
        old.unlink()
    for n in range(0, len(todo), size):
        (folder / f"slice_{n // size + 1:03d}.json").write_text(
            json.dumps(todo[n:n + size], ensure_ascii=False, indent=1), encoding="utf-8")
    print("pending:", len(todo), "slices:", (len(todo) + size - 1) // size)
    # overrides for ids already answered but with problems are written to a new slice file; the
    # newer out/ file wins because slice_*.json sorts after chunk*_en.json


def check():
    bad = total = 0
    en = answers()
    for chunk in sorted(OUT.glob("chunk[0-9].json")):
        items = json.loads(chunk.read_text(encoding="utf-8"))
        miss = [i["id"] for i in items if i["id"] not in en]
        errs = [(i["id"], problems(i["vi"], en[i["id"]])) for i in items if i["id"] in en]
        errs = [e for e in errs if e[1]]
        total += len(items)
        bad += len(miss) + len(errs)
        print(f"{chunk.stem}: {len(items)} items, missing {len(miss)}, problems {len(errs)}")
        for id_, p in errs[:8]:
            print("  ", id_, p)
    print("OK" if not bad else f"NOT OK: {bad}/{total}")
    return 1 if bad else 0


def merge():
    table, en = {}, answers()
    for item in all_items():
        table[item["vi"]] = en[item["id"]]
    (OUT / "table_en.json").write_text(json.dumps(table, ensure_ascii=False, indent=1), encoding="utf-8")
    print("table entries:", len(table))


def translate(obj, table, miss):
    if isinstance(obj, dict):
        return {k: translate(v, table, miss) for k, v in obj.items()}
    if isinstance(obj, list):
        return [translate(v, table, miss) for v in obj]
    if isinstance(obj, str) and needs(obj):
        if obj in table:
            return table[obj]
        miss.append(obj)
    return obj


def instr_source(row):
    """Source of the first instruction record referenced by a crossref row."""
    for key, value in row.items():
        if isinstance(value, str) and re.fullmatch(r"[a-z0-9_]+", value) and key not in ("concept",):
            for path in INSTR.glob(f"*/{value}.json"):
                src = json.loads(path.read_text(encoding="utf-8"))["sources"][0]
                return {"doc_id": src["doc_id"], "pages": [src["page_start"], src["page_end"]]}
    raise ValueError(f"no source for crossref row {row.get('concept')}")


def build(group, issue):
    table = json.loads((OUT / "table_en.json").read_text(encoding="utf-8"))
    ops, miss, nfiles = [], [], 0
    if SCOPE == "l4":
        paths = list(files())
    elif SCOPE == "l3":
        paths = [p for p in files() if p.relative_to(STRUCT).as_posix().startswith(group + "/") or
                 p.relative_to(STRUCT).as_posix() == group]
    else:
        paths = [p for p in sorted((INSTR / group).glob("*.json")) if p.name != "aliases_en.json"]
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        new = translate(data, table, miss)
        if new == data:
            continue
        nfiles += 1
        for (rid, obj, prefix), (_, nobj, _) in zip(records(data), records(new)):
            if "sources" in obj:
                src = obj["sources"][0]
                source = {"doc_id": src["doc_id"], "pages": [src["page_start"], src["page_end"]]}
            else:
                source = instr_source(obj)
            for key in obj:
                if nobj[key] != obj[key]:
                    ops.append({"op": "set", "file": path.relative_to(ROOT).as_posix(),
                                "pointer": f"{prefix}/{key}", "old": obj[key], "value": nobj[key], "source": source})
    if miss:
        print("missing translations:", len(miss)); return 1
    proposal = {"issue_id": issue, "group": group.replace("/", "_"), "created_by": "claude-l2-translate",
                "rationale": "English-only: translate free-text fields from Vietnamese to English; "
                             "identifiers, ids, doc_id, pages, numbers and code tokens unchanged.",
                "ops": ops}
    (ROOT / "tracking/proposals" / f"{issue}.json").write_text(
        json.dumps(proposal, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{issue}: {group}: {nfiles} files, {len(ops)} ops")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--scope", choices=["l2", "l3", "l4"], default="l2")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract"); e.add_argument("--lanes", type=int, default=4)
    sl = sub.add_parser("slices"); sl.add_argument("--size", type=int, default=150)
    sub.add_parser("check"); sub.add_parser("merge")
    b = sub.add_parser("build"); b.add_argument("group"); b.add_argument("issue")
    a = ap.parse_args()
    global SCOPE, OUT
    SCOPE, OUT = a.scope, ROOT / f"tracking/{a.scope}"
    if a.cmd == "extract": extract(a.lanes)
    elif a.cmd == "slices": slices(a.size)
    elif a.cmd == "check": return check()
    elif a.cmd == "merge": merge()
    else: return build(a.group, a.issue)
    return 0


if __name__ == "__main__":
    sys.exit(main())

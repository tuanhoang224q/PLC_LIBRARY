"""L4 helper: translate Vietnamese lines in 30_templates README/vendor_*.md/testcases.json.

  extract            -> tracking/l4m/items.json (unique lines/strings)
  slices [--size N]  -> tracking/l4m/in/slice_NNN.json for items without a valid answer
  check              -> validate tracking/l4m/out/slice_*.json (ids, no Vietnamese, numbers, backticks, markdown prefix)
  apply [--dry]      -> write translations into the files (md: whole-line replace; json: string-value replace)

siemens_lad.md / program.ladder.json are generated or go through proposals, so they are excluded here.
"""
from __future__ import annotations
import argparse, collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "30_templates"
W = ROOT / "tracking/l4m"
VI = re.compile("[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]", re.I)
NUM = re.compile(r"\d+")
TICK = re.compile(r"`[^`]*`")
PREFIX = re.compile(r"^[\s>#*\-|]*")


SCOPE = "l4"


def targets():
    if SCOPE == "l5":
        r5 = [ROOT / "50_eval/eval_v2_en.json", ROOT / "50_eval/eval_v0.json", ROOT / "50_eval/README.md",
              ROOT / "50_eval/retrieval_en.json", ROOT / "50_eval/mcp_bench.json"]
        r5 += sorted((ROOT / "40_rules").glob("*.*")) + sorted((ROOT / "50_eval/code").rglob("*.json"))
        for p in r5:
            if p.is_file():
                yield p
        return
    for p in sorted(T.rglob("*")):
        if p.is_file() and (p.suffix == ".md" and p.name != "siemens_lad.md" or p.name == "testcases.json"):
            yield p


def needs(s):
    return bool(VI.search(s)) or "\x07" in s


def json_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from json_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from json_strings(v)


def units(p):
    raw = p.read_bytes().decode("utf-8")
    if p.suffix == ".json":
        return [s for s in json_strings(json.loads(raw)) if needs(s)]
    return [l.rstrip("\r") for l in raw.split("\n") if needs(l)]


def extract():
    seen, items, per = {}, [], {}
    for p in targets():
        us = units(p)
        if not us:
            continue
        rel = p.relative_to(ROOT).as_posix()
        per[rel] = us
        for u in us:
            if u not in seen:
                seen[u] = f"m{len(items) + 1:05d}"
                items.append({"id": seen[u], "file": rel, "vi": u})
    W.mkdir(parents=True, exist_ok=True)
    (W / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
    print("files:", len(per), "unique units:", len(items), "chars:", sum(len(i["vi"]) for i in items))


def problems(vi, en):
    out = []
    if not isinstance(en, str) or not en.strip():
        return ["empty"]
    if needs(en):
        out.append("vietnamese left")
    if collections.Counter(NUM.findall(vi)) != collections.Counter(NUM.findall(en)):
        out.append("numbers differ")
    if vi.count("`") % 2 == 0 and [t.replace("<thư mục>", "<folder>") for t in TICK.findall(vi)] != TICK.findall(en):
        out.append("backtick spans differ")
    if vi.count("|") != en.count("|"):
        out.append("pipe count differs")
    if PREFIX.match(vi).group(0) != PREFIX.match(en).group(0):
        out.append("prefix differs")
    return out


def answers():
    ans = {}
    for f in sorted(W.glob("out*/slice_*.json")):
        try:
            ans.update(json.loads(f.read_text(encoding="utf-8")))
        except Exception as e:
            print("bad json", f.name, e)
    return ans


def slices(size):
    items = json.loads((W / "items.json").read_text(encoding="utf-8"))
    ans = answers()
    todo = [i for i in items if i["id"] not in ans or problems(i["vi"], ans[i["id"]])]
    (W / "in").mkdir(exist_ok=True)
    for f in (W / "in").glob("slice_*.json"):
        f.unlink()
    for n in range(0, len(todo), size):
        part = todo[n:n + size]
        (W / "in" / f"slice_{n // size + 1:03d}.json").write_text(json.dumps(part, ensure_ascii=False, indent=0), encoding="utf-8")
    print("pending:", len(todo), "slices:", (len(todo) + size - 1) // size)


def check():
    items = {i["id"]: i for i in json.loads((W / "items.json").read_text(encoding="utf-8"))}
    ans, bad = answers(), 0
    for iid, it in items.items():
        if iid in ans:
            pr = problems(it["vi"], ans[iid])
            if pr:
                bad += 1
                print(iid, pr, "|", it["vi"][:80], "=>", str(ans[iid])[:80])
    print("answered:", len(ans), "of", len(items), "problems:", bad)
    return bad


def apply(dry):
    items = json.loads((W / "items.json").read_text(encoding="utf-8"))
    ans = answers()
    table = {i["vi"]: ans[i["id"]] for i in items if i["id"] in ans and not problems(i["vi"], ans[i["id"]])}
    done = 0
    for p in targets():
        raw = p.read_bytes().decode("utf-8")
        if not units(p):
            continue
        if p.suffix == ".json":
            new = raw
            for s in set(units(p)):
                if s in table:
                    new = new.replace(json.dumps(s, ensure_ascii=False), json.dumps(table[s], ensure_ascii=False))
            if not dry:
                json.loads(new)
        else:
            new = "\n".join((table[l.rstrip("\r")] + ("\r" if l.endswith("\r") else "")) if l.rstrip("\r") in table else l
                            for l in raw.split("\n"))
        if new != raw:
            done += 1
            if not dry:
                p.write_bytes(new.encode("utf-8"))
    print("files changed:", done, "(dry)" if dry else "")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("extract")
    sl = sub.add_parser("slices"); sl.add_argument("--size", type=int, default=60)
    sub.add_parser("check")
    ap2 = sub.add_parser("apply"); ap2.add_argument("--dry", action="store_true")
    ap.add_argument("--scope", choices=["l4", "l5"], default="l4")
    a = ap.parse_args()
    global SCOPE, W
    SCOPE, W = a.scope, ROOT / f"tracking/{a.scope}m"
    if a.cmd == "extract": extract()
    elif a.cmd == "slices": slices(a.size)
    elif a.cmd == "check": sys.exit(1 if check() else 0)
    else: apply(a.dry)


if __name__ == "__main__":
    main()

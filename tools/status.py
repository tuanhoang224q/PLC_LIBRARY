"""Library status dashboard + consistency check. Run at the start/end of every session.

    python tools/status.py                 # overview + checks
    python tools/status.py --group 02_MITSUBISHI
    python tools/status.py --todo EXTRACTED --limit 20   # docs waiting for the step that produces EXTRACTED
"""
from __future__ import annotations

import argparse
import collections
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import (  # noqa: E402
    ARCHIVES, DOC_EXTS, INBOX, RAW, STATUS_FLOW, STATUS_TERMINAL, console_utf8,
    load_packages, load_registry, lp, rel,
)
from ingest import PKG_DOC_EXTS, in_package, walk_files  # noqa: E402

ORDER = STATUS_FLOW + STATUS_TERMINAL


def main() -> int:
    console_utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--group")
    ap.add_argument("--todo", choices=STATUS_FLOW[1:], help="list docs waiting for this step")
    ap.add_argument("--limit", type=int, default=50)
    args = ap.parse_args()

    reg, pkgs = load_registry(), load_packages()
    if args.group:
        reg = [r for r in reg if r["group"] == args.group]
        pkgs = [p for p in pkgs if p["group"] == args.group]

    if args.todo:
        prev = STATUS_FLOW[STATUS_FLOW.index(args.todo) - 1]
        todo = [r for r in reg if r["status"] == prev]
        if args.todo in ("STRUCTURED", "VERIFIED"):
            todo = [r for r in todo if r["priority"] in ("A", "B")]
        print(f"Docs waiting for {args.todo} (status={prev}): {len(todo)}")
        for r in todo[: args.limit]:
            print(f"  {r['doc_id']:14s} {r['pages']:>5s}p  {r['path']}")
        return 0

    # ---- overview
    by_status = collections.Counter(r["status"] for r in reg)
    pages = collections.Counter()
    for r in reg:
        if r["pages"].isdigit():
            pages[r["status"]] += int(r["pages"])
    print("=== TAI LIEU (tracking/registry.csv) ===")
    print(f"Tong: {len(reg)} file, {sum(pages.values())} trang")
    for s in ORDER:
        if by_status.get(s):
            print(f"  {s:11s} {by_status[s]:5d} file  {pages[s]:7d} trang")

    print("\n=== THEO NHOM (so file theo trang thai) ===")
    groups = sorted({r["group"] for r in reg})
    used = [s for s in ORDER if by_status.get(s)]
    print(f"  {'group':22s}" + "".join(f"{s[:10]:>11s}" for s in used) + f"{'pages':>9s}")
    for g in groups:
        rows = [r for r in reg if r["group"] == g]
        c = collections.Counter(r["status"] for r in rows)
        pg = sum(int(r["pages"]) for r in rows if r["pages"].isdigit())
        print(f"  {g:22s}" + "".join(f"{c.get(s, 0):11d}" for s in used) + f"{pg:9d}")

    print("\n=== GOI ZIP (tracking/packages.csv) ===")
    pc = collections.Counter(p["status"] for p in pkgs)
    print("  " + ", ".join(f"{k}: {v}" for k, v in sorted(pc.items())) or "  (none)")
    print(f"  File da giai nen: {sum(int(p['n_files'] or 0) for p in pkgs)}")

    # ---- consistency checks
    print("\n=== KIEM TRA ===")
    known = {r["path"] for r in load_registry()}
    known_pkgs = {p["path"] for p in load_packages()}
    orphans, orphan_zips = [], []
    for p in walk_files(RAW):
        if ARCHIVES in p.parents or any(x.startswith("_split_") for x in p.parts):
            continue  # _split_*: bản cắt của file đã đăng ký (xem README trong thư mục)
        ext = p.suffix.lower()
        key = rel(p)
        if args.group and f"/{args.group}/" not in f"/{key}":
            continue
        if ext == ".zip" and key not in known_pkgs:
            orphan_zips.append(key)
        elif ext in (PKG_DOC_EXTS if in_package(p) else DOC_EXTS) and key not in known:
            orphans.append(key)
    missing = [r["path"] for r in reg if not os.path.exists(lp(pathlib.Path(RAW.parent, r["path"])))]
    inbox = [p for p in walk_files(INBOX) if "_duplicates" not in p.parts]
    ok = True
    for label, items in [("Tai lieu chua dang ky", orphans), ("ZIP chua dang ky", orphan_zips),
                         ("Dong registry mat file", missing), ("File dang cho trong 00_inbox", inbox)]:
        flag = "OK " if not items else "!! "
        ok &= not items
        print(f"  {flag}{label}: {len(items)}")
        for it in items[:10]:
            print("       -", it)
    if not ok:
        print("  -> chay: python tools/ingest.py --session <Sxx>")
    return 0


if __name__ == "__main__":
    sys.exit(main())

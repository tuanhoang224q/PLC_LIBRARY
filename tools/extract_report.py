"""Báo cáo chất lượng trích xuất (GĐ 1). Đọc các file .json trong 10_processed/text/.

    python tools/extract_report.py            # in tổng kết + ghi tracking/extract_report.csv

Cờ chất lượng (cột `flags`):
  low_text      trung bình < 300 ký tự/trang (thường là catalog, bản vẽ, datasheet)
  many_empty    > 30% trang rỗng
  needs_ocr     > 50% trang là scan mà OCR không lấy được chữ
  garbled       có trang lỗi font (chữ vô nghĩa)
  many_fallback > 40% trang phải dùng văn bản thô (bảng/định dạng có thể mất)
"""
from __future__ import annotations

import collections
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import ROOT, TRACKING, load_registry  # noqa: E402

TEXT = ROOT / "10_processed" / "text"
REPORT = TRACKING / "extract_report.csv"
FIELDS = ["doc_id", "group", "pages", "chars_per_page", "empty_pct", "fallback_pct", "scanned",
          "ocr", "garbled", "lang", "toc_entries", "flags", "path"]


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    reg = {r["doc_id"]: r for r in load_registry()}
    rows = []
    for f in sorted(TEXT.glob("*/*.json")):
        m = json.loads(f.read_text(encoding="utf-8"))
        n = max(m["pages"], 1)
        r = reg.get(m["doc_id"], {})
        cpp = m["total_chars"] // n
        empty = len(m["empty_pages"]) / n
        fb = len(m["plain_fallback_pages"]) / n
        sc, oc, ga = len(m["scanned_pages"]), len(m.get("ocr_pages", [])), len(m["garbled_pages"])
        flags = []
        if cpp < 300:
            flags.append("low_text")
        if empty > 0.3:
            flags.append("many_empty")
        if (sc - oc) / n > 0.5:
            flags.append("needs_ocr")
        if ga:
            flags.append("garbled")
        if fb > 0.4:
            flags.append("many_fallback")
        rows.append({
            "doc_id": m["doc_id"], "group": f.parent.name, "pages": m["pages"], "chars_per_page": cpp,
            "empty_pct": round(100 * empty), "fallback_pct": round(100 * fb), "scanned": sc, "ocr": oc,
            "garbled": ga, "lang": m["lang"], "toc_entries": len(m["toc"]), "flags": " ".join(flags),
            "path": r.get("path", m["source"]),
        })
    with open(REPORT, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    pages = sum(r["pages"] for r in rows)
    print(f"=== BAO CAO TRICH XUAT: {len(rows)} file, {pages} trang -> {REPORT.relative_to(ROOT)} ===")
    print(f"Ngon ngu: {dict(collections.Counter(r['lang'] for r in rows))}")
    print(f"Trang scan: {sum(r['scanned'] for r in rows)}, OCR giu lai: {sum(r['ocr'] for r in rows)}, "
          f"loi font: {sum(r['garbled'] for r in rows)}")
    print(f"Co muc luc PDF (toc): {sum(1 for r in rows if r['toc_entries'])}/{len(rows)} file")
    fc = collections.Counter(fl for r in rows for fl in r["flags"].split())
    print("Co chat luong:", dict(fc) or "khong co")
    print("\nTheo nhom:  file  trang  ky_tu/trang  co_canh_bao")
    by = collections.defaultdict(list)
    for r in rows:
        by[r["group"]].append(r)
    for g, rs in sorted(by.items()):
        pg = sum(r["pages"] for r in rs)
        cpp = sum(r["chars_per_page"] * r["pages"] for r in rs) // max(pg, 1)
        print(f"  {g:22s} {len(rs):4d} {pg:6d} {cpp:8d} {sum(1 for r in rs if r['flags']):8d}")
    bad = [r for r in rows if {"needs_ocr", "garbled"} & set(r["flags"].split())]
    if bad:
        print("\nFile can xem lai (needs_ocr / garbled):")
        for r in bad[:40]:
            print(f"  {r['doc_id']} {r['pages']:>5}p {r['flags']:30s} {r['path'][-70:]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

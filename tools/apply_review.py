"""GĐ 2.2 – Áp kết quả rà soát: ưu tiên A/B/C, quyết định gần trùng, override thủ công -> CLASSIFIED.

    python tools/classify.py --session S04       # (nếu cần đoán lại)
    python tools/apply_review.py --session S04   # luôn chạy SAU classify.py
    python tools/apply_review.py --dry-run

Nguồn quyết định:
  1. Luật chung (hàm base_priority, generic_rules) – theo doc_type, số trang, ngôn ngữ.
  2. tracking/near_dups.csv – cột `decision` được điền tự động theo luật (xem decide_near_dup).
  3. tracking/classification_overrides.csv – doc_id,field,value,reason (field: status, dup_of, priority,
     doc_type, family, title, lang, vendor). Override luôn thắng luật.
Idempotent: dòng do script này đổi trạng thái được ghi note "review: ..." và được tính lại ở mỗi lần chạy;
DUP do ingest (trùng sha256) không bị đụng tới.

Ưu tiên:
  A = tham chiếu lập trình cốt lõi (tập lệnh, ngôn ngữ IEC, giao thức chính) -> GĐ 5 trích xuất có cấu trúc
  B = hữu ích (truyền thông, motion, module, phần mềm, ví dụ, sách) -> index + dùng làm nguồn mẫu GĐ 6
  C = ít giá trị lập trình (lắp đặt, datasheet, tờ rơi) -> chỉ index
"""
from __future__ import annotations

import argparse
import collections
import csv
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import ROOT, TRACKING, load_registry, save_registry  # noqa: E402

OVERRIDES = TRACKING / "classification_overrides.csv"
NEAR = TRACKING / "near_dups.csv"
REVIEW = TRACKING / "classification_review.csv"
NON_EN = {"de", "es", "fr", "it", "nl"}
TAG = "review:"


def base_priority(r: dict) -> str:
    t, n = r["doc_type"], int(r["pages"] or 0)
    if t == "programming":
        return "A" if n >= 30 else ("B" if n >= 5 else "C")
    if t == "spec_standard":
        return "A" if n >= 20 else ("B" if n >= 5 else "C")
    if t in ("motion", "communication", "io_module", "software", "app_note", "presentation", "migration_guide",
             "example_project", "textbook"):
        return "B" if n >= 10 else "C"
    if t == "hardware":
        return "B" if n >= 100 else "C"
    if t == "other":
        return "B" if n >= 30 else "C"
    return "C"   # datasheet, safety_notice, errata


def generic_rules(r: dict) -> tuple[dict, str]:
    """Returns (field changes, reason) from rules that are not tied to one document."""
    name = r["path"].split("/")[-1].lower()
    if r["lang"] in NON_EN:
        return {"status": "SKIP"}, f"non-English ({r['lang']})"
    if r["group"] == "14_AUTOMATIONDIRECT" and re.match(r"(bx|brx)[-\w]*_[0-9a-f]{12}\.pdf$", name) and int(r["pages"] or 0) <= 2:
        return {"doc_type": "datasheet", "priority": "C"}, "AD module/CPU insert sheet"
    if "/Library Types/" in r["path"] or name.startswith("lgf_"):
        return {"priority": "B", "doc_type": "example_project"}, "Siemens LGF library block doc (template source)"
    if r["group"] == "21_PROJECTS" and int(r["pages"] or 0) >= 10:
        return {"priority": "B"}, "project report with ladder listings"
    return {}, ""


def decide_near_dup(n: dict, reg: dict[str, dict]) -> str:
    small, big = reg.get(n["small_doc"]), reg.get(n["big_doc"])
    if not small or not big:
        return "keep: doc missing"
    if small["lang"] in NON_EN or big["lang"] in NON_EN:
        return "n/a: non-English handled by SKIP"
    if "/Library Types/" in small["path"]:
        return "keep: distinct LGF blocks (variants share documentation)"
    if n["kind"] == "contained" and small["group"] == "14_AUTOMATIONDIRECT":
        return "DUP: chapter/part contained in larger AD document"
    if n["kind"] == "near_identical" and small["group"] == "14_AUTOMATIONDIRECT":
        return "DUP: identical AD boilerplate (warning/license)"
    return "keep: see overrides"


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", default="manual")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    reg_rows = load_registry()
    reg = {r["doc_id"]: r for r in reg_rows}

    # 0. reset rows previously decided by this tool so every run starts from the same state
    for r in reg_rows:
        if TAG in r["note"]:
            r["note"] = re.sub(r"\s*\|?\s*review:[^|]*", "", r["note"]).strip(" |")
            if r["status"] in ("SKIP", "DUP", "OLD_REV", "CLASSIFIED"):
                r["status"], r["dup_of"] = "EXTRACTED", ""
        elif r["status"] == "CLASSIFIED":
            r["status"] = "EXTRACTED"
    active = [r for r in reg_rows if r["status"] == "EXTRACTED"]
    reasons: dict[str, list[str]] = collections.defaultdict(list)

    ov = list(csv.DictReader(open(OVERRIDES, encoding="utf-8-sig"))) if OVERRIDES.exists() else []
    DESCRIPTIVE = {"doc_type", "family", "title", "lang", "vendor"}
    unknown = []
    # 1a. descriptive overrides first, so priority rules see the corrected doc_type / lang
    for o in ov:
        r = reg.get(o["doc_id"])
        if not r:
            unknown.append(o["doc_id"])
        elif o["field"] in DESCRIPTIVE:
            r[o["field"]] = o["value"]

    # 1b. base + generic rules
    for r in active:
        r["priority"] = base_priority(r)
        ch, why = generic_rules(r)
        if ch:
            r.update(ch)
            reasons[r["doc_id"]].append(why)

    # 2. near-duplicate decisions
    near = list(csv.DictReader(open(NEAR, encoding="utf-8-sig"))) if NEAR.exists() else []
    for n in near:
        n["decision"] = decide_near_dup(n, reg)
        s = reg.get(n["small_doc"])
        if n["decision"].startswith("DUP") and s and s["status"] == "EXTRACTED":
            s["status"], s["dup_of"] = "DUP", n["big_doc"]
            reasons[s["doc_id"]].append(n["decision"][5:])

    # 3. manual overrides (always win)
    for o in ov:
        r = reg.get(o["doc_id"])
        if not r:
            continue
        r[o["field"]] = o["value"]
        if o["reason"]:
            reasons[r["doc_id"]].append(o["reason"])

    # 4. resolve DUP chains, finalize status
    for r in active:
        seen = set()
        while r["dup_of"] in reg and reg[r["dup_of"]]["status"] in ("DUP", "SKIP", "OLD_REV") and r["dup_of"] not in seen:
            seen.add(r["dup_of"])
            r["dup_of"] = reg[r["dup_of"]]["dup_of"] or r["dup_of"]
        if r["status"] == "EXTRACTED":
            r["status"] = "CLASSIFIED"
        if r["status"] in ("DUP", "SKIP", "OLD_REV"):
            r["priority"] = ""
        r["session"] = args.session if r["doc_id"] in reasons else r["session"]
        if reasons.get(r["doc_id"]):
            r["note"] = " | ".join(x for x in [r["note"], TAG + " " + "; ".join(reasons[r["doc_id"]])[:180]] if x)
        elif r["status"] != "CLASSIFIED":
            r["note"] = " | ".join(x for x in [r["note"], TAG + " rule"] if x)

    # report
    st = collections.Counter(r["status"] for r in active)
    print(f"=== AP DUNG RA SOAT: {len(active)} tai lieu ===")
    print("Trang thai:", dict(st))
    pr = collections.Counter(r["priority"] for r in active if r["status"] == "CLASSIFIED")
    pg = collections.Counter()
    for r in active:
        if r["status"] == "CLASSIFIED":
            pg[r["priority"]] += int(r["pages"] or 0)
    for p in "ABC":
        print(f"  Uu tien {p}: {pr[p]:4d} file {pg[p]:7d} trang")
    print("Gan trung:", dict(collections.Counter(n["decision"].split(":")[0] for n in near)))
    if unknown:
        print("!! override doc_id khong ton tai:", unknown)
    print("\nUu tien A theo hang:")
    a = collections.Counter((r["vendor"], r["family"] or "-") for r in active if r["priority"] == "A" and r["status"] == "CLASSIFIED")
    for (v, f), c in sorted(a.items()):
        print(f"  {v:16s} {f:16s} {c}")
    if args.dry_run:
        return 0

    with open(NEAR, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(near[0].keys()) if near else ["decision"])
        w.writeheader()
        w.writerows(near)
    with open(REVIEW, "w", newline="", encoding="utf-8-sig") as fh:
        fields = ["doc_id", "group", "pages", "status", "priority", "vendor", "family", "doc_type", "doc_code",
                  "revision", "lang", "title", "dup_of", "note", "path"]
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in sorted(active, key=lambda r: (r["status"] != "CLASSIFIED", r["priority"] or "Z", r["group"], r["path"])):
            w.writerow(r)
    save_registry(reg_rows)
    print(f"\nDa ghi registry, {NEAR.relative_to(ROOT)}, {REVIEW.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

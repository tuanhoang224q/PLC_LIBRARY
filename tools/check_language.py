#!/usr/bin/env python3
"""Count Vietnamese text in library folders (GOAL_MAP section 3B, package L0).

The library is English-only. This script reports, per folder, how many text
files still contain Vietnamese characters. Report mode (default) always exits 0.
`--strict DIR [DIR...]` exits 1 if any listed folder still has Vietnamese text
(used by L7 once a folder is finished).

Usage:
  python tools/check_language.py                 # report
  python tools/check_language.py --write-baseline
  python tools/check_language.py --strict 20_structured/instructions/iec_61131_3_1996
  python tools/check_language.py --list 40_rules # list files with sample lines
  python tools/check_language.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tracking/optimization/language_baseline.json"

# Folders/files that must be English-only. Everything else (00_raw, 10_processed,
# tracking, GOAL_MAP.md, CLAUDE.md, 60_index) is out of scope or allowlisted.
SCOPE = [
    "20_structured", "30_templates", "40_rules", "50_eval",
    "tools", ".claude/skills", "docs", "requirements.txt",
]
# Archived / third-party / generated data that may legitimately keep Vietnamese.
ALLOW_PARTS = {"__pycache__", "ablation", "archive", "tessdata", "history"}
ALLOW_FILES = {"tools/check_language.py"}  # contains the Vietnamese character class
EXTENSIONS = {".json", ".md", ".py", ".st", ".il", ".xml", ".csv", ".txt", ".yml", ".yaml"}

# Characters specific to Vietnamese (not shared with French/German/Spanish):
# base letters ă â đ ê ô ơ ư and all tone-marked vowels.
VI_CHARS = (
    "ăâđêôơư"
    "ạảấầẩẫậắằẳẵặ"
    "ẹẻẽếềểễệ"
    "ỉị"
    "ọỏốồổỗộớờởỡợ"
    "ụủứừửữự"
    "ỳỵỷỹ"
)
VI_RE = re.compile("[" + VI_CHARS + VI_CHARS.upper() + "]")


def iter_files(paths: list[str] | None = None):
    for entry in paths or SCOPE:
        base = ROOT / entry
        files = [base] if base.is_file() else sorted(base.rglob("*")) if base.is_dir() else []
        for path in files:
            if not path.is_file() or path.suffix not in EXTENSIONS and path.name != "requirements.txt":
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in ALLOW_FILES or ALLOW_PARTS & set(path.relative_to(ROOT).parts):
                continue
            yield path, rel


def scan_text(text: str) -> int:
    return len(VI_RE.findall(text))


def scan(paths: list[str] | None = None) -> dict:
    per_dir: dict[str, dict[str, int]] = {}
    files_with: list[tuple[str, int]] = []
    total = 0
    for path, rel in iter_files(paths):
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        total += 1
        key = "/".join(rel.split("/")[:2]) if rel.count("/") >= 2 else rel.split("/")[0]
        row = per_dir.setdefault(key, {"files": 0, "vietnamese_files": 0, "vietnamese_chars": 0})
        row["files"] += 1
        count = scan_text(text)
        if count:
            row["vietnamese_files"] += 1
            row["vietnamese_chars"] += count
            files_with.append((rel, count))
    return {
        "scanned_files": total,
        "vietnamese_files": len(files_with),
        "vietnamese_chars": sum(c for _, c in files_with),
        "by_folder": dict(sorted(per_dir.items())),
        "_files": files_with,
    }


def print_report(result: dict) -> None:
    print(f"scanned {result['scanned_files']} files; Vietnamese in {result['vietnamese_files']} files "
          f"({result['vietnamese_chars']} chars)")
    print(f"{'folder':58} {'files':>6} {'with VI':>8} {'VI chars':>9}")
    for key, row in result["by_folder"].items():
        if row["vietnamese_files"]:
            print(f"{key:58} {row['files']:>6} {row['vietnamese_files']:>8} {row['vietnamese_chars']:>9}")


def self_test() -> int:
    assert scan_text("Start the motor") == 0
    assert scan_text("Khởi động động cơ") > 0
    assert scan_text("café Straße señor") == 0  # other languages are not flagged
    assert scan_text("Đ") == 1
    print("check_language self-test PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", nargs="+", metavar="PATH", help="fail if these paths contain Vietnamese")
    ap.add_argument("--list", nargs="+", metavar="PATH", help="list files with Vietnamese under these paths")
    ap.add_argument("--write-baseline", action="store_true", help=f"write {BASELINE.relative_to(ROOT).as_posix()}")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if args.strict:
        result = scan(args.strict)
        print_report(result)
        if not result["scanned_files"]:
            print("strict: FAIL (no files scanned; wrong path or allowlisted)")
            return 1
        if result["vietnamese_files"]:
            for rel, count in result["_files"][:20]:
                print(f"  VI {count:>5}  {rel}")
            return 1
        print("strict: PASS (no Vietnamese)")
        return 0
    if args.list:
        for rel, count in sorted(scan(args.list)["_files"], key=lambda x: -x[1]):
            print(f"{count:>6}  {rel}")
        return 0
    result = scan()
    print_report(result)
    if args.write_baseline:
        out = {k: v for k, v in result.items() if k != "_files"}
        out["top_files"] = [{"path": p, "chars": c} for p, c in sorted(result["_files"], key=lambda x: -x[1])[:50]]
        BASELINE.parent.mkdir(parents=True, exist_ok=True)
        BASELINE.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {BASELINE.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())

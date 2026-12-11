#!/usr/bin/env python3
"""Run the PLC_LIBRARY regression checks in a repeatable sequence."""

from __future__ import annotations

import argparse
import json
import sqlite3
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
REPORT_PATH = ROOT / "tracking/optimization/ci_last.json"


def group_names(folder: Path) -> list[str]:
    if not folder.is_dir():
        return []
    return sorted(path.name for path in folder.iterdir() if path.is_dir())


def check_library_command() -> list[str]:
    wrapper = "\n".join([
        "import sys",
        "from pathlib import Path",
        "repo = Path(sys.argv[1])",
        "sys.path.insert(0, str(repo / 'tools'))",
        "import check_library",
        "check_library.ROOT = repo",
        "check_library.write_report = lambda *_args, **_kwargs: (repo / 'tracking/optimization/integrity_report.json', repo / 'tracking/optimization/integrity_report.md')",
        "sys.argv = ['check_library.py']",
        "raise SystemExit(check_library.main())",
    ])
    return [PYTHON, "-c", wrapper, str(ROOT)]


def quick_steps() -> list[tuple[str, list[str]]]:
    steps = [
        ("self-test check_library", [PYTHON, "tools/check_library.py", "--self-test"]),
        ("self-test validate_rules", [PYTHON, "tools/validate_rules.py", "--self-test"]),
        ("self-test knowledge_issues", [PYTHON, "tools/knowledge_issues.py", "--self-test"]),
        ("self-test verification_levels", [PYTHON, "tools/verification_levels.py", "--self-test"]),
        ("self-test plc_templates", [PYTHON, "tools/plc_templates.py", "--self-test"]),
        ("self-test evaluate_code_eval", [PYTHON, "tools/evaluate_code_eval.py", "--self-test"]),
        ("self-test check_language", [PYTHON, "tools/check_language.py", "--self-test"]),
        ("language report", [PYTHON, "tools/check_language.py"]),
        ("language strict (finished folders)", [PYTHON, "tools/check_language.py", "--strict",
            "20_structured", "30_templates", "40_rules", "50_eval", ".claude/skills", "docs"]),
    ]
    for group in group_names(ROOT / "20_structured/instructions"):
        steps.append((
            f"validate_knowledge instruction/{group}",
            [PYTHON, "tools/validate_knowledge.py", "--group", group, "--kind", "instruction", "--no-report"],
        ))
    for group in group_names(ROOT / "20_structured/error_codes"):
        steps.append((
            f"validate_knowledge error_code/{group}",
            [PYTHON, "tools/validate_knowledge.py", "--group", group, "--kind", "error_code", "--no-report"],
        ))
    steps.extend([
        ("validate_memory_map", [PYTHON, "tools/validate_memory_map.py"]),
        ("validate_rules", [PYTHON, "tools/validate_rules.py"]),
        ("check_library", check_library_command()),
        ("knowledge_issues check", [PYTHON, "tools/knowledge_issues.py", "check"]),
        ("verification_levels check", [PYTHON, "tools/verification_levels.py", "check"]),
    ])
    return steps


def eval_in_temp_command(temp_root: Path) -> list[str]:
    wrapper = "\n".join([
        "import shutil, sys",
        "from pathlib import Path",
        "repo = Path(sys.argv[1])",
        "isolated = Path(sys.argv[2])",
        "sys.path.insert(0, str(repo / 'tools'))",
        "import evaluate_eval",
        "tracking = isolated / 'tracking'",
        "tracking.mkdir(parents=True, exist_ok=True)",
        "shutil.copy2(repo / 'tracking/registry.csv', tracking / 'registry.csv')",
        "baseline = repo / 'tracking/eval_baseline.json'",
        "if baseline.is_file(): shutil.copy2(baseline, tracking / baseline.name)",
        "evaluate_eval.ROOT = isolated",
        "sys.argv = ['evaluate_eval.py', '--eval', str(repo / '50_eval/eval_v0.json'), '--session', 'ci']",
        "raise SystemExit(evaluate_eval.main())",
    ])
    return [PYTHON, "-c", wrapper, str(ROOT), str(temp_root)]


def search_in_temp_command(report_path: Path) -> list[str]:
    wrapper = "\n".join([
        "import runpy, sys",
        "from pathlib import Path",
        "repo = Path(sys.argv[1])",
        "report = Path(sys.argv[2])",
        "original_write_text = Path.write_text",
        "def redirected_write_text(path, data, *args, **kwargs):",
        "    if path == repo / 'tracking/search_eval.json': path = report",
        "    return original_write_text(path, data, *args, **kwargs)",
        "Path.write_text = redirected_write_text",
        "sys.argv = ['evaluate_search.py', str(repo)]",
        "runpy.run_path(str(repo / 'tools/evaluate_search.py'), run_name='__main__')",
    ])
    return [PYTHON, "-c", wrapper, str(ROOT), str(report_path)]


def database_status() -> tuple[bool, str]:
    path = ROOT / "60_index/library.db"
    if not path.is_file():
        return False, f"Không tìm thấy {path.relative_to(ROOT).as_posix()}"
    try:
        uri = f"file:{path.resolve().as_posix()}?mode=ro"
        with sqlite3.connect(uri, uri=True, timeout=2) as connection:
            connection.execute("SELECT name FROM sqlite_master LIMIT 1").fetchone()
    except sqlite3.Error as error:
        return False, f"SQLite {type(error).__name__}: {error}"
    return True, "opened read-only"


def full_steps(temp_root: Path, db_available: bool, db_error: str) -> list[tuple[str, list[str], str | None]]:
    steps: list[tuple[str, list[str], str | None]] = [
        ("evaluate_ladder", [PYTHON, "tools/evaluate_ladder.py", "--no-report"], None),
    ]
    for group in group_names(ROOT / "30_templates"):
        steps.append((
            f"evaluate_templates/{group}",
            [PYTHON, "tools/evaluate_templates.py", "--group", group, "--no-report"],
            None,
        ))
    steps.append((
        "evaluate_code_eval",
        [PYTHON, "tools/evaluate_code_eval.py", "--json", str(temp_root / "code_eval.json")],
        None,
    ))
    if db_available:
        steps.append(("evaluate_eval", eval_in_temp_command(temp_root / "eval_root"), None))
        if (ROOT / "tools/evaluate_search.py").is_file():
            steps.append(("evaluate_search", search_in_temp_command(temp_root / "search_eval.json"), None))
    else:
        steps.append(("evaluate_eval", [PYTHON, "tools/evaluate_eval.py"], f"SKIP do không mở được database: {db_error}"))
        if (ROOT / "tools/evaluate_search.py").is_file():
            steps.append(("evaluate_search", [PYTHON, "tools/evaluate_search.py"], f"SKIP do không mở được database: {db_error}"))
    steps.append(("evaluate_mcp_tools", [PYTHON, "tools/evaluate_mcp_tools.py", "--no-report"], None))
    return steps


def run_step(name: str, command: list[str], timeout: int = 180) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        result = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        status = "PASS" if result.returncode == 0 else "FAIL"
        return {
            "name": name,
            "status": status,
            "returncode": result.returncode,
            "duration_seconds": round(time.perf_counter() - started, 3),
            "command": command,
            "stdout_tail": result.stdout[-4000:],
            "stderr_tail": result.stderr[-2000:],
        }
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout or ""
        stderr = error.stderr or ""
        if isinstance(stdout, bytes):
            stdout = stdout.decode("utf-8", errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode("utf-8", errors="replace")
        return {
            "name": name,
            "status": "FAIL",
            "returncode": None,
            "duration_seconds": round(time.perf_counter() - started, 3),
            "command": command,
            "stdout_tail": stdout[-4000:],
            "stderr_tail": stderr[-2000:],
            "reason": f"Timeout sau {timeout} giây",
        }


def skipped_step(name: str, command: list[str], reason: str) -> dict[str, Any]:
    return {
        "name": name,
        "status": "SKIP",
        "returncode": None,
        "duration_seconds": 0.0,
        "command": command,
        "stdout_tail": "",
        "stderr_tail": "",
        "reason": reason.removeprefix("SKIP "),
    }


def write_report(report: dict[str, Any]) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def self_test() -> int:
    quick = quick_steps()
    names = [name for name, _command in quick]
    assert "check_library" in names
    assert "validate_memory_map" in names
    assert "knowledge_issues check" in names
    assert "verification_levels check" in names
    assert any("validate_knowledge instruction/" in name for name in names)
    assert any("validate_knowledge error_code/" in name for name in names)
    with tempfile.TemporaryDirectory(prefix="plc_library_ci_test_") as temporary:
        full = full_steps(Path(temporary), False, "database unavailable")
        full_names = [name for name, _command, _skip in full]
        assert "evaluate_ladder" in full_names
        assert "evaluate_code_eval" in full_names
        assert "evaluate_mcp_tools" in full_names
        assert "evaluate_eval" in full_names
        assert "evaluate_search" in full_names
    print("PASS ci self-test")
    return 0


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Kiểm tra hồi quy nhanh, mục tiêu dưới 2 phút")
    mode.add_argument("--full", action="store_true", help="Chạy quick và toàn bộ evaluator")
    parser.add_argument("--self-test", action="store_true", help="Chạy self-test của bộ điều phối CI")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not (args.quick or args.full):
        parser.error("Chọn --quick hoặc --full")

    mode_name = "full" if args.full else "quick"
    started = time.perf_counter()
    db_available, db_error = database_status() if args.full else (False, "DB không được kiểm tra ở quick mode")
    results: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="plc_library_ci_") as temporary:
        for name, command in quick_steps():
            results.append(run_step(name, command, timeout=90))
        if args.full:
            for name, command, skip_reason in full_steps(Path(temporary), db_available, db_error):
                if skip_reason:
                    results.append(skipped_step(name, command, skip_reason))
                else:
                    results.append(run_step(name, command, timeout=240))

    counts = {status.lower(): sum(result["status"] == status for result in results) for status in ("PASS", "FAIL", "SKIP")}
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "root": str(ROOT),
        "mode": mode_name,
        "duration_seconds": round(time.perf_counter() - started, 3),
        "database": {"available": db_available, "detail": db_error},
        "summary": {"total": len(results), **counts},
        "steps": results,
    }
    write_report(report)

    print(f"{'STEP':52} {'STATUS':7} {'SECONDS':>8}")
    print("-" * 70)
    for result in results:
        print(f"{result['name'][:52]:52} {result['status']:7} {result['duration_seconds']:8.3f}")
    print("-" * 70)
    print(
        f"{mode_name.upper()}: PASS={counts['pass']} FAIL={counts['fail']} SKIP={counts['skip']} "
        f"TIME={report['duration_seconds']:.3f}s"
    )
    print(f"Report: {REPORT_PATH.relative_to(ROOT).as_posix()}")
    return 1 if counts["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

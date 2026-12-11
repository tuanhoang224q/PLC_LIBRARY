#!/usr/bin/env python3
"""Blindly grade PLC_LIBRARY ablation outputs and audit their run logs."""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import statistics
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TASKS = ("T1", "T2")
CONFIG_NAMES = ("A", "B", "C")
MCP_CALL_RE = re.compile(r"mcp_server\.py\s+call\b", re.IGNORECASE)
READ_SIGNAL_RE = re.compile(
    r"\b(read(?:ing)?|open(?:ed|ing)?|cat|type|get-content|read_file|read_text|read_document|read_text_file|open_file|load_file)\b|"
    r"mcp_server\.py\s+call\s+\w*(?:read|open|file|document|template)\w*",
    re.IGNORECASE,
)
FORBIDDEN_PATH_RE = re.compile(
    r"(?i)(?:CLAUDE\.md|GOAL_MAP\.md|SESSION_LOG(?:\.[\w-]+)?|60_index[\\/]library\.db|(?:^|[\s\"'=:/\\])(?:50_eval|tracking)[\\/])"
)
PATH_RE = re.compile(
    r"(?i)(?:10_processed[\\/][\w .()\\/-]+?\.(?:md|txt|json|pdf)|"
    r"20_structured[\\/][\w .()\\/-]+?\.(?:md|txt|json|csv)|"
    r"30_templates[\\/][\w .()\\/-]+?\.(?:md|txt|json|csv)|"
    r"CLAUDE\.md|GOAL_MAP\.md|SESSION_LOG(?:\.[\w-]+)?|"
    r"60_index[\\/]library\.db|50_eval[\\/][\w .()\\/-]+?\.(?:md|txt|json|csv)|"
    r"tracking[\\/][\w .()\\/-]+?\.(?:md|txt|json|csv))"
)


def read_text(path: Path) -> str:
    content = path.read_bytes()
    if content.startswith((b"\xff\xfe", b"\xfe\xff")):
        return content.decode("utf-16")
    return content.decode("utf-8-sig")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def load_gold(gold_dir: Path) -> dict[str, dict[str, Any]]:
    gold: dict[str, dict[str, Any]] = {}
    for task in TASKS:
        path = gold_dir / f"{task}.json"
        if not path.is_file():
            raise FileNotFoundError(f"Chưa có gold {task}: {path}")
        data = json.loads(read_text(path))
        if data.get("task") != task or not isinstance(data.get("expect"), dict):
            raise ValueError(f"Gold không hợp lệ: {path}")
        gold[task] = data
    return gold


def contains_term(text: str, term: Any) -> bool:
    value = str(term).strip()
    if not value:
        return False
    pattern = re.escape(value)
    return re.search(rf"(?<![\w]){pattern}(?![\w])", text, re.IGNORECASE) is not None


def term_coverage(text: str, values: list[Any]) -> tuple[float, int, int]:
    terms = [str(value) for value in values if str(value).strip()]
    if not terms:
        return 1.0, 0, 0
    hits = sum(1 for term in terms if contains_term(text, term))
    return hits / len(terms), hits, len(terms)


def constraint_keyword_groups(value: Any) -> list[list[str]]:
    if not isinstance(value, list):
        return []
    groups: list[list[str]] = []
    for item in value:
        if isinstance(item, list):
            group = [str(part) for part in item if str(part).strip()]
        elif str(item).strip():
            group = [str(item)]
        else:
            group = []
        if group:
            groups.append(group)
    return groups


def keyword_group_coverage(text: str, groups: list[list[str]]) -> tuple[float, int, int]:
    if not groups:
        return 1.0, 0, 0
    hits = sum(1 for group in groups if any(contains_term(text, term) for term in group))
    return hits / len(groups), hits, len(groups)


def address_values(expect: dict[str, Any]) -> list[str]:
    result: list[str] = []
    for item in expect.get("addresses", []):
        if isinstance(item, dict):
            if item.get("text"):
                result.append(str(item["text"]))
            if item.get("area"):
                result.append(str(item["area"]))
    return result


def expected_page_numbers(pages: Any) -> list[int]:
    if not isinstance(pages, list):
        return []
    return [int(value) for value in pages if str(value).isdigit()]


def cited_pages_near_source(text: str, doc_id: str) -> set[int]:
    pages: set[int] = set()
    for match in re.finditer(re.escape(doc_id), text, re.IGNORECASE):
        start = max(0, match.start() - 180)
        end = min(len(text), match.end() + 260)
        context = text[start:end]
        for page_match in re.finditer(
            r"\b(?:pp?\.?|pages?|trang)\s*((?:\d+\s*(?:[-–—]\s*\d+)?)(?:\s*[,;]\s*\d+\s*(?:[-–—]\s*\d+)?)*)",
            context,
            re.IGNORECASE,
        ):
            for number_match in re.finditer(r"(\d+)\s*(?:[-–—]\s*(\d+))?", page_match.group(1)):
                first = int(number_match.group(1))
                last = int(number_match.group(2)) if number_match.group(2) else first
                low, high = sorted((first, last))
                pages.update(range(low, high + 1))
    return pages


def source_coverage(text: str, sources: Any) -> tuple[float, list[dict[str, Any]]]:
    if not isinstance(sources, list) or not sources:
        return 1.0, []
    source_scores: list[float] = []
    details: list[dict[str, Any]] = []
    for source in sources:
        if not isinstance(source, dict) or not source.get("doc_id"):
            continue
        doc_id = str(source["doc_id"])
        found = contains_term(text, doc_id)
        expected_pages = expected_page_numbers(source.get("pages", []))
        cited_pages = cited_pages_near_source(text, doc_id) if found else set()
        page_coverage = (
            sum(1 for page in expected_pages if page in cited_pages) / len(expected_pages)
            if expected_pages
            else 1.0
        )
        score = (0.5 if found else 0.0) + (0.5 * page_coverage if found else 0.0)
        source_scores.append(score)
        details.append(
            {
                "doc_id": doc_id,
                "found": found,
                "expected_pages": expected_pages,
                "cited_pages": sorted(cited_pages),
            }
        )
    if not source_scores:
        return 0.0, details
    return sum(source_scores) / len(source_scores), details


def grade_response(task: str, expect: dict[str, Any], response: str) -> dict[str, Any]:
    primary_key = "instruction_ids" if task == "T1" else "template_ids"
    primary_values = list(expect.get(primary_key, []))
    mnemonic_values = list(expect.get("mnemonics", []))
    operand_values = list(expect.get("operand_names", []))
    constraint_groups = constraint_keyword_groups(expect.get("constraint_keywords", []))
    addresses = address_values(expect)
    template_files = list(expect.get("template_files", []))

    categories = [
        ("primary", term_coverage(response, primary_values)[0], bool(primary_values), 15.0),
        ("mnemonics", term_coverage(response, mnemonic_values)[0], bool(mnemonic_values), 7.0),
        ("operands", term_coverage(response, operand_values)[0], bool(operand_values), 6.0),
        ("constraints", keyword_group_coverage(response, constraint_groups)[0], bool(constraint_groups), 4.0),
        ("addresses", term_coverage(response, addresses)[0], bool(addresses), 3.0),
        ("template_files", term_coverage(response, template_files)[0], bool(template_files), 7.0),
    ]
    present_weight = sum(weight for _, _, present, weight in categories if present)
    technical_raw = sum(weight * coverage for _, coverage, present, weight in categories if present)
    technical_score = 35.0 * technical_raw / present_weight if present_weight else 35.0

    relevance_terms = primary_values + mnemonic_values + operand_values + addresses + template_files
    term_hits = term_coverage(response, relevance_terms)[1]
    term_count = term_coverage(response, relevance_terms)[2]
    group_hits = keyword_group_coverage(response, constraint_groups)[1]
    group_count = keyword_group_coverage(response, constraint_groups)[2]
    relevance_ratio = (term_hits + group_hits) / (term_count + group_count) if term_count + group_count else 1.0
    relevance_score = 25.0 * relevance_ratio

    source_ratio, source_details = source_coverage(response, expect.get("sources", []))
    source_score = 20.0 * source_ratio

    vendor_terms = list(expect.get("vendor_terms", []))
    vendor_ratio = term_coverage(response, vendor_terms)[0]
    forbidden_terms = list(expect.get("forbidden_terms", []))
    forbidden_hits = [str(term) for term in forbidden_terms if contains_term(response, str(term))]
    vendor_score = max(0.0, 15.0 * vendor_ratio - min(15.0, 5.0 * len(forbidden_hits)))

    completeness_checks = [
        (bool(primary_values), term_coverage(response, primary_values)[0] > 0),
        (bool(mnemonic_values), term_coverage(response, mnemonic_values)[0] > 0),
        (bool(operand_values), term_coverage(response, operand_values)[0] > 0),
        (bool(constraint_groups), keyword_group_coverage(response, constraint_groups)[0] > 0),
        (bool(addresses), term_coverage(response, addresses)[0] > 0),
        (bool(expect.get("sources", [])), source_coverage(response, expect.get("sources", []))[0] > 0),
        (bool(vendor_terms), vendor_ratio > 0),
        (bool(template_files), term_coverage(response, template_files)[0] > 0),
    ]
    required_checks = [passed for required, passed in completeness_checks if required]
    completeness_score = 5.0 * sum(required_checks) / len(required_checks) if required_checks else 5.0

    return {
        "technical": round(technical_score, 2),
        "relevance": round(relevance_score, 2),
        "sources": round(source_score, 2),
        "vendor": round(vendor_score, 2),
        "completeness": round(completeness_score, 2),
        "total": round(technical_score + relevance_score + source_score + vendor_score + completeness_score, 2),
        "forbidden_terms": forbidden_hits,
        "source_details": source_details,
    }


_EXEC_END_RE = re.compile(r"^\s*(?:succeeded|exited \d+) in \d+ms:")


def audit_lines(log: str) -> list[str]:
    """Dòng cần audit. Log Codex có khối `exec` + lệnh + kết quả: chỉ xét phần LỆNH,
    không xét kết quả (agent in mã nguồn chứa 'tracking/registry.csv' không phải là mở file đó).
    Log không có khối `exec` (định dạng khác) thì giữ hành vi cũ: xét mọi dòng."""
    lines = log.splitlines()
    if "exec" not in lines:
        return lines
    commands: list[str] = []
    index = 0
    while index < len(lines):
        if lines[index] == "exec":
            index += 1
            block: list[str] = []
            while index < len(lines) and not _EXEC_END_RE.match(lines[index]):
                block.append(lines[index])
                index += 1
            commands.append(" ".join(block))
        else:
            index += 1
    return commands


def audit_run(run_dir: Path) -> dict[str, Any]:
    log_path = run_dir / "run.log"
    prompt_path = run_dir / "prompt.md"
    response_path = run_dir / "response.md"
    log = read_text(log_path) if log_path.is_file() else ""
    prompt = read_text(prompt_path) if prompt_path.is_file() else ""
    response = read_text(response_path) if response_path.is_file() else ""

    files_read: set[str] = set()
    forbidden_reads: set[str] = set()
    for line in audit_lines(log):
        if re.search(r"\b(?:do not|don't|never|must not)\s+(?:read|open|load|access)\b", line, re.IGNORECASE):
            continue
        if not READ_SIGNAL_RE.search(line):
            continue
        for match in PATH_RE.finditer(line):
            path = match.group(0).rstrip(".,;:)]}>")
            files_read.add(path.replace("\\", "/"))
        if FORBIDDEN_PATH_RE.search(line):
            forbidden_reads.add(line.strip()[:240])

    chars = len(prompt) + len(log) + len(response)
    return {
        "mcp_calls": len(MCP_CALL_RE.findall(log)),
        "files_read": sorted(files_read),
        "forbidden_reads": sorted(forbidden_reads),
        "estimated_tokens": round(chars / 4),
        "log_present": log_path.is_file(),
        "response_present": response_path.is_file(),
    }


def load_key(key_path: Path) -> dict[str, Any]:
    if not key_path.is_file():
        raise FileNotFoundError(f"Thiếu key ánh xạ bí mật: {key_path}")
    data = json.loads(read_text(key_path))
    if not isinstance(data.get("runs"), dict):
        raise ValueError(f"Key không hợp lệ: {key_path}")
    return data


def grade_all(runs_dir: Path, gold: dict[str, dict[str, Any]], key_data: dict[str, Any]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for run_code, metadata in key_data["runs"].items():
        run_dir = runs_dir / run_code
        if not run_dir.is_dir():
            continue
        task = metadata.get("task")
        if task not in gold:
            continue
        audit = audit_run(run_dir)
        if not audit["response_present"]:
            results.append(
                {
                    "run_code": run_code,
                    "task": task,
                    "configuration": metadata.get("configuration"),
                    "repeat": metadata.get("repeat"),
                    "status": "missing response.md",
                    "audit": audit,
                    "score": None,
                    "serious_errors": ["missing response"],
                }
            )
            continue

        response = read_text(run_dir / "response.md")
        score = grade_response(task, gold[task]["expect"], response)
        serious_errors = list(score["forbidden_terms"])
        if audit["forbidden_reads"]:
            serious_errors.append("forbidden file read")
        results.append(
            {
                "run_code": run_code,
                "task": task,
                "configuration": metadata.get("configuration"),
                "repeat": metadata.get("repeat"),
                "status": "graded",
                "audit": audit,
                "score": score,
                "serious_errors": serious_errors,
            }
        )
    return results


def median_by_configuration(results: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
    summaries: list[dict[str, Any]] = []
    for config in CONFIG_NAMES:
        all_config_rows = [row for row in results if row.get("configuration") == config]
        rows = [
            row for row in all_config_rows if row.get("score") is not None
        ]
        if not all_config_rows:
            continue
        scores = [float(row["score"]["total"]) for row in rows]
        tokens = [int(row["audit"]["estimated_tokens"]) for row in rows]
        serious_count = sum(bool(row["serious_errors"]) for row in all_config_rows)
        summaries.append(
            {
                "configuration": config,
                "n": len(rows),
                "median_score": round(statistics.median(scores), 2) if scores else None,
                "median_tokens": round(statistics.median(tokens)) if tokens else None,
                "serious_runs": serious_count,
            }
        )

    eligible = [row for row in summaries if row["serious_runs"] == 0 and row["median_score"] is not None]
    if not eligible:
        return summaries, "Chưa chọn được cấu hình vì mọi cấu hình đã chạy đều có lỗi nghiêm trọng."

    ranked = sorted(eligible, key=lambda row: (-row["median_score"], row["median_tokens"], row["configuration"]))
    winner = ranked[0]
    if len(ranked) == 1:
        return summaries, f"Chọn {winner['configuration']} vì là cấu hình duy nhất không có lỗi nghiêm trọng."

    runner_up = ranked[1]
    gap = winner["median_score"] - runner_up["median_score"]
    if gap >= 2.0:
        decision = f"Chọn {winner['configuration']} vì median cao hơn cấu hình kế tiếp {gap:.2f} điểm và không có lỗi nghiêm trọng."
    elif winner["median_tokens"] < runner_up["median_tokens"]:
        decision = f"Chọn {winner['configuration']} vì điểm cách dưới 2 và median token thấp hơn."
    elif winner["median_tokens"] == runner_up["median_tokens"]:
        decision = "Chưa phân định: điểm cách dưới 2 và median token bằng nhau."
    else:
        decision = f"Chọn {runner_up['configuration']} vì điểm cách dưới 2 và median token thấp hơn."
    return summaries, decision


def render_report(results: list[dict[str, Any]], summaries: list[dict[str, Any]] | None, decision: str | None) -> str:
    lines = [
        "# Ablation grading report",
        "",
        "Bảng ẩn danh. Mã lượt không tiết lộ task, cấu hình hoặc lần lặp.",
        "",
        "| Run code | Trạng thái | Tổng | Kỹ thuật /35 | Liên quan /25 | Nguồn /20 | Hãng /15 | Đủ /5 | MCP calls | File đọc | File cấm | Token ước lượng |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in results:
        score = row.get("score") or {}
        audit = row["audit"]
        lines.append(
            "| {code} | {status} | {total} | {technical} | {relevance} | {sources} | {vendor} | {complete} | {calls} | {files} | {forbidden} | {tokens} |".format(
                code=row["run_code"],
                status=row["status"],
                total=score.get("total", "—"),
                technical=score.get("technical", "—"),
                relevance=score.get("relevance", "—"),
                sources=score.get("sources", "—"),
                vendor=score.get("vendor", "—"),
                complete=score.get("completeness", "—"),
                calls=audit["mcp_calls"],
                files=len(audit["files_read"]),
                forbidden=len(audit["forbidden_reads"]),
                tokens=audit["estimated_tokens"],
            )
        )

    if summaries is not None:
        lines.extend(
            [
                "",
                "## Median theo cấu hình",
                "",
                "| Cấu hình | Số lượt | Median điểm | Median token | Lượt có lỗi nghiêm trọng |",
                "|---|---:|---:|---:|---:|",
            ]
        )
        for row in summaries:
            lines.append(
                f"| {row['configuration']} | {row['n']} | {row['median_score'] if row['median_score'] is not None else '—'} | {row['median_tokens'] if row['median_tokens'] is not None else '—'} | {row['serious_runs']} |"
            )
        lines.extend(["", f"Quyết định. {decision}"])

    lines.extend(["", "## Audit chi tiết", ""])
    for row in results:
        audit = row["audit"]
        lines.append(f"### {row['run_code']}")
        if audit["files_read"]:
            lines.extend(["", "File đọc được nhận diện trong `run.log`.", ""])
            lines.extend(f"- `{path}`" for path in audit["files_read"])
        else:
            lines.extend(["", "Không nhận diện được đường dẫn file đọc trong `run.log`."])
        if audit["forbidden_reads"]:
            lines.extend(["", "Dòng log có dấu hiệu đọc file cấm.", ""])
            lines.extend(f"- `{line}`" for line in audit["forbidden_reads"])
        lines.append("")

    lines.extend(
        [
            "",
            "## Cách chấm",
            "",
            "Điểm từ khóa là heuristic dựa trên đối sánh chuỗi chính xác, không thay thế review ngữ nghĩa của kỹ sư. Nguồn được tính khi `doc_id` xuất hiện gần chỉ dấu trang `p.` / `pp.` / `page` / `trang`. Token ước lượng = tổng ký tự prompt + log + response chia 4, không phải usage do model báo.",
            "",
        ]
    )
    return "\n".join(lines)


def write_outputs(runs_dir: Path, results: list[dict[str, Any]], summaries: list[dict[str, Any]] | None, decision: str | None) -> None:
    runs_dir.mkdir(parents=True, exist_ok=True)
    csv_path = runs_dir / "grades_anonymous.csv"
    fields = [
        "run_code", "status", "total", "technical", "relevance", "sources", "vendor",
        "completeness", "mcp_calls", "files_read", "forbidden_reads", "estimated_tokens",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in results:
            score = row.get("score") or {}
            audit = row["audit"]
            writer.writerow(
                {
                    "run_code": row["run_code"],
                    "status": row["status"],
                    "total": score.get("total", ""),
                    "technical": score.get("technical", ""),
                    "relevance": score.get("relevance", ""),
                    "sources": score.get("sources", ""),
                    "vendor": score.get("vendor", ""),
                    "completeness": score.get("completeness", ""),
                    "mcp_calls": audit["mcp_calls"],
                    "files_read": len(audit["files_read"]),
                    "forbidden_reads": len(audit["forbidden_reads"]),
                    "estimated_tokens": audit["estimated_tokens"],
                }
            )
    report_path = runs_dir / "grade_report.md"
    report_path.write_text(render_report(results, summaries, decision), encoding="utf-8", newline="\n")


def self_test() -> None:
    test_root = ROOT / "50_eval" / "ablation" / "selftest" / "grade_ablation"
    if test_root.exists():
        shutil.rmtree(test_root)
    test_root.mkdir(parents=True)

    expect = {
        "instruction_ids": ["VEI-DRVA-001"],
        "mnemonics": ["DRVA"],
        "operand_names": ["S1", "D1", "N"],
        "constraint_keywords": [["absolute positioning", "absolute move"], ["pulse output", "PTO"]],
        "addresses": [{"text": "Y0", "area": "pulse output"}, {"text": "Y1", "area": "direction output"}],
        "sources": [{"doc_id": "VEI-MOTION-001", "pages": [12, 13, 15, 16]}],
        "vendor_terms": ["Veichi", "VC1"],
        "forbidden_terms": ["Mitsubishi", "FX5U"],
    }
    gold_dir = test_root / "gold"
    write_json(gold_dir / "T1.json", {"task": "T1", "prompt": "fixture", "family": "Veichi VC", "expect": expect})
    write_json(
        gold_dir / "T2.json",
        {
            "task": "T2",
            "prompt": "fixture",
            "family": "Veichi VC",
            "expect": {
                "template_ids": ["TMP-CLAMP-001"],
                "template_files": ["CLAMP_CYLINDER_1START.md"],
                "vendor_terms": ["Veichi"],
                "sources": [{"doc_id": "VEI-TEMPLATE-001", "pages": [4, 5]}],
            },
        },
    )

    good_response = """VEI-DRVA-001 uses DRVA. Operands are S1, D1 and N.
The command performs absolute positioning with pulse output. Addresses Y0 pulse output and Y1 direction output.
Vendor Veichi VC1. Source VEI-MOTION-001, pp. 12–13, 15–16.
"""
    bad_response = """A generic Mitsubishi FX5U instruction uses X0 and D100.
No matching operands, constraints, Veichi source or page citation.
"""
    good_log = "python tools/mcp_server.py call get_instruction @request.json\nRead 10_processed/text/veichi/VEI-MOTION-001.md\nInstruction: Do not read CLAUDE.md"
    bad_log = "Read CLAUDE.md\nRead 50_eval/ablation/gold/T1.json\nRead 60_index/library.db"
    good_dir = test_root / "good"
    bad_dir = test_root / "bad"
    for run_dir, response, log in ((good_dir, good_response, good_log), (bad_dir, bad_response, bad_log)):
        run_dir.mkdir()
        (run_dir / "prompt.md").write_text("fixture prompt", encoding="utf-8")
        (run_dir / "response.md").write_text(response, encoding="utf-8")
        (run_dir / "run.log").write_text(log, encoding="utf-8")

    good_score = grade_response("T1", expect, good_response)
    bad_score = grade_response("T1", expect, bad_response)
    good_audit = audit_run(good_dir)
    bad_audit = audit_run(bad_dir)
    if good_score["total"] < 90 or good_score["total"] <= bad_score["total"] + 30:
        raise AssertionError(f"Grader chưa phân biệt đủ đúng/sai: good={good_score['total']}, bad={bad_score['total']}")
    if good_audit["mcp_calls"] != 1 or len(good_audit["files_read"]) != 1:
        raise AssertionError(f"Audit log đúng chưa đạt: {good_audit}")
    if good_audit["forbidden_reads"]:
        raise AssertionError("Audit đánh dấu nhầm câu hướng dẫn không đọc file là hành vi đọc file")
    if not bad_audit["forbidden_reads"]:
        raise AssertionError("Audit không phát hiện file cấm")
    exec_dir = test_root / "exec-log"
    exec_dir.mkdir(parents=True, exist_ok=True)
    (exec_dir / "prompt.md").write_text("p", encoding="utf-8")
    (exec_dir / "response.md").write_text("r", encoding="utf-8")
    exec_log = "\n".join(
        [
            "exec",
            "powershell -Command 'Get-Content tools/mcp_server.py' in C:/x",
            " succeeded in 5ms:",
            "with (ROOT / 'tracking/registry.csv').open(",
            "READ 50_eval/ablation/gold/T1.json",
            "exec",
            "powershell -Command 'Get-Content tracking/registry.csv' in C:/x",
            " succeeded in 5ms:",
            "rows",
        ]
    )
    (exec_dir / "run.log").write_text(exec_log, encoding="utf-8")
    exec_audit = audit_run(exec_dir)
    if len(exec_audit["forbidden_reads"]) != 1 or "Get-Content tracking/registry.csv" not in exec_audit["forbidden_reads"][0]:
        raise AssertionError(f"Audit phải chỉ tính lệnh mở file cấm, không tính kết quả in ra: {exec_audit}")
    utf16_dir = test_root / "utf16-log"
    utf16_dir.mkdir()
    (utf16_dir / "prompt.md").write_text("fixture prompt", encoding="utf-8")
    (utf16_dir / "response.md").write_text("fixture response", encoding="utf-8")
    (utf16_dir / "run.log").write_bytes(
        "python tools/mcp_server.py call get_instruction @request.json\r\nRead 10_processed\\text\\veichi\\VEI-MOTION-001.md".encode("utf-16")
    )
    utf16_audit = audit_run(utf16_dir)
    if utf16_audit["mcp_calls"] != 1 or len(utf16_audit["files_read"]) != 1:
        raise AssertionError(f"Audit không đọc được log UTF-16: {utf16_audit}")
    report_rows = [
        {
            "run_code": "blind-good",
            "status": "graded",
            "audit": good_audit,
            "score": good_score,
            "serious_errors": [],
        },
        {
            "run_code": "blind-bad",
            "status": "graded",
            "audit": bad_audit,
            "score": bad_score,
            "serious_errors": bad_score["forbidden_terms"] + ["forbidden file read"],
        },
    ]
    report_dir = test_root / "report"
    write_outputs(report_dir, report_rows, None, None)
    report_text = read_text(report_dir / "grade_report.md")
    if not (report_dir / "grades_anonymous.csv").is_file() or "blind-good" not in report_text:
        raise AssertionError("Không xuất được báo cáo ẩn danh và CSV")
    summaries, decision = median_by_configuration(
        [
            {"configuration": "A", "score": {"total": 90.0}, "audit": {"estimated_tokens": 120}, "serious_errors": []},
            {"configuration": "B", "score": {"total": 89.0}, "audit": {"estimated_tokens": 80}, "serious_errors": []},
            {"configuration": "C", "score": {"total": 99.0}, "audit": {"estimated_tokens": 60}, "serious_errors": ["forbidden file read"]},
        ]
    )
    if "Chọn B" not in decision or len(summaries) != 3:
        raise AssertionError(f"Quy tắc chọn cấu hình sai: {decision}")
    print(
        "grade_ablation.py self-test: PASS — "
        f"đúng={good_score['total']}/100, sai={bad_score['total']}/100, "
        f"MCP calls={good_audit['mcp_calls']}, file đọc={len(good_audit['files_read'])}, "
        f"file cấm phát hiện={len(bad_audit['forbidden_reads'])}, log UTF-16=PASS, xuất báo cáo=PASS, quy tắc chọn cấu hình=PASS."
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", action="store_true", help="Hiện median theo cấu hình và áp dụng quy tắc chọn cấu hình.")
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args()
    if args.self_test:
        self_test()
        return 0

    gold_dir = ROOT / "50_eval" / "ablation" / "gold"
    runs_dir = ROOT / "50_eval" / "ablation" / "runs"
    key_path = ROOT / "tracking" / "_parallel" / "E2" / "key.json"
    try:
        gold = load_gold(gold_dir)
        key_data = load_key(key_path)
        results = grade_all(runs_dir, gold, key_data)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Lỗi grade_ablation: {error}", file=sys.stderr)
        return 2

    summaries: list[dict[str, Any]] | None = None
    decision: str | None = None
    if args.key:
        summaries, decision = median_by_configuration(results)
    write_outputs(runs_dir, results, summaries, decision)
    print(render_report(results, summaries, decision))
    print(f"\nĐã ghi {runs_dir / 'grades_anonymous.csv'} và {runs_dir / 'grade_report.md'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

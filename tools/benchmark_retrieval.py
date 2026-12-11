#!/usr/bin/env python3
"""Benchmark English-only PLC knowledge retrieval through the MCP functions."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import mcp_server  # noqa: E402


DEFAULT_DATASET = ROOT / "50_eval" / "retrieval_en.json"
DEFAULT_OUT = ROOT / "tracking" / "optimization" / "retrieval_baseline.json"


def _matches(item: dict, gold: dict, case_type: str) -> bool:
    if case_type == "address":
        return (
            item.get("map_id") == gold.get("map_id")
            and item.get("region", {}).get("name") == gold.get("region_name")
        )
    if case_type == "manual_page":
        if item.get("doc_id") != gold.get("doc_id"):
            return False
        item_start = item.get("page_start")
        item_end = item.get("page_end")
        gold_start = gold.get("page_start")
        gold_end = gold.get("page_end")
        return all(isinstance(v, int) for v in (item_start, item_end, gold_start, gold_end)) and (
            item_start <= gold_end and gold_start <= item_end
        )
    return all(item.get(key) == value for key, value in gold.items())


def _rank(items: list[dict], gold: list[dict], case_type: str) -> int | None:
    for rank, item in enumerate(items, start=1):
        if any(_matches(item, expected, case_type) for expected in gold):
            return rank
    return None


def _label(item: dict, case_type: str) -> str:
    if "id" in item:
        return str(item["id"])
    if case_type == "address":
        return f"{item.get('map_id')}::{item.get('region', {}).get('name')}"
    if "doc_id" in item:
        return f"{item.get('doc_id')}:{item.get('page_start')}-{item.get('page_end')}"
    return str(item.get("name") or item.get("map_id") or "<unlabelled>")


def _reason(case: dict, rank: int | None, items: list[dict], error: str | None) -> str | None:
    if rank is not None:
        return None if rank == 1 else f"Đúng gold ở hạng {rank}, cần cải thiện thứ tự xếp hạng."
    if error:
        return f"MCP call lỗi: {error}"

    kind = case["type"]
    if kind == "related":
        return "Không tìm thấy target ID trong kết quả cross-reference cho vendor/family đích."
    if kind == "signature":
        return "Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT."
    if kind == "english_alias":
        return "Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5."
    if kind == "family_filter":
        return "Family filter dạng substring không trả đúng bản ghi của family đích."
    if kind == "exact_mnemonic":
        mnemonic = case.get("args", {}).get("mnemonic", "")
        if any(char in mnemonic for char in "<>!=/%↑↓"):
            return "Khớp mnemonic có ký hiệu chưa ổn định sau bước chuẩn hóa ký tự."
        if mnemonic.upper().endswith(("P", "D")):
            return "Cần kiểm tra phân biệt mnemonic cơ sở và biến thể P/D hoặc word/double-word."
        return "Exact mnemonic không trả về ID gold trong giới hạn kết quả."
    if kind == "address":
        return "map_address không nhận dạng được địa chỉ hoặc family đã cho."
    if kind == "error_code":
        return "Không khớp mã lỗi sau khi diễn giải radix, family và block."
    if kind == "template":
        return "Từ khóa tiếng Anh chưa đưa template gold lên top 5."
    if kind == "manual_page":
        return "FTS không trả tài liệu/trang gold dù database đang mở được."
    return "Không tìm thấy gold trong kết quả trả về."


def _metric(rows: list[dict]) -> dict:
    skipped = sum(row["status"] == "skip" for row in rows)
    evaluated = [row for row in rows if row["status"] != "skip"]
    count = len(evaluated)
    hit1 = sum(row.get("rank") == 1 for row in evaluated)
    hit5 = sum(row.get("rank") is not None and row["rank"] <= 5 for row in evaluated)
    reciprocal = sum(1 / row["rank"] for row in evaluated if row.get("rank"))
    return {
        "cases": len(rows),
        "evaluated": count,
        "skipped": skipped,
        "hit_at_1": hit1 / count if count else None,
        "hit_at_5": hit5 / count if count else None,
        "mrr": reciprocal / count if count else None,
    }


def _group_metrics(rows: list[dict], key: str) -> dict:
    groups: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        groups[str(row.get(key) or "unknown")].append(row)
    return {name: _metric(group_rows) for name, group_rows in sorted(groups.items())}


def _run_case(case: dict) -> dict:
    result = {
        "id": case["id"],
        "type": case["type"],
        "group": case.get("group"),
        "vendor": case.get("vendor"),
        "tool": case["tool"],
        "gold": case.get("gold", []),
        "status": "ok",
        "rank": None,
        "top": [],
        "error": None,
        "reason": None,
    }
    if case["type"] == "related" and case["tool"] not in mcp_server.TOOLS:
        result["status"] = "skip"
        result["reason"] = (
            f"SKIP vì MCP chưa đăng ký tool `{case['tool']}`. "
            "Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích."
        )
        return result

    try:
        output = mcp_server.call_tool(case["tool"], case.get("args", {}))
    except Exception as exc:  # keep the rest of the benchmark running
        result["status"] = "error"
        result["error"] = f"{type(exc).__name__}: {exc}"
        result["reason"] = _reason(case, None, [], result["error"])
        return result

    error = output.get("error") if isinstance(output, dict) else None
    if case["type"] == "manual_page" and error:
        lowered = str(error).lower()
        if "unable to open database file" in lowered or "60_index/library.db" in lowered:
            result["status"] = "skip"
            result["error"] = str(error)
            result["reason"] = "SKIP do 60_index/library.db không mở được. Gold doc_id/page lấy từ source của instruction."
            return result

    items = output.get("results", []) if isinstance(output, dict) else []
    if not isinstance(items, list):
        items = []
    result["top"] = [_label(item, case["type"]) for item in items[:5]]
    result["rank"] = _rank(items, case.get("gold", []), case["type"])
    if error and not items:
        result["error"] = str(error)
    result["reason"] = _reason(case, result["rank"], items, result["error"])
    return result


def _compare(current: dict, previous_path: Path) -> dict:
    previous = json.loads(previous_path.read_text(encoding="utf-8"))
    old = previous.get("by_type", {})
    new = current.get("by_type", {})
    comparison = {}
    for kind in sorted(set(old) | set(new)):
        before = old.get(kind, {})
        after = new.get(kind, {})
        deltas = {}
        for metric in ("hit_at_1", "hit_at_5", "mrr"):
            a, b = before.get(metric), after.get(metric)
            deltas[metric] = b - a if isinstance(a, (int, float)) and isinstance(b, (int, float)) else None
        comparison[kind] = {"previous": before, "current": after, "delta": deltas}
    return {"path": str(previous_path), "by_type": comparison}


def _markdown(report: dict) -> str:
    lines = [
        "# English retrieval benchmark baseline",
        "",
        f"- Generated: `{report['generated_at']}`",
        f"- Dataset: `{report['dataset']}` ({report['case_count']} cases)",
        f"- Command: `{' '.join(report['command'])}`",
        f"- Manual FTS: **{report['manual_db_status']}**",
        "",
        "## Overall",
        "",
        "| Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |",
        "|---:|---:|---:|---:|---:|---:|",
        _metric_row(report["overall"]),
        "",
        "## By query type",
        "",
        "| Type | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for kind, metric in report["by_type"].items():
        lines.append(f"| {kind} | {metric['cases']} | {metric['evaluated']} | {metric['skipped']} | {_pct(metric['hit_at_1'])} | {_pct(metric['hit_at_5'])} | {_pct(metric['mrr'])} |")
    lines.extend(["", "## By group", "", "| Group | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |", "|---|---:|---:|---:|---:|---:|---:|"])
    for name, metric in report["by_group"].items():
        lines.append(f"| {name} | {metric['cases']} | {metric['evaluated']} | {metric['skipped']} | {_pct(metric['hit_at_1'])} | {_pct(metric['hit_at_5'])} | {_pct(metric['mrr'])} |")
    lines.extend(["", "## By vendor", "", "| Vendor | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |", "|---|---:|---:|---:|---:|---:|---:|"])
    for name, metric in report["by_vendor"].items():
        lines.append(f"| {name} | {metric['cases']} | {metric['evaluated']} | {metric['skipped']} | {_pct(metric['hit_at_1'])} | {_pct(metric['hit_at_5'])} | {_pct(metric['mrr'])} |")

    skipped = [row for row in report["results"] if row["status"] == "skip"]
    failed = [row for row in report["results"] if row["status"] != "skip" and row.get("rank") is None]
    ranked = [row for row in report["results"] if row["rank"] and row["rank"] > 1]
    lines.extend(["", "## Queries requiring attention", ""])
    if not failed and not ranked:
        lines.append("Không có truy vấn trượt hoặc xếp hạng sau vị trí đầu.")
    else:
        lines.extend(["| Query | Type | Group | Rank | Returned top 5 | Diagnosis |", "|---|---|---|---:|---|---|"])
        for row in failed + ranked:
            top = ", ".join(row.get("top", [])) or "—"
            lines.append(f"| {row['id']} | {row['type']} | {row.get('group') or '—'} | {row.get('rank') or 'MISS'} | {top} | {row.get('reason') or '—'} |")
    lines.extend(["", "## Skipped queries", ""])
    if skipped:
        for row in skipped:
            lines.append(f"- `{row['id']}` — {row['reason']} Gold `{row['gold']}`.")
    else:
        lines.append("Không có truy vấn bị SKIP.")

    lines.extend(["", "## Concrete improvement proposals", ""])
    types = {row["type"] for row in failed + ranked}
    skipped_types = {row["type"] for row in skipped}
    proposals = []
    if "exact_mnemonic" in types:
        proposals.append("Ưu tiên exact-match trên mnemonic gốc trước `_norm`, giữ nguyên toán tử và hậu tố P/D, sau đó mới dùng fallback bỏ dấu/ký hiệu.")
    if "english_alias" in types:
        proposals.append("Bổ sung alias tiếng Anh theo từng instruction ID chỉ khi đối chiếu được manual. Thêm kiểm tra token paraphrase để phát hiện alias trùng hoặc nhiễu OCR.")
    if "family_filter" in types:
        proposals.append("Chuẩn hóa family thành mã định danh/vendor-family riêng và lọc theo equality hoặc alias family đã khai báo, tránh substring match.")
    if "signature" in types:
        proposals.append("Đưa operand name, direction, data_types và constraints vào chỉ mục signature gọn. Chấm điểm kiểu dữ liệu/hướng chân trước phần mô tả tự do.")
    if "related" in types or "related" in skipped_types:
        proposals.append("Công bố MCP tool tra crossref nhận source instruction ID và target vendor/family, trả target ID cùng ghi chú tương đương và nguồn.")
    if "template" in types:
        proposals.append("Xếp hạng template theo cụm từ kỹ thuật, ưu tiên match ID/title/purpose và đưa đúng mẫu chuyên biệt lên trước các mẫu có token chung.")
    if skipped:
        proposals.append("Claude cần kiểm tra quyền truy cập hoặc rebuild `60_index/library.db`, sau đó chạy lại riêng nhóm manual_page. Khi DB chưa dùng được, đối chiếu `10_processed/text/<group>/<doc_id>.md` theo `<!-- page: N -->`.")
    if not proposals:
        proposals.append("Giữ baseline hiện tại và chạy lại cùng dataset sau mỗi thay đổi retrieval để đo delta.")
    lines.extend(f"- {proposal}" for proposal in proposals)

    if report.get("comparison"):
        lines.extend(["", "## Comparison", "", f"Previous report: `{report['comparison']['path']}`", "", "| Type | Δ Hit@1 | Δ Hit@5 | Δ MRR |", "|---|---:|---:|---:|"])
        for kind, entry in report["comparison"]["by_type"].items():
            delta = entry["delta"]
            lines.append(f"| {kind} | {_signed_pct(delta['hit_at_1'])} | {_signed_pct(delta['hit_at_5'])} | {_signed_pct(delta['mrr'])} |")
    lines.append("")
    return "\n".join(lines)


def _pct(value: float | None) -> str:
    return "—" if value is None else f"{value * 100:.1f}%"


def _signed_pct(value: float | None) -> str:
    return "—" if value is None else f"{value * 100:+.1f} pp"


def _metric_row(metric: dict) -> str:
    return f"| {metric['cases']} | {metric['evaluated']} | {metric['skipped']} | {_pct(metric['hit_at_1'])} | {_pct(metric['hit_at_5'])} | {_pct(metric['mrr'])} |"


def _self_test() -> None:
    assert _matches({"id": "x"}, {"id": "x"}, "exact_mnemonic")
    assert not _matches({"id": "x"}, {"id": "y"}, "exact_mnemonic")
    assert _matches({"map_id": "m", "region": {"name": "M0-M9"}}, {"map_id": "m", "region_name": "M0-M9"}, "address")
    assert _matches({"doc_id": "d", "page_start": 4, "page_end": 6}, {"doc_id": "d", "page_start": 5, "page_end": 7}, "manual_page")
    assert _rank([{"id": "wrong"}, {"id": "right"}], [{"id": "right"}], "exact_mnemonic") == 2
    metric = _metric([{"status": "ok", "rank": 1}, {"status": "ok", "rank": 3}, {"status": "skip", "rank": None}])
    assert metric["cases"] == 3 and metric["evaluated"] == 2 and metric["skipped"] == 1
    assert metric["hit_at_1"] == 0.5 and metric["hit_at_5"] == 1.0 and round(metric["mrr"], 6) == round((1 + 1 / 3) / 2, 6)
    related = _run_case({"id": "related_self_test", "type": "related", "group": "g", "vendor": "v", "tool": "__missing_crossref_tool__", "args": {}, "gold": [{"id": "target"}]})
    assert related["status"] == "skip" and "chưa đăng ký tool" in related["reason"]
    print("SELF-TEST PASS")


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="Run local unit checks and exit")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET, help="Benchmark JSON dataset")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output JSON report path")
    parser.add_argument("--compare", type=Path, help="Compare with a previous benchmark JSON report")
    args = parser.parse_args()

    if args.self_test:
        _self_test()
        return 0

    dataset_path = args.dataset if args.dataset.is_absolute() else ROOT / args.dataset
    out_path = args.out if args.out.is_absolute() else ROOT / args.out
    payload = json.loads(dataset_path.read_text(encoding="utf-8"))
    cases = payload.get("cases", [])
    if not cases:
        raise SystemExit(f"Dataset has no cases: {dataset_path}")

    results = [_run_case(case) for case in cases]
    report = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "dataset": str(dataset_path.relative_to(ROOT)) if dataset_path.is_relative_to(ROOT) else str(dataset_path),
        "case_count": len(cases),
        "command": ["python", "tools/benchmark_retrieval.py", "--out", str(out_path)],
        "manual_db_status": "UNAVAILABLE / SKIP" if any(row["status"] == "skip" and row["type"] == "manual_page" for row in results) else "AVAILABLE",
        "overall": _metric(results),
        "by_type": _group_metrics(results, "type"),
        "by_group": _group_metrics(results, "group"),
        "by_vendor": _group_metrics(results, "vendor"),
        "results": results,
    }
    if args.compare:
        compare_path = args.compare if args.compare.is_absolute() else ROOT / args.compare
        report["comparison"] = _compare(report, compare_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    md_path = out_path.with_suffix(".md")
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(_markdown(report), encoding="utf-8")
    print(f"Cases: {report['case_count']}")
    print(f"Evaluated: {report['overall']['evaluated']} | SKIP: {report['overall']['skipped']}")
    print(f"Hit@1: {_pct(report['overall']['hit_at_1'])} | Hit@5: {_pct(report['overall']['hit_at_5'])} | MRR: {_pct(report['overall']['mrr'])}")
    print(f"Manual DB: {report['manual_db_status']}")
    print(f"Wrote: {out_path}")
    print(f"Wrote: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Measure direct MCP tool calls against the repository benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import statistics
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import mcp_server  # noqa: E402

ROOT = mcp_server.ROOT
BENCH_PATH = ROOT / "50_eval" / "mcp_bench.json"
META_KEYS = {
    "doc_id",
    "doc_title",
    "source_title",
    "manual_title",
    "json_path",
    "source_path",
    "doc_path",
    "path",
}


def compact_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def percentile90(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(0.9 * len(ordered)) - 1)]


def summarize(values: list[float]) -> dict:
    if not values:
        return {"median": None, "p90": None, "max": None}
    return {
        "median": round(statistics.median(values), 3),
        "p90": round(percentile90(values), 3),
        "max": round(max(values), 3),
    }


def _predicate(actual: object, name: str, expected: object, path: str) -> tuple[bool, str | None]:
    if name == "$exists":
        matched = (actual is not None) is bool(expected)
    elif name == "$nonempty":
        matched = bool(actual) is bool(expected)
    elif name == "$sha256":
        digest = hashlib.sha256(actual.encode("utf-8")).hexdigest() if isinstance(actual, str) else None
        matched = digest == expected
    else:
        return False, f"{path}: unsupported predicate {name}"
    return matched, None if matched else f"{path}: predicate {name} did not match"


def match_expect(actual: object, expected: object, path: str = "$") -> tuple[bool, list[str]]:
    if isinstance(expected, dict):
        if len(expected) == 1 and next(iter(expected)).startswith("$"):
            name, value = next(iter(expected.items()))
            return _predicate(actual, name, value, path)[0], (
                [] if _predicate(actual, name, value, path)[0] else [_predicate(actual, name, value, path)[1]]
            )

        if not isinstance(actual, dict):
            return False, [f"{path}: expected object"]
        errors = []
        for key, wanted in expected.items():
            if key == "$page_any":
                page_values = {
                    actual.get("page"),
                    actual.get("page_start"),
                    actual.get("page_end"),
                    actual.get("page_number"),
                }
                page_values.discard(None)
                if not page_values.intersection(wanted):
                    errors.append(f"{path}: no page matched {wanted}")
                continue
            if key not in actual:
                errors.append(f"{path}.{key}: missing key")
                continue
            matched, child_errors = match_expect(actual[key], wanted, f"{path}.{key}")
            if not matched:
                errors.extend(child_errors)
        return not errors, errors

    if isinstance(expected, list):
        if not isinstance(actual, list):
            return False, [f"{path}: expected list"]
        remaining = list(actual)
        errors = []
        for index, wanted in enumerate(expected):
            found = None
            for candidate_index, candidate in enumerate(remaining):
                matched, _ = match_expect(candidate, wanted, f"{path}[{index}]")
                if matched:
                    found = candidate_index
                    break
            if found is None:
                errors.append(f"{path}[{index}]: no matching item")
            else:
                remaining.pop(found)
        return not errors, errors

    if actual == expected:
        return True, []
    return False, [f"{path}: expected {expected!r}, got {actual!r}"]


def is_database_error(tool: str, result: object) -> bool:
    if tool != "search_manual" or not isinstance(result, dict):
        return False
    message = str(result.get("error", "")).casefold()
    return bool(message) and any(
        marker in message
        for marker in ("database", "sqlite", "unable to open", "60_index/library.db")
    )


def is_database_exception(tool: str, error: object) -> bool:
    if tool != "search_manual":
        return False
    message = str(error).casefold()
    return any(
        marker in message
        for marker in ("database", "sqlite", "unable to open", "60_index/library.db")
    )


def output_metrics(result: object, tokenizer=None) -> dict:
    payload = compact_json(result)
    encoded = payload.encode("utf-8")
    metrics = {
        "output_bytes": len(encoded),
        "output_chars": len(payload),
        "tokens_chars_div_4_estimate": round(len(payload) / 4, 2),
        "output_sha256": hashlib.sha256(encoded).hexdigest(),
    }
    if tokenizer is not None:
        metrics["tokens_cl100k_estimate"] = len(tokenizer.encode(payload))
    return metrics


def largest_fields(result: object, limit: int = 5) -> list[dict]:
    totals = defaultdict(int)

    def visit(value: object, path: str) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                child_path = f"{path}.{key}"
                totals[child_path] += len(compact_json(child).encode("utf-8"))
                visit(child, child_path)
        elif isinstance(value, list):
            for child in value:
                visit(child, f"{path}[]")

    visit(result, "$")
    return [
        {"path": path, "bytes": size}
        for path, size in sorted(totals.items(), key=lambda item: (-item[1], item[0]))[:limit]
    ]


def repeated_metadata(result: object) -> dict:
    values = defaultdict(Counter)

    def visit(value: object) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                if key in META_KEYS and isinstance(child, str) and child:
                    values[key][child] += 1
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(result)
    duplicates = []
    repeat_count = 0
    for key, counter in values.items():
        for value, count in counter.items():
            if count > 1:
                repeat_count += count - 1
                duplicates.append({"key": key, "value": value, "count": count})
    duplicates.sort(key=lambda row: (-row["count"], row["key"], row["value"]))
    return {"repeat_count": repeat_count, "duplicates": duplicates[:20]}


def measure_case(case: dict, tokenizer=None) -> dict:
    tool = case["tool"]
    function = getattr(mcp_server, tool, None)
    if function is None:
        return {
            "id": case["id"],
            "tool": tool,
            "status": "ERROR",
            "expect_match": False,
            "error": f"No direct function named {tool}",
        }

    timings = []
    results = []
    errors = []
    for _ in range(3):
        started = time.perf_counter()
        try:
            results.append(function(**case.get("args", {})))
        except Exception as exc:  # Record a tool exception as a failed benchmark call.
            errors.append(f"{type(exc).__name__}: {exc}")
        finally:
            timings.append((time.perf_counter() - started) * 1000)

    row = {
        "id": case["id"],
        "tool": tool,
        "status": "ERROR" if errors else "FAIL",
        "latency_ms_median": round(statistics.median(timings), 3),
        "latency_ms_samples": [round(value, 3) for value in timings],
        "repetitions": 3,
    }

    if errors:
        if tool == "search_manual" and len(errors) == 3 and all(
            is_database_exception(tool, error) for error in errors
        ):
            row["status"] = "SKIP_DB"
            row["expect_match"] = None
            row["skip_reason"] = errors[-1]
            return row
        row["expect_match"] = False
        row["error"] = errors
        if results:
            row.update(output_metrics(results[-1], tokenizer))
            row["top_fields"] = largest_fields(results[-1])
            row["metadata"] = repeated_metadata(results[-1])
        return row

    db_flags = [is_database_error(tool, result) for result in results]
    if all(db_flags):
        row["status"] = "SKIP_DB"
        row["expect_match"] = None
        row["skip_reason"] = str(results[-1].get("error", "Database unavailable"))
    elif any(db_flags):
        row["status"] = "ERROR"
        row["expect_match"] = False
        row["error"] = "Database result was intermittent across repetitions"
    else:
        result = results[-1]
        matched, mismatches = match_expect(result, case["expect"])
        row["status"] = "PASS" if matched else "FAIL"
        row["expect_match"] = matched
        if mismatches:
            row["mismatches"] = mismatches[:20]

    final_result = results[-1]
    row.update(output_metrics(final_result, tokenizer))
    row["stable_output"] = len({compact_json(result) for result in results}) == 1
    row["top_fields"] = largest_fields(final_result)
    row["metadata"] = repeated_metadata(final_result)
    return row


def aggregate(calls: list[dict]) -> dict:
    grouped = defaultdict(list)
    for call in calls:
        grouped[call["tool"]].append(call)

    by_tool = {}
    for tool, rows in sorted(grouped.items()):
        measured = [row for row in rows if row["status"] in ("PASS", "FAIL")]
        output_rows = [row for row in rows if "output_bytes" in row]
        latency_rows = [row for row in rows if "latency_ms_median" in row]
        passed = sum(row["status"] == "PASS" for row in measured)
        failed = sum(row["status"] == "FAIL" for row in measured)
        by_tool[tool] = {
            "calls": len(rows),
            "measured": len(measured),
            "passed": passed,
            "failed": failed,
            "skipped_db": sum(row["status"] == "SKIP_DB" for row in rows),
            "errors": sum(row["status"] == "ERROR" for row in rows),
            "accuracy_pct": round(100 * passed / len(measured), 2) if measured else None,
            "bytes": summarize([row["output_bytes"] for row in output_rows]),
            "chars": summarize([row["output_chars"] for row in output_rows]),
            "tokens_chars_div_4_estimate": summarize(
                [row["tokens_chars_div_4_estimate"] for row in output_rows if "tokens_chars_div_4_estimate" in row]
            ),
            "tokens_cl100k_estimate": summarize(
                [row["tokens_cl100k_estimate"] for row in output_rows if "tokens_cl100k_estimate" in row]
            ),
            "latency_ms": summarize([row["latency_ms_median"] for row in latency_rows]),
        }

    measured_all = [row for row in calls if row["status"] in ("PASS", "FAIL")]
    passed_all = sum(row["status"] == "PASS" for row in measured_all)
    return {
        "calls": len(calls),
        "measured": len(measured_all),
        "passed": passed_all,
        "failed": sum(row["status"] == "FAIL" for row in measured_all),
        "skipped_db": sum(row["status"] == "SKIP_DB" for row in calls),
        "errors": sum(row["status"] == "ERROR" for row in calls),
        "accuracy_pct": round(100 * passed_all / len(measured_all), 2) if measured_all else None,
        "by_tool": by_tool,
    }


def compare_runs(current: dict, previous: dict) -> dict:
    old_tools = previous.get("summary", {}).get("by_tool", {})
    new_tools = current.get("summary", {}).get("by_tool", {})
    comparison = {}
    metric_paths = {
        "median_bytes": ("bytes", "median"),
        "median_tokens_chars_div_4": ("tokens_chars_div_4_estimate", "median"),
        "median_latency_ms": ("latency_ms", "median"),
    }
    for tool in sorted(set(old_tools) & set(new_tools)):
        row = {}
        for label, (group, metric) in metric_paths.items():
            old = old_tools[tool].get(group, {}).get(metric)
            new = new_tools[tool].get(group, {}).get(metric)
            row[label] = {
                "old": old,
                "new": new,
                "change_pct": round((new - old) * 100 / old, 2) if old not in (None, 0) and new is not None else None,
            }
        old_accuracy = old_tools[tool].get("accuracy_pct")
        new_accuracy = new_tools[tool].get("accuracy_pct")
        row["accuracy_change_percentage_points"] = (
            round(new_accuracy - old_accuracy, 2)
            if old_accuracy is not None and new_accuracy is not None
            else None
        )
        comparison[tool] = row
    return comparison


PROGRESSIVE_DISCLOSURE = {
    "get_instruction": "Default to `full=false`. Add `fields` to select `semantics`, `operands`, `examples`, `constraints`, `sources`; use `section` or `detail_id` for detailed mnemonic information. Always retain `id`, `doc_id`, `page_start`, `page_end`.",
    "map_address": "Return `address`, `map_id`, `region.prefix`, `value`, `doc_id` and pages by default. Add `include_region_detail=false` and `fields` to retrieve only the start/end range, radix or notes as needed.",
    "get_error_code": "Return the code, family/block, short description and source first. Add `fields` or `include_bit_components` to expand ErrorBits explanations; retain doc_id and pages at every level.",
    "list_sources": "Return only data groups, record counts, memory maps and index status by default. Move the lengthy `not_covered_yet` section behind `include_gaps=true`, with optional filtering by `section` or `family`.",
    "search_manual": "Once the database is accessible, keep the default `limit` small and add `snippet_chars`, `fields`, `offset` or `cursor`. Return doc_id/pages first and allow a follow-up call for a longer snippet from one result.",
    "get_template": "Return summaries only for searches. For details, request one format via `formats` at a time or add `fields` for metadata. Avoid returning multiple code artifacts by default; support `section` for variables, assumptions, sources and tests.",
    "validate_code": "Return summary fields `valid`, `ok` and error/lint/test counts first. Add `include` with `errors`, `lint`, `tests`, `diagnostics` and `max_findings`; retrieve details only on errors or request.",
    "convert_ladder": "Require explicit `targets` and return only selected formats. Add `include_bindings` and `include_warnings`; provide metadata/filenames first and code in a separate call when needed.",
}


def render_markdown(data: dict) -> str:
    summary = data["summary"]
    lines = [
        "# MCP baseline",
        "",
        f"- Tag: `{data['tag']}`",
        f"- Generated: `{data['generated_at']}`",
        f"- Python: `{data['python_version']}`",
        f"- Benchmark cases: {summary['calls']}",
        f"- Passed: {summary['passed']}  | Failed: {summary['failed']}  | DB skipped: {summary['skipped_db']}  | Errors: {summary['errors']}",
        f"- Accuracy: {summary['accuracy_pct']}% (SKIP_DB excluded)",
        f"- Tokenizer: {data['tokenizer']['method']}",
        "- Latency is direct imported-function execution. It excludes JSON-RPC stdio and client transport overhead.",
        "",
        "## Results by tool",
        "",
        "| Tool | Calls | Pass | Fail | DB skip | Accuracy | Bytes median / p90 / max | Tokens median / p90 / max | Latency ms median / p90 / max |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for tool, row in summary["by_tool"].items():
        bytes_stats = row["bytes"]
        token_stats = row["tokens_chars_div_4_estimate"]
        latency_stats = row["latency_ms"]

        def triple(stats: dict) -> str:
            if stats["median"] is None:
                return "—"
            return f"{stats['median']} / {stats['p90']} / {stats['max']}"

        accuracy = "—" if row["accuracy_pct"] is None else f"{row['accuracy_pct']}%"
        lines.append(
            f"| `{tool}` | {row['calls']} | {row['passed']} | {row['failed']} | {row['skipped_db']} | {accuracy} | "
            f"{triple(bytes_stats)} | {triple(token_stats)} | {triple(latency_stats)} |"
        )

    database_row = summary["by_tool"].get("search_manual", {})
    database_bytes = database_row.get("bytes", {}).get("median")
    database_latency = database_row.get("latency_ms", {}).get("median")
    database_bytes_text = "—" if database_bytes is None else str(database_bytes)
    database_latency_text = "—" if database_latency is None else str(database_latency)
    lines.extend([
        "",
        "## Database-dependent coverage",
        "",
        f"- `search_manual`: {database_row.get('skipped_db', 0)} SKIP_DB calls.",
        f"- Median JSON response size: {database_bytes_text} bytes. Median latency: {database_latency_text} ms.",
        "- FTS result correctness remains unmeasured until Claude can run the calls with `60_index/library.db` accessible.",
        "- JSON database-error responses contribute bytes, characters, token estimates and latency. Raised database exceptions contribute latency only.",
    ])

    output_rows = [row for row in data["calls"] if "output_bytes" in row]
    top_calls = sorted(output_rows, key=lambda row: row["output_bytes"], reverse=True)[:10]
    lines.extend(["", "## Top 10 calls by JSON size", "", "| Case | Tool | Status | Bytes | Chars | chars/4 estimate | Median ms |", "|---|---|---|---:|---:|---:|---:|"])
    for row in top_calls:
        lines.append(
            f"| `{row['id']}` | `{row['tool']}` | {row['status']} | {row.get('output_bytes', 0)} | "
            f"{row.get('output_chars', 0)} | {row.get('tokens_chars_div_4_estimate', 0)} | {row.get('latency_ms_median', 0)} |"
        )

    field_totals = defaultdict(int)
    for row in output_rows:
        for field in row.get("top_fields", []):
            field_totals[field["path"]] += field["bytes"]
    lines.extend(["", "## Largest repeated JSON fields", "", "| Field path | Cumulative bytes in measured calls |", "|---|---:|"])
    for path, size in sorted(field_totals.items(), key=lambda item: (-item[1], item[0]))[:10]:
        lines.append(f"| `{path}` | {size} |")

    repeat_total = sum(row.get("metadata", {}).get("repeat_count", 0) for row in output_rows)
    duplicate_rows = []
    for row in output_rows:
        for duplicate in row.get("metadata", {}).get("duplicates", []):
            duplicate_rows.append((row["id"], duplicate))
    lines.extend(["", "## Repeated metadata", "", f"- Repeated metadata occurrences across measured calls: {repeat_total}."])
    if duplicate_rows:
        lines.extend(["", "| Case | Key | Repeated value | Count |", "|---|---|---|---:|"])
        for case_id, duplicate in duplicate_rows[:20]:
            value = duplicate["value"].replace("|", "\\|")
            lines.append(f"| `{case_id}` | `{duplicate['key']}` | `{value}` | {duplicate['count']} |")
    else:
        lines.append("- No duplicate metadata values were found in measured outputs.")

    lines.extend(["", "## Baseline analysis", ""])
    if top_calls:
        heaviest = top_calls[0]
        lines.append(
            f"- Largest measured response: `{heaviest['id']}` from `{heaviest['tool']}` at "
            f"{heaviest['output_bytes']} bytes. Inspect its top fields above to identify the dominant payload."
        )
    lines.extend([
        "- Full instruction records can repeat source metadata, JSON paths, aliases and the global note across results. Compact instruction mode should be the first retrieval step.",
        "- `get_template` and `convert_ladder` can return several large code representations in one response. Requesting one format or target at a time limits payload growth.",
        "- `list_sources` includes a long coverage-gap narrative. Split coverage counts from detailed gap descriptions.",
        "- `search_manual` database failures are marked SKIP_DB and excluded from accuracy. JSON error responses contribute size and latency, while raised exceptions contribute latency only. Run FTS after the database is accessible.",
        "",
        "## Progressive disclosure proposals",
        "",
    ])
    for tool, recommendation in PROGRESSIVE_DISCLOSURE.items():
        lines.append(f"- `{tool}` — {recommendation}")

    lines.extend([
        "",
        "## Measurement notes",
        "",
        "- JSON size is measured from compact UTF-8 JSON serialization of the direct tool result.",
        "- `chars/4` is a rough token estimate, not a tokenizer count. `tiktoken` is used for cl100k only when installed.",
        "- Each tool call is executed three times. Latency is the median of those three direct function calls.",
        "- Accuracy is the percentage of PASS among PASS and FAIL cases. SKIP_DB and ERROR are reported separately.",
        "- The FX5 address-map case intentionally expects the repository's current unsupported-family response.",
        "",
    ])
    if data.get("comparison"):
        lines.extend(["## Comparison with previous run", "", "| Tool | Median bytes change | Median tokens change | Median latency change | Accuracy change |", "|---|---:|---:|---:|---:|"])
        for tool, row in data["comparison"].items():
            def change(label: str) -> str:
                value = row[label]["change_pct"]
                return "—" if value is None else f"{value:+.2f}%"

            accuracy_change = row["accuracy_change_percentage_points"]
            accuracy_text = "—" if accuracy_change is None else f"{accuracy_change:+.2f} pp"
            lines.append(f"| `{tool}` | {change('median_bytes')} | {change('median_tokens_chars_div_4')} | {change('median_latency_ms')} | {accuracy_text} |")
        lines.append("")
    return "\n".join(lines)


def run_self_test() -> int:
    sample = {
        "results": [{"doc_id": "abc123", "page_start": 12, "snippet": "TON timer"}],
        "body": "PROGRAM Main\nEND_PROGRAM",
        "present": {"value": 1},
    }
    expected = {
        "results": [{"doc_id": "abc123", "$page_any": [11, 12], "snippet": {"$nonempty": True}}],
        "body": {"$sha256": hashlib.sha256(sample["body"].encode("utf-8")).hexdigest()},
        "present": {"$exists": True},
    }
    passed, errors = match_expect(sample, expected)
    failed, _ = match_expect(sample, {"results": [{"doc_id": "missing"}]})
    sample_calls = [
        {"tool": "sample", "status": "PASS", "output_bytes": 100, "output_chars": 80,
         "tokens_chars_div_4_estimate": 20, "latency_ms_median": 1.0},
        {"tool": "sample", "status": "FAIL", "output_bytes": 200, "output_chars": 160,
         "tokens_chars_div_4_estimate": 40, "latency_ms_median": 2.0},
        {"tool": "sample", "status": "SKIP_DB", "output_bytes": 300, "output_chars": 240,
         "tokens_chars_div_4_estimate": 60, "latency_ms_median": 3.0},
        {"tool": "sample", "status": "ERROR", "latency_ms_median": 4.0},
    ]
    stats = aggregate(sample_calls)["by_tool"]["sample"]
    aggregation_ok = (
        stats["accuracy_pct"] == 50.0
        and stats["bytes"]["median"] == 200
        and stats["latency_ms"]["median"] == 2.5
        and stats["skipped_db"] == 1
        and stats["errors"] == 1
    )
    database_exception_ok = is_database_exception("search_manual", "OperationalError: unable to open database file")
    comparison = compare_runs(
        {
            "summary": {
                "by_tool": {
                    "sample": {
                        "bytes": {"median": 80},
                        "tokens_chars_div_4_estimate": {"median": 20},
                        "latency_ms": {"median": 4},
                        "accuracy_pct": 90,
                    }
                }
            }
        },
        {
            "summary": {
                "by_tool": {
                    "sample": {
                        "bytes": {"median": 100},
                        "tokens_chars_div_4_estimate": {"median": 25},
                        "latency_ms": {"median": 5},
                        "accuracy_pct": 80,
                    }
                }
            }
        },
    )
    comparison_row = comparison["sample"]
    comparison_ok = (
        comparison_row["median_bytes"]["change_pct"] == -20.0
        and comparison_row["median_tokens_chars_div_4"]["change_pct"] == -20.0
        and comparison_row["median_latency_ms"]["change_pct"] == -20.0
        and comparison_row["accuracy_change_percentage_points"] == 10
    )
    check = (
        passed and not errors and not failed and percentile90([1, 2, 3, 4, 5]) == 5
        and aggregation_ok and database_exception_ok and comparison_ok
    )
    print("PASS: measure_mcp self-test" if check else f"FAIL: measure_mcp self-test {errors}")
    return 0 if check else 1


def resolve_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure direct MCP tool calls against mcp_bench.json")
    parser.add_argument("--out", default="tracking/optimization/mcp_baseline.json", help="Output JSON path")
    parser.add_argument("--tag", default="baseline", help="Run label")
    parser.add_argument("--compare", help="Previous measurement JSON for percentage comparison")
    parser.add_argument("--self-test", action="store_true", help="Run local matcher/statistics self-tests")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if not BENCH_PATH.is_file():
        parser.error(f"Benchmark file not found: {BENCH_PATH}")
    benchmark = json.loads(BENCH_PATH.read_text(encoding="utf-8"))
    cases = benchmark.get("cases", [])
    if not cases:
        parser.error("Benchmark contains no cases")

    tokenizer = None
    tokenizer_info = {"method": "chars/4 estimate", "cl100k_available": False}
    try:
        import tiktoken

        tokenizer = tiktoken.get_encoding("cl100k_base")
        tokenizer_info = {"method": "chars/4 estimate plus tiktoken cl100k estimate", "cl100k_available": True}
    except ImportError:
        pass

    calls = [measure_case(case, tokenizer) for case in cases]
    data = {
        "schema_version": "1.0",
        "tag": args.tag,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "python_version": sys.version.split()[0],
        "benchmark": str(BENCH_PATH.relative_to(ROOT)).replace("\\", "/"),
        "benchmark_case_count": len(cases),
        "tokenizer": tokenizer_info,
        "measurement": {
            "repetitions_per_call": 3,
            "latency_scope": "direct imported Python function; excludes MCP JSON-RPC stdio and client transport",
            "json_serialization": "compact UTF-8 JSON, ensure_ascii=False",
            "token_estimate": "serialized JSON character count divided by four",
        },
        "calls": calls,
        "summary": aggregate(calls),
    }

    if args.compare:
        previous_path = resolve_path(args.compare)
        previous = json.loads(previous_path.read_text(encoding="utf-8"))
        data["comparison_source"] = str(previous_path)
        data["comparison"] = compare_runs(data, previous)

    output_path = resolve_path(args.out)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    markdown_path = output_path.with_suffix(".md")
    markdown_path.write_text(render_markdown(data), encoding="utf-8")

    summary = data["summary"]
    print(f"Tag: {data['tag']}")
    print(f"Cases: {summary['calls']} | PASS: {summary['passed']} | FAIL: {summary['failed']} | SKIP_DB: {summary['skipped_db']} | ERROR: {summary['errors']}")
    print(f"Accuracy: {summary['accuracy_pct']}% (SKIP_DB excluded)")
    print(f"JSON: {output_path}")
    print(f"Markdown: {markdown_path}")
    if data.get("comparison"):
        print("Comparison (% change; negative is smaller/faster):")
        for tool, row in data["comparison"].items():
            byte_change = row["median_bytes"]["change_pct"]
            token_change = row["median_tokens_chars_div_4"]["change_pct"]
            latency_change = row["median_latency_ms"]["change_pct"]
            accuracy_change = row["accuracy_change_percentage_points"]

            def format_change(value: float | None, suffix: str = "%") -> str:
                return "n/a" if value is None else f"{value:+.2f}{suffix}"

            print(
                f"  {tool}: bytes={format_change(byte_change)} "
                f"tokens={format_change(token_change)} "
                f"latency={format_change(latency_change)} "
                f"accuracy={format_change(accuracy_change, ' pp')}"
            )
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

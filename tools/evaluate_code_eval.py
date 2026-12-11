"""Grade PLC programming tasks for phase 7.2 using a software model.

Each criterion is worth up to 25 points: schema/semantics, interface, test pass rate, lint.
ST is reported separately: parser/semantics, interface, simulation cases if an interpreter is available;
Ladder-IR lint points are not assigned to ST. Level: software_checked.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True

from ladder_ir import ROOT, validate
from plc_validate import validate_code
from evaluate_templates import run_case
from mutate_templates import contact_paths

TASK_ROOT = ROOT / "50_eval/code"
REPORT_ROOT = ROOT / "tracking/code_eval_reports"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tasks():
    for path in sorted(TASK_ROOT.glob("*/task.json")):
        task = read_json(path)
        if task["id"] != path.parent.name:
            raise ValueError(f"ID does not match directory: {path}")
        yield task, read_json(path.with_name("testcases.json")), path.parent


def interface_errors(task, variables):
    """Name, type, and role must match. Additional internal variables are allowed."""
    actual = {v["name"]: (v["type"], v["role"]) for v in variables}
    errors = []
    for v in task["interface"]:
        name = v["name"]
        expected = (v["type"], v["role"])
        got = actual.get(name)
        # role None = ST declared in a plain VAR block (exporter convention): check only name and type
        if got is None or got[0] != expected[0] or (got[1] is not None and got[1] != expected[1]):
            errors.append(f"{name}: expected {expected}, got {got}")
    return errors


def points(schema, interface, passed, total, lint_ok):
    return round(25 * (int(schema) + int(interface) + (passed / total if total else 0) + int(lint_ok)), 2)


def grade_ladder(task, tests, path):
    total = len(tests["cases"])
    result = {"path": str(path), "status": "missing", "schema_ok": False,
              "interface_ok": False, "lint_ok": False, "passed": 0, "total": total,
              "score": 0, "ok": False, "errors": []}
    if not path.is_file():
        result["errors"] = ["Missing solution file."]
        return result
    try:
        data = read_json(path)
        if not isinstance(data, dict):
            raise ValueError("Ladder-IR requires a JSON object.")
        checked = validate_code(data, testcases=tests)
        result["schema_ok"] = checked["valid"]
        result["lint_ok"] = checked["valid"] and checked["lint_summary"]["error"] == 0
        result["errors"] = checked["errors"]
        result["lint_summary"] = checked["lint_summary"]
        result["lint"] = checked["lint"]
        result["cases"] = checked["tests"]["cases"]
        result["passed"] = checked["tests"]["passed"]
        if checked["valid"]:
            result["interface_errors"] = interface_errors(task, data["variables"])
            if data["profile"] != task["profile"]:
                result["interface_errors"].append(f"Required profile: {task['profile']}.")
            result["interface_ok"] = not result["interface_errors"]
    except (OSError, ValueError, TypeError, KeyError) as exc:
        result["errors"] = [f"{type(exc).__name__}: {exc}"]
    result["score"] = points(result["schema_ok"], result["interface_ok"], result["passed"], total, result["lint_ok"])
    result["ok"] = result["score"] == 100 and result["passed"] == total
    result["status"] = "pass" if result["ok"] else "fail"
    return result


def grade_st(task, tests, path):
    """Independent ST checks: parsing, type/role, simulation cases. No IR lint."""
    if not path.is_file():
        return {"status": "missing"}
    try:
        import st_parser
    except ImportError:
        return {"status": "unsupported", "message": "ST not graded: parser unavailable."}
    result = {"status": "fail", "parser_ok": False, "interface_ok": False,
              "passed": 0, "total": len(tests["cases"]), "cases": [],
              "lint_ok": None, "score": None}
    try:
        parsed = st_parser.parse(path.read_text(encoding="utf-8"))
        result["parser_ok"] = True
        result["warnings"] = parsed.warnings
        variables = []
        for symbol in parsed.symbols.values():
            address = symbol.address or ""
            role = ("input" if symbol.block == "VAR_INPUT" or address.startswith("%I")
                    else "output" if symbol.block == "VAR_OUTPUT" or address.startswith("%Q")
                    else "internal")
            if symbol.block == "VAR" and not address:
                role = None
            if symbol.constant:
                role = "internal"
            variables.append({"name": symbol.token.text, "type": symbol.typ, "role": role})
        result["interface_errors"] = interface_errors(task, variables)
        result["interface_ok"] = not result["interface_errors"]
    except (OSError, ValueError, TypeError, KeyError) as exc:
        result["errors"] = [str(exc)]
        return result
    try:
        from st_interp import run_case as run_st_case
    except ImportError:
        result["status"] = "partial"
        result["message"] = "ST parsed; tests not graded because the interpreter is unavailable."
        return result
    inputs = [v["name"] for v in task["interface"] if v["role"] == "input"]
    if result["interface_ok"]:
        for case in tests["cases"]:
            entry = {"name": case["name"], "status": "pass"}
            try:
                entry["scans"] = run_st_case(parsed, tests, case, input_names=inputs)
                result["passed"] += 1
            except (AssertionError, ValueError, KeyError, TypeError, ArithmeticError) as exc:
                entry.update(status="fail", message=str(exc))
            result["cases"].append(entry)
    # ST has three available criteria. Keep its score separate from the IR score.
    result["score"] = round(100 * (int(result["parser_ok"]) + int(result["interface_ok"]) +
                                    result["passed"] / result["total"]) / 3, 2)
    result["status"] = "pass" if result["score"] == 100 else "fail"
    return result


def aggregate(rows):
    buckets = defaultdict(list)
    for row in rows:
        for key in ("family", "profile", "lang", "style", "difficulty"):
            buckets[f"{key}:{row[key]}"].append(row)
    buckets["all"] = rows
    return {key: {"tasks": len(items),
                  "passed": sum(r["ladder"]["ok"] for r in items),
                  "cases_passed": sum(r["ladder"]["passed"] for r in items),
                  "cases_total": sum(r["ladder"]["total"] for r in items),
                  "mean_score": round(sum(r["ladder"]["score"] for r in items) / len(items), 2),
                  "st_graded": sum(r.get("st", {}).get("score") is not None for r in items),
                  "st_passed": sum(r.get("st", {}).get("status") == "pass" for r in items)}
            for key, items in sorted(buckets.items()) if items}


def evaluate(answers=None):
    rows = []
    for task, tests, folder in tasks():
        id = task["id"]
        row = {k: task[k] for k in ("id", "family", "profile", "lang", "style", "difficulty")}
        path = folder / "reference.ladder.json" if answers is None else answers / f"{id}.ladder.json"
        row["ladder"] = grade_ladder(task, tests, path)
        if answers is not None:
            row["st"] = grade_st(task, tests, answers / f"{id}.st")
        rows.append(row)
        result = row["ladder"]
        st = row.get("st", {})
        print(f"{id:36s} {result['passed']:3d}/{result['total']:<3d} "
              f"{result['score']:6.2f} {result['status']:7s}"
              + (f" ST={st.get('status')} {st.get('score', '')}" if answers else ""))
    summary = aggregate(rows)
    print("Total:", json.dumps(summary.get("all", {}), ensure_ascii=False))
    return {"verification": "software_checked", "mode": "reference" if answers is None else "answers",
            "score_formula": "25 schema + 25 interface + 25 test fraction + 25 lint",
            "st_score_formula": "Three separate criteria: parser, interface, tests; no IR lint.",
            "tasks": rows, "groups": summary}


def remove_contact(condition, path):
    """Remove a contact branch; collapse single-child series/parallel groups.
    A coil with a single contact becomes a rung that is always TRUE.
    """
    if not path:
        positive = dict(condition, negated=False)
        negative = dict(condition, negated=True)
        return {"op": "parallel", "children": [positive, negative]}
    result = copy.deepcopy(condition)
    index = path[0]
    if len(path) == 1:
        del result["children"][index]
    else:
        result["children"][index] = remove_contact(result["children"][index], path[1:])
    return result["children"][0] if len(result["children"]) == 1 else result


def mutation_check():
    rows = {}
    for task, tests, folder in tasks():
        data = read_json(folder / "reference.ladder.json")
        outputs = {v["name"] for v in data["variables"] if v["role"] == "output" and v["type"] == "BOOL"}
        row = {"caught": 0, "total": 0, "survived": [], "invalid": []}
        for index, rung in enumerate(data["rungs"]):
            action = rung["action"]
            if action["kind"] != "coil" or action["target"] not in outputs:
                continue
            for path in contact_paths(action["condition"]):
                leaf = action["condition"]
                for i in path:
                    leaf = leaf["children"][i]
                mutant = copy.deepcopy(data)
                mutant["rungs"][index]["action"]["condition"] = remove_contact(action["condition"], path)
                label = f"{rung['id']}:{action['target']} remove {'NOT ' if leaf['negated'] else ''}{leaf['ref']} path={list(path)}"
                try:
                    validate(mutant)
                except ValueError as exc:
                    row["invalid"].append({"mutation": label, "error": str(exc)})
                    continue
                row["total"] += 1
                try:
                    for case in tests["cases"]:
                        run_case(mutant, tests, case, lambda *_: None, case["name"])
                except (AssertionError, ValueError, KeyError, ArithmeticError):
                    row["caught"] += 1
                else:
                    row["survived"].append(label)
        rows[task["id"]] = row
        print(f"{task['id']:36s} {row['caught']}/{row['total']} caught; {len(row['invalid'])} invalid")
        for label in row["survived"]:
            print("  SURVIVED", label)
    total = sum(r["total"] for r in rows.values())
    caught = sum(r["caught"] for r in rows.values())
    invalid = sum(len(r["invalid"]) for r in rows.values())
    rate = caught / total if total else 0
    print(f"Mutation: {caught}/{total} = {rate:.2%}; survived={total-caught}; invalid={invalid}")
    return {"verification": "software_checked", "caught": caught, "total": total,
            "survived": total-caught, "invalid": invalid, "rate": rate, "tasks": rows}


def self_test():
    import tempfile
    task, tests, folder = next(tasks())
    original = read_json(folder / "reference.ladder.json")
    # Temporary fixtures are created only within C's write scope.
    REPORT_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=REPORT_ROOT) as tmp:
        path = Path(tmp) / "answer.ladder.json"
        checks = []
        checks.append(("reference", grade_ladder(task, tests, folder / "reference.ladder.json")["score"] == 100))
        checks.append(("missing", grade_ladder(task, tests, path)["score"] == 0))
        path.write_text("{", encoding="utf-8")
        checks.append(("malformed", grade_ladder(task, tests, path)["score"] == 0))
        changed = copy.deepcopy(original)
        changed["rungs"][0]["action"]["condition"] = remove_contact(changed["rungs"][0]["action"]["condition"], (0,))
        write_json(path, changed)
        grade = grade_ladder(task, tests, path)
        checks.append(("mutant", grade["schema_ok"] and grade["interface_ok"] and 0 < grade["passed"] < grade["total"] and grade["score"] < 100))
        bad = copy.deepcopy(task)
        bad["interface"][0]["type"] = "INT"
        write_json(path, original)
        checks.append(("interface mismatch", not grade_ladder(bad, tests, path)["interface_ok"]))
        checks.append(("partial points", points(True, True, 3, 4, True) == 93.75))
        st = Path(tmp) / "answer.st"
        st.write_text("VAR_INPUT DoorClosed, Enable: BOOL; END_VAR VAR_OUTPUT Lamp: BOOL; END_VAR Lamp := DoorClosed AND Enable;", encoding="utf-8")
        st_result = grade_st(task, tests, st)
        checks.append(("ST valid or explicit unsupported", st_result["status"] in {"pass", "unsupported", "partial"}))
        if st_result["status"] == "pass":
            st.write_text("VAR_INPUT DoorClosed, Enable: BOOL; END_VAR VAR_OUTPUT Lamp: BOOL; END_VAR Lamp := DoorClosed;", encoding="utf-8")
            checks.append(("ST behavioral mutation", grade_st(task, tests, st)["status"] == "fail"))
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    print(f"Self-test: {sum(ok for _, ok in checks)}/{len(checks)}")
    return all(ok for _, ok in checks)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--answers", type=Path)
    mode.add_argument("--mutate-check", action="store_true")
    mode.add_argument("--self-test", action="store_true")
    parser.add_argument("--json", type=Path, help="Report JSON path")
    args = parser.parse_args()
    if args.self_test:
        return 0 if self_test() else 1
    if args.mutate_check:
        report = mutation_check()
        write_json(args.json or REPORT_ROOT / "mutation_results.json", report)
        return 0 if report["rate"] >= .85 else 1
    if args.answers is not None and not args.answers.is_dir():
        parser.error("--answers requires an existing directory")
    report = evaluate(args.answers)
    write_json(args.json or (ROOT / "tracking/code_eval_reference.json" if args.answers is None
                            else REPORT_ROOT / "answer_results.json"), report)
    overall = report["groups"].get("all", {})
    return 0 if overall and overall["passed"] == overall["tasks"] else 1


if __name__ == "__main__":
    raise SystemExit(main())


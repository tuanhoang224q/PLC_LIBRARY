"""Validate GĐ 7.1 rules metadata without importing PLC tooling or the index."""
from __future__ import annotations

import argparse
import ast
import copy
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RULE_FILES = {
    "SAFETY.md": "S", "NAMING.md": "N", "PROGRAM_STRUCTURE.md": "P",
    "CODE_OUTPUT_CHECKLIST.md": "C",
}
LEVELS = {"MUST", "SHOULD", "MAY"}
CHECK_TYPES = {"lint", "testcase", "manual", "property"}
RESERVED_LINT = {f"L{i:03d}" for i in range(13, 31)}
HEADING = re.compile(r"^##\s+([SNPC]-\d{2,})\s*[—–-]\s*(.+?)\s*$", re.M)
ID = re.compile(r"[SNPC]-\d{2,}\Z")
DOC_ID = re.compile(r"[a-f0-9]{12}\Z")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def lint_ids(path: Path) -> set[str]:
    """Read actual top-level rule dictionary keys, avoiding import side effects."""
    result = set()
    for node in ast.parse(read_text(path)).body:
        if isinstance(node, ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names = [node.target.id]
        else:
            continue
        if not set(names) & {"RULES", "LINT_RULES"} or not isinstance(node.value, ast.Dict):
            continue
        result.update(k.value for k in node.value.keys
                      if isinstance(k, ast.Constant) and isinstance(k.value, str)
                      and re.fullmatch(r"L\d{3}", k.value))
    if not result:
        raise ValueError("No lint rule dictionary found in plc_lint.py")
    return result


def load_inputs(root: Path):
    directory = root / "40_rules"
    data = json.loads(read_text(directory / "rules.json"))
    docs = {name: read_text(directory / name) for name in RULE_FILES}
    with (root / "tracking/registry.csv").open(encoding="utf-8-sig", newline="") as stream:
        registry = {row["doc_id"]: row.get("pages", "") for row in csv.DictReader(stream)}
    return data, docs, registry, lint_ids(root / "tools/plc_lint.py")


def validate(data, docs, registry, known_lint, root: Path = ROOT):
    errors, warnings = [], []
    headings = {}
    for filename, markdown in docs.items():
        for rule_id, title in HEADING.findall(markdown):
            if rule_id in headings:
                errors.append(f"Duplicate Markdown ID: {rule_id}")
            headings[rule_id] = (filename, title)
    if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
        return ["rules.json must be an object containing a rules array"], warnings
    version = data.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("Invalid or missing version")
    seen = set()
    for index, rule in enumerate(data["rules"], 1):
        if not isinstance(rule, dict):
            errors.append(f"Rule {index}: expected object")
            continue
        rid = rule.get("id")
        if not isinstance(rid, str) or not ID.fullmatch(rid):
            errors.append(f"Rule {index}: invalid ID")
            continue
        if rid in seen:
            errors.append(f"Duplicate JSON ID: {rid}")
        seen.add(rid)
        file = rule.get("file")
        if not isinstance(file, str) or RULE_FILES.get(file) != rid[0]:
            errors.append(f"{rid}: invalid file or ID prefix")
        for key in ("title", "text", "rationale"):
            if not isinstance(rule.get(key), str) or not rule[key].strip():
                errors.append(f"{rid}: missing {key}")
        if headings.get(rid) != (file, rule.get("title")):
            errors.append(f"{rid}: Markdown heading/file mismatch")
        level = rule.get("level")
        if not isinstance(level, str) or level not in LEVELS:
            errors.append(f"{rid}: invalid level")
        source = rule.get("source")
        if source == "repo_convention":
            example = rule.get("example")
            if not isinstance(example, str) or not example.startswith("30_templates/"):
                errors.append(f"{rid}: missing repo example")
            else:
                path = (root / example / "program.ladder.json").resolve()
                if not path.is_relative_to((root / "30_templates").resolve()) or not path.is_file():
                    errors.append(f"{rid}: repo example not found: {example}")
        elif isinstance(source, dict):
            doc_id, pages = source.get("doc_id"), source.get("pages")
            if not isinstance(doc_id, str) or not DOC_ID.fullmatch(doc_id) or doc_id not in registry:
                errors.append(f"{rid}: unknown or invalid doc_id: {doc_id}")
            else:
                try:
                    page_count = int(registry[doc_id])
                except (TypeError, ValueError):
                    page_count = 0
                if page_count < 1:
                    errors.append(f"{rid}: registry page count missing for {doc_id}")
                if (not isinstance(pages, list) or not pages or any(
                        type(page) is not int or not 1 <= page <= page_count for page in pages)):
                    errors.append(f"{rid}: invalid PDF pages for {doc_id}: {pages}")
                elif len(set(pages)) != len(pages):
                    errors.append(f"{rid}: duplicate source pages")
        else:
            errors.append(f"{rid}: invalid source")
        check = rule.get("check")
        if (not isinstance(check, dict) or not isinstance(check.get("type"), str)
                or check["type"] not in CHECK_TYPES):
            errors.append(f"{rid}: invalid check type")
            continue
        ref = check.get("ref")
        if not isinstance(ref, str) or not ref.strip():
            errors.append(f"{rid}: missing check.ref")
        elif check["type"] == "lint" and ref not in known_lint:
            if ref in RESERVED_LINT:
                warnings.append(f"{rid}: {ref} reserved, not yet implemented")
            else:
                errors.append(f"{rid}: unknown lint ID: {ref}")
    for rid in sorted(headings.keys() - seen):
        errors.append(f"{rid}: Markdown rule missing from JSON")
    if not seen:
        errors.append("No rules found")
    return errors, warnings


def self_test(data, docs, registry, known_lint):
    """Mutate independent in-memory copies; assert real validator outcomes."""
    cases = []

    def check(name, mutate, expected, warning=False):
        sample, markdown = copy.deepcopy(data), docs.copy()
        mutate(sample, markdown)
        errors, warnings = validate(sample, markdown, registry, known_lint)
        actual = warnings if warning else errors
        ok = any(expected in message for message in actual) if expected else not actual
        if warning:
            ok = ok and not errors
        cases.append(ok)
        print(f"{'PASS' if ok else 'FAIL'} {name}: {actual}")

    check("baseline", lambda d, m: None, "")
    check("duplicate JSON", lambda d, m: d["rules"].append(d["rules"][0]), "Duplicate JSON ID")
    check("duplicate Markdown", lambda d, m: m.__setitem__("SAFETY.md", m["SAFETY.md"] * 2), "Duplicate Markdown ID")
    check("missing JSON", lambda d, m: d["rules"].pop(), "Markdown rule missing from JSON")
    check("heading mismatch", lambda d, m: d["rules"][0].update(title="Wrong title"), "heading/file mismatch")
    check("unknown doc", lambda d, m: d["rules"][0].update(source={"doc_id": "000000000000", "pages": [1]}), "unknown or invalid doc_id")
    check("bad page", lambda d, m: d["rules"][0]["source"].update(pages=[0, 999999]), "invalid PDF pages")
    check("boolean page", lambda d, m: d["rules"][0]["source"].update(pages=[True]), "invalid PDF pages")
    check("unknown lint", lambda d, m: d["rules"][0].update(check={"type": "lint", "ref": "L999"}), "unknown lint ID")
    check("missing example", lambda d, m: d["rules"][0].update(source="repo_convention", example="30_templates/nonexistent"), "repo example not found")
    check("bad version", lambda d, m: d.update(version=""), "Invalid or missing version")
    check("bad check", lambda d, m: d["rules"][0].update(check={"type": "unknown"}), "invalid check type")
    check("bad level", lambda d, m: d["rules"][0].update(level="OPTIONAL"), "invalid level")
    check("malformed level", lambda d, m: d["rules"][0].update(level=[]), "invalid level")
    check("malformed check type", lambda d, m: d["rules"][0].update(check={"type": []}), "invalid check type")
    pending = sorted(RESERVED_LINT - known_lint)
    if pending:
        check("reserved lint", lambda d, m: d["rules"][0].update(check={"type": "lint", "ref": pending[0]}), "reserved", warning=True)
    print(f"Self-test: {sum(cases)}/{len(cases)} passed; {len(cases) - sum(cases)} failed")
    return all(cases)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        data, docs, registry, known_lint = load_inputs(ROOT)
        errors, warnings = validate(data, docs, registry, known_lint)
    except (OSError, UnicodeError, ValueError, SyntaxError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARNING: {message}")
    print(f"Rules validation: {len(errors)} errors, {len(warnings)} warnings")
    if errors:
        return 1
    counts = Counter(rule["file"] for rule in data["rules"])
    print(f"{sum(counts.values())} rules across {len(counts)} files; {len(known_lint)} registered lint IDs")
    return int(args.self_test and not self_test(data, docs, registry, known_lint))


if __name__ == "__main__":
    raise SystemExit(main())

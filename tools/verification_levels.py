"""Manage checklist verification and human-supplied target evidence."""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("source_checked", "software_checked", "target_tested")
QUALIFYING = {"ide_compile", "ide_import", "plc_run"}
AI_NAMES = {"ai", "codex", "claude", "agent", "bot", "gpt", "chatgpt"}
TABLES = {"instruction": "instructions_done.csv", "template": "templates_done.csv"}
ID_PATTERN = r"[A-Za-z0-9_-]+"
EVIDENCE_TAG = re.compile(r"(?:^|; )evidence=([A-Za-z0-9_-]+)(?=; |$)")
PREVIOUS_TAG = re.compile(r"(?:^|; )previous_verified=([a-z_]+)(?=; |$)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_file(root, relative):
    require(isinstance(relative, str) and relative, "Missing file path")
    path = Path(relative)
    require(not path.is_absolute() and not path.drive and ".." not in path.parts,
            f"Unsafe path: {relative}")
    resolved = (root / path).resolve()
    require(resolved.is_relative_to(root.resolve()), f"Path escapes root: {relative}")
    require(resolved.is_file(), f"File missing: {relative}")
    return resolved


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)


def csv_bytes(fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def page_numbers(text):
    pages = set()
    for token in re.split(r"[,;]", text):
        match = re.fullmatch(r"\s*(\d+)(?:\s*-\s*(\d+))?\s*", token)
        require(match, f"Invalid page expression: {text}")
        first, last = int(match[1]), int(match[2] or match[1])
        require(1 <= first <= last, f"Invalid page range: {token}")
        pages.update(range(first, last + 1))
    return pages


def markers(note):
    return EVIDENCE_TAG.findall(note), PREVIOUS_TAG.findall(note)


class Library:
    def __init__(self, root):
        self.root = root.resolve()
        self.tracking = self.root / "tracking"
        self.evidence = self.tracking / "evidence"
        self.fields = {}
        self.rows = {}
        self.records = {}
        self.errors = []
        self.pages = {}
        self.registry = {r["doc_id"]: r for r in read_csv(self.tracking / "registry.csv")[1]}
        schema = read_json(self.root / "20_structured/schemas/evidence.schema.json")
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for kind, filename in TABLES.items():
            self.fields[kind], self.rows[kind] = read_csv(self.tracking / filename)
            for row in self.rows[kind]:
                key = row["json_path"] if kind == "instruction" else row["template_id"]
                try:
                    require((kind, key) not in self.records, f"Duplicate record: {key}")
                    path = row["json_path"] if kind == "instruction" else row["ladder_ir"]
                    data = read_json(safe_file(self.root, path))
                    self.records[kind, key] = (row, data, path)
                    self.check_record(kind, row, data)
                except (ValueError, OSError, KeyError, TypeError) as exc:
                    self.errors.append(f"{kind} {key}: {exc}")

    def source(self, doc_id, pages):
        require(re.fullmatch(r"[a-f0-9]{12}", doc_id), f"Invalid doc_id: {doc_id}")
        row = self.registry.get(doc_id)
        require(row and row["status"] not in {"DUP", "SKIP", "OLD_REV", "ERROR"},
                f"Unusable source: {doc_id}")
        require(pages and min(pages) >= 1 and max(pages) <= int(row["pages"]),
                f"Invalid PDF pages: {doc_id}")
        if doc_id not in self.pages:
            path = safe_file(self.root, f"10_processed/text/{row['group']}/{doc_id}.md")
            self.pages[doc_id] = set(map(int, re.findall(
                r"<!-- page: (\d+) -->", path.read_text(encoding="utf-8"))))
        require(pages <= self.pages[doc_id], f"Missing extracted page markers: {doc_id}")

    def check_record(self, kind, row, data):
        require(row["verified"] in LEVELS, f"Invalid verification: {row['verified']}")
        require(data.get("sources"), "No sources")
        cited = {}
        for source in data["sources"]:
            start, end = source["page_start"], source["page_end"]
            require(type(start) is int and type(end) is int and 1 <= start <= end,
                    "Invalid source range")
            pages = set(range(start, end + 1))
            self.source(source["doc_id"], pages)
            cited.setdefault(source["doc_id"], set()).update(pages)
        if kind == "instruction":
            require(data["id"] == Path(row["json_path"]).stem, "JSON id differs from filename")
            require(data["vendor"] == row["vendor"] and data["family"] == row["family"],
                    "Vendor/family differs from JSON")
            pages = page_numbers(row["source_pages"])
            self.source(row["source_doc_id"], pages)
            require(pages <= cited.get(row["source_doc_id"], set()),
                    "Checklist citation absent from JSON sources")
        else:
            for field in ("st", "ladder_ir", "mitsubishi", "siemens", "codesys", "other_vendors"):
                if row.get(field):
                    safe_file(self.root, row[field])
            testcase = safe_file(self.root, row["testcase"])
            if testcase.suffix == ".json":
                cases = read_json(testcase)
                require(isinstance(cases.get("cases"), list) and cases["cases"],
                        "Missing test cases")
                require(cases.get("template") == data["id"], "Testcase template mismatch")
            else:
                require(row["category"] == "G04_conformance"
                        and row["testcase"] == "tools/evaluate_ladder.py"
                        and testcase.stat().st_size > 0, "Invalid testcase reference")

    def resolve_subject(self, subject):
        matches = []
        for key, (_, data, path) in self.records.items():
            if key[0] != subject["kind"]:
                continue
            identifiers = {data["id"], key[1]}
            if "id" in subject and subject["id"] not in identifiers:
                continue
            if "json_path" in subject and subject["json_path"] != path:
                continue
            matches.append(key)
        require(len(matches) == 1, f"Unknown or ambiguous subject: {subject}")
        return matches[0]

    def evidence_path(self, evidence_id):
        require(re.fullmatch(ID_PATTERN, evidence_id) and evidence_id != "_example",
                f"Invalid real evidence ID: {evidence_id}")
        folder = (self.evidence / evidence_id).resolve()
        require(folder.is_relative_to(self.evidence.resolve()), "Evidence directory escapes root")
        return folder

    def validate_evidence(self, evidence_id):
        folder = self.evidence_path(evidence_id)
        data = read_json(safe_file(folder, "evidence.json"))
        failures = sorted(self.validator.iter_errors(data), key=lambda e: str(e.path))
        require(not failures, "; ".join(e.message for e in failures))
        require(data["evidence_id"] == evidence_id, "Evidence ID differs from folder")
        require(not data.get("example"), "Example evidence cannot be counted")
        require(not (folder / "revocation.json").exists(), "Evidence revoked")
        require(not (set(re.findall(r"[a-z0-9]+", data["tester"].casefold())) & AI_NAMES),
                "Tester must be human")
        subjects = [self.resolve_subject(s) for s in data["subjects"]]
        require(len(subjects) == len(set(subjects)), "Duplicate evidence subject")
        paths = set()
        for artifact in data["artifacts"]:
            path = safe_file(folder, artifact["path"])
            require(path not in paths, f"Duplicate artifact: {artifact['path']}")
            paths.add(path)
            require(sha256(path) == artifact["sha256"].lower(),
                    f"Artifact hash mismatch: {artifact['path']}")
        return data, set(subjects)

    def qualifying_evidence(self, evidence_id):
        data, subjects = self.validate_evidence(evidence_id)
        require(data["result"] == "pass", "Evidence result must be pass")
        require(data["type"] in QUALIFYING,
                "Simulator-only evidence cannot promote to target_tested")
        return data, subjects

    def check(self):
        errors = list(self.errors)
        evidence_cache = {}
        for key, (row, _, _) in self.records.items():
            ids, previous = markers(row["note"])
            try:
                if row["verified"] != "target_tested":
                    require(not ids and not previous, "Evidence tags on non-target record")
                    continue
                require(len(ids) == 1, "Expected exactly one evidence ID")
                require(len(previous) == 1 and previous[0] in LEVELS[:2],
                        "Missing or invalid previous_verified")
                if ids[0] not in evidence_cache:
                    evidence_cache[ids[0]] = self.qualifying_evidence(ids[0])
                require(key in evidence_cache[ids[0]][1], "Evidence does not cover subject")
            except (ValueError, OSError, KeyError, TypeError) as exc:
                errors.append(f"{key[0]} {key[1]}: {exc}")
        return errors

    def report(self):
        distributions = Counter()
        totals = Counter()
        target_tests = Counter()
        for kind, rows in self.rows.items():
            for row in rows:
                totals[kind, row["verified"]] += 1
        for (kind, key), (row, _, _) in self.records.items():
            if kind == "instruction":
                profiles = [(row["vendor"], row["family"])]
            else:
                # These are the exported profiles, not evidence of testing each target.
                profiles = [("mitsubishi", "FX3U"), ("siemens", "S7-1200"),
                            ("codesys", "Standard")]
            level = row["verified"]
            if level == "target_tested":
                ids, previous = markers(row["note"])
                if len(ids) == 1 and len(previous) == 1:
                    try:
                        data, subjects = self.qualifying_evidence(ids[0])
                        require((kind, key) in subjects, "Evidence does not cover subject")
                        target = data["target"]
                        target_tests[kind, target["vendor"], target["family"]] += 1
                        # Other export profiles retain their prior verification level.
                        level = previous[0]
                    except (ValueError, OSError, KeyError, TypeError):
                        pass
            for vendor, family in profiles:
                distributions[kind, vendor, family, level] += 1
        return {
            "totals": {k: {level: totals[k, level] for level in LEVELS}
                       for k in TABLES},
            "by_vendor_family": [
                {"kind": k, "vendor": v, "family": f, "level": level, "count": n}
                for (k, v, f, level), n in sorted(distributions.items())],
            "target_tests": [
                {"kind": k, "vendor": v, "family": f, "level": "target_tested", "count": n}
                for (k, v, f), n in sorted(target_tests.items())],
            "errors": self.check(),
        }

    def save_tables(self, kinds, extra=None):
        changes = {self.tracking / TABLES[k]: csv_bytes(self.fields[k], self.rows[k])
                   for k in kinds}
        changes.update(extra or {})
        before = {p: p.read_bytes() if p.exists() else None for p in changes}
        written = []
        try:
            for path, content in changes.items():
                atomic_write(path, content)
                written.append(path)
        except OSError:
            for path in reversed(written):
                if before[path] is None:
                    path.unlink()
                else:
                    atomic_write(path, before[path])
            raise

    def promote(self, evidence_id, dry_run=False):
        errors = self.check()
        require(not errors, "Checklist check failed: " + "; ".join(errors[:5]))
        _, subjects = self.qualifying_evidence(evidence_id)
        pending = []
        for key in sorted(subjects):
            row = self.records[key][0]
            if row["verified"] == "target_tested":
                require(markers(row["note"])[0] == [evidence_id],
                        f"Subject already has other evidence: {key}")
            else:
                pending.append((key, row))
        if not dry_run:
            for key, row in pending:
                previous = row["verified"]
                row["note"] = "; ".join(filter(None, [row["note"],
                    f"evidence={evidence_id}", f"previous_verified={previous}"]))
                row["verified"] = "target_tested"
            self.save_tables({key[0] for key, _ in pending})
        return len(pending)

    def demote(self, evidence_id, reason):
        folder = self.evidence_path(evidence_id)
        require(folder.is_dir(), "Unknown evidence")
        require(reason.strip(), "Revocation reason required")
        kinds = set()
        count = 0
        # Allow demotion even if the evidence artifact has been lost or corrupted.
        for key, (row, _, _) in self.records.items():
            ids, previous = markers(row["note"])
            if evidence_id not in ids:
                continue
            require(row["verified"] == "target_tested" and ids == [evidence_id]
                    and len(previous) == 1 and previous[0] in LEVELS[:2],
                    f"Invalid verification tags: {key}")
            row["verified"] = previous[0]
            note = EVIDENCE_TAG.sub("", row["note"])
            note = PREVIOUS_TAG.sub("", note)
            row["note"] = note
            kinds.add(key[0])
            count += 1
        revoke = folder / "revocation.json"
        if not revoke.exists():
            self.save_tables(kinds, {revoke: json_bytes({
                "evidence_id": evidence_id, "reason": reason})})
        else:
            self.save_tables(kinds)
        return count


@contextmanager
def mutation_lock(root):
    folder = root / "tracking/evidence"
    folder.mkdir(parents=True, exist_ok=True)
    lock = folder / ".verification.lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as exc:
        raise ValueError("Another verification mutation is active") from exc
    try:
        os.close(fd)
        yield
    finally:
        lock.unlink(missing_ok=True)


def self_test():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        def put(relative, content):
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content if isinstance(content, bytes) else json_bytes(content))
        doc = "0123456789ab"
        source = {"doc_id": doc, "page_start": 1, "page_end": 2}
        ins = "20_structured/instructions/example/example.json"
        ladder = "30_templates/example/program.ladder.json"
        tc = "30_templates/example/testcases.json"
        put(ins, {"id": "example", "vendor": "test", "family": "test", "sources": [source]})
        put(ladder, {"id": "template_example", "sources": [source]})
        put(tc, {"template": "template_example", "cases": [{"test": 1}]})
        put(f"10_processed/text/test/{doc}.md", b"<!-- page: 1 -->\nA\n<!-- page: 2 -->\nB")
        put("tracking/registry.csv", csv_bytes(["doc_id", "status", "pages", "group"],
            [{"doc_id": doc, "status": "INDEXED", "pages": "2", "group": "test"}]))
        instruction = {"json_path": ins, "vendor": "test", "family": "test",
                       "source_doc_id": doc, "source_pages": "1-2",
                       "verified": "source_checked", "note": "original"}
        template = {"template_id": "template_example", "ladder_ir": ladder,
                    "testcase": tc, "verified": "software_checked", "note": ""}
        for kind, row in (("instruction", instruction), ("template", template)):
            put("tracking/" + TABLES[kind], csv_bytes(list(row), [row]))
        schema = "20_structured/schemas/evidence.schema.json"
        put(schema, (ROOT / schema).read_bytes())
        evpath = "tracking/evidence/EV-TEST/"
        put(evpath + "log.txt", b"synthetic self-test only")
        ev = {"evidence_id": "EV-TEST", "type": "ide_compile",
              "target": {"vendor": "test", "family": "test", "ide_version": "1"},
              "subjects": [{"kind": "instruction", "json_path": ins},
                           {"kind": "template", "id": "template_example"}],
              "tester": "Synthetic Human Fixture", "date": "2026-01-01",
              "result": "pass", "procedure": "Synthetic self-test fixture",
              "artifacts": [{"path": "log.txt", "sha256": sha256(root / (evpath + "log.txt"))}],
              "notes": "Synthetic fixture in temporary directory"}
        put(evpath + "evidence.json", ev)
        def rejected(operation):
            try:
                operation()
            except (ValueError, OSError):
                return
            raise AssertionError("Expected rejection")
        assert not Library(root).check()
        original = [(root / "tracking" / name).read_bytes() for name in TABLES.values()]
        assert Library(root).promote("EV-TEST", True) == 2
        assert original == [(root / "tracking" / name).read_bytes() for name in TABLES.values()]
        for field, value in (("tester", "Claude"), ("result", "fail"),
                             ("type", "simulator_run"), ("example", True)):
            put(evpath + "evidence.json", {**ev, field: value})
            rejected(lambda: Library(root).promote("EV-TEST"))
        put(evpath + "evidence.json", ev)
        put(evpath + "log.txt", b"tampered")
        rejected(lambda: Library(root).promote("EV-TEST"))
        put(evpath + "log.txt", b"synthetic self-test only")
        assert Library(root).promote("EV-TEST") == 2
        assert not Library(root).check()
        assert Library(root).promote("EV-TEST") == 0
        assert sum(x["count"] for x in Library(root).report()["target_tests"]) == 2
        put(evpath + "log.txt", b"tampered")
        assert len(Library(root).check()) == 2
        assert Library(root).demote("EV-TEST", "fixture revoked") == 2
        assert not Library(root).check()
        assert Library(root).rows["instruction"][0]["note"] == "original"
        assert Library(root).rows["template"][0]["verified"] == "software_checked"
        rejected(lambda: Library(root).promote("EV-TEST"))
        put(tc, {"template": "template_example", "cases": []})
        assert Library(root).check()
        put(tc, {"template": "template_example", "cases": [{}]})
        put(ins, {"id": "example", "vendor": "test", "family": "test",
                  "sources": [{**source, "page_end": 3}]})
        assert Library(root).check()
        (root / ins).unlink()
        assert Library(root).check()
    print("SELF-TEST PASS (temporary fixture; promotion, dry-run, rejection, tampering, demotion, sources, missing files and testcases)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("check")
    commands.add_parser("report")
    validate = commands.add_parser("evidence-validate")
    validate.add_argument("id")
    promote = commands.add_parser("promote")
    promote.add_argument("evidence_id")
    promote.add_argument("--dry-run", action="store_true")
    demote = commands.add_parser("demote")
    demote.add_argument("id")
    demote.add_argument("--reason", required=True)
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
            return 0
        if args.command in {"promote", "demote"}:
            with mutation_lock(ROOT):
                library = Library(ROOT)
                if args.command == "promote":
                    count = library.promote(args.evidence_id, args.dry_run)
                    print(f"{'Would promote' if args.dry_run else 'Promoted'}: {count}")
                else:
                    print(f"Demoted: {library.demote(args.id, args.reason)}")
            return 0
        library = Library(ROOT)
        if args.command == "evidence-validate":
            data, subjects = library.validate_evidence(args.id)
            print(f"Evidence valid: {args.id}; result={data['result']}; subjects={len(subjects)}")
            return 0
        if args.command in {"check", "report"}:
            report = library.report()
            if args.command == "report":
                atomic_write(library.tracking / "verification_report.json", json_bytes(report))
            print(json.dumps({"totals": report["totals"], "errors": len(report["errors"])},
                             ensure_ascii=False))
            for error in report["errors"]:
                print(error)
            return int(bool(report["errors"]))
        parser.error("Specify a command or --self-test")
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

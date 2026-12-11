"""Controlled knowledge proposals. Approval is supplied by the human CSV ledger."""
from __future__ import annotations

import argparse
import base64
import contextlib
import copy
import csv
import difflib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = "20_structured/schemas"
APPROVALS = "tracking/approvals.csv"
CHANGES = "tracking/knowledge_changes.csv"
APPROVAL_FIELDS = "issue_id,decision,approver,date,note".split(",")
CHANGE_FIELDS = "change_id,date,issue_id,file,pointer,old,new,validator_result,eval_result".split(",")
AGENTS = {"codex", "claude", "agent", "ai", "bot", "gpt"}
ISSUE = re.compile(r"KI-[0-9]{4,}\Z")
GROUP = re.compile(r"[A-Za-z0-9_-]+\Z")
ALIAS_FILE = "20_structured/instructions/aliases_en.json"
CROSSREF_FILE = "20_structured/crossref/instruction_equivalents.json"
csv.field_size_limit(64 * 1024 * 1024)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path, fields=None):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        require(fields is None or reader.fieldnames == fields, f"Invalid CSV header: {path}")
        rows = list(reader)
    require(all(None not in row and None not in row.values() for row in rows),
            f"Malformed CSV: {path}")
    return rows


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def identical(left, right):
    return json.dumps(left, sort_keys=True, ensure_ascii=False) == json.dumps(
        right, sort_keys=True, ensure_ascii=False)


def format_json(value, original):
    if original is None:
        return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    text = original.decode("utf-8")
    indent = re.search(r"(?m)^( +|\t+)(?=\S)", text)
    indentation = indent.group(1) if indent else None
    result = json.dumps(value, ensure_ascii=False, indent=indentation)
    ending = "\r\n" if "\r\n" in text else "\n"
    result = result.replace("\n", ending)
    if text.endswith("\n"):
        result += ending
    return result.encode("utf-8")


def pointer_parts(pointer):
    return [part.replace("~1", "/").replace("~0", "~") for part in pointer.split("/")[1:]]


def index_key(container, key, append=False):
    if isinstance(container, list):
        if append and key == "-":
            return len(container)
        require(re.fullmatch(r"0|[1-9][0-9]*", key), f"Invalid array index: {key}")
        index = int(key)
        require(index < len(container), f"Array index absent: {key}")
        return index
    require(isinstance(container, dict), "Pointer crosses scalar")
    return key


def pointer_parent(data, pointer):
    parts = pointer_parts(pointer)
    require(parts, "Root pointer is reserved for add_record")
    parent = data
    for part in parts[:-1]:
        key = index_key(parent, part)
        require(not isinstance(parent, dict) or key in parent, f"Pointer absent: {pointer}")
        parent = parent[key]
    return parent, parts[-1]


def target_tested_paths(data, path=()):
    if isinstance(data, dict):
        return {path + (key,) for key, value in data.items()
                if key in {"status", "verified", "verification"} and value == "target_tested"} | set().union(
                    *(target_tested_paths(value, path + (key,)) for key, value in data.items()))
    if isinstance(data, list):
        return set().union(*(target_tested_paths(value, path + (index,)) for index, value in enumerate(data)))
    return set()


def atomic_write(path, content):
    if content is None:
        path.unlink(missing_ok=True)
        return
    fd, temp = tempfile.mkstemp(prefix=".proposal-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        Path(temp).unlink(missing_ok=True)


@contextlib.contextmanager
def mutation_lock(root):
    # All instances working on this root share an OS-held lock, released on exit.
    name = hashlib.sha256(str(root.resolve()).casefold().encode()).hexdigest()
    path = Path(tempfile.gettempdir()) / ("plclib-proposal-" + name + ".lock")
    with path.open("a+b") as stream:
        if stream.tell() == 0:
            stream.write(b"0")
            stream.flush()
        stream.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            stream.seek(0)
            if os.name == "nt":
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(stream, fcntl.LOCK_UN)


class Proposals:
    def __init__(self, root=ROOT, library=None):
        self.root = root.resolve()
        self.library = (library or root).resolve()
        schema = load_json(ROOT / SCHEMAS / "knowledge_proposal.schema.json")
        Draft202012Validator.check_schema(schema)
        self.schema = Draft202012Validator(schema)
        self.registry = {r["doc_id"]: r for r in read_csv(self.library / "tracking/registry.csv")}

    def source(self, source):
        doc_id = source["doc_id"]
        require(isinstance(doc_id, str) and re.fullmatch(r"[a-f0-9]{12}", doc_id), "Invalid source ID")
        require(isinstance(source["pages"], list) and len(source["pages"]) == 2 and
                all(type(page) is int for page in source["pages"]), "Invalid source page range")
        start, end = source["pages"]
        entry = self.registry.get(doc_id)
        require(entry and entry["status"] not in {"DUP", "SKIP", "OLD_REV", "ERROR"},
                f"Invalid source: {doc_id}")
        require(1 <= start <= end <= int(entry["pages"]), f"Invalid source pages: {doc_id} {start}-{end}")
        text = self.library / "10_processed/text" / entry["group"] / (doc_id + ".md")
        cache = self.__dict__.setdefault("_markers", {})
        if text not in cache:
            cache[text] = set(map(int, re.findall(r"<!-- page: (\d+) -->", text.read_text(encoding="utf-8"))))
        markers = cache[text]
        require(all(page in markers for page in range(start, end + 1)),
                f"Missing extracted source page: {doc_id} {start}-{end}")

    def target(self, filename):
        parts = filename.split("/")
        require(all(re.fullmatch(r"[A-Za-z0-9_.-]+", part) and part not in {".", ".."}
                    and not part.endswith(".") for part in parts), f"Unsafe path: {filename}")
        path = self.root.joinpath(*parts)
        require(path.resolve() == path and path.is_relative_to(self.root),
                f"Unsafe path or link: {filename}")
        require(not any((self.root.joinpath(*parts[:i])).is_symlink()
                        for i in range(1, len(parts) + 1)), f"Symbolic link: {filename}")
        require(path.suffix == ".json", f"Only JSON is supported: {filename}")
        self.kind(filename)
        return path

    @staticmethod
    def kind(filename):
        parts = PurePosixPath(filename).parts
        if filename == ALIAS_FILE:
            return "alias", ""
        if filename == CROSSREF_FILE:
            return "crossref", ""
        if len(parts) == 4 and parts[:2] in {
            ("20_structured", "instructions"), ("20_structured", "error_codes")
        } and GROUP.fullmatch(parts[2]):
            return ("instruction" if parts[1] == "instructions" else "error_code"), parts[2]
        if len(parts) == 3 and parts[:2] == ("20_structured", "memory_maps"):
            return "memory_map", ""
        if parts[0] == "30_templates" and parts[-1] == "program.ladder.json":
            return "ladder_ir", ""
        if filename == "40_rules/rules.json":
            return "rules", ""
        raise ValueError(f"No supported validator for {filename}")

    def record_ids(self):
        return {path.stem for path in (self.root / "20_structured/instructions").glob("*/*.json")}

    def proposal_path(self, value):
        if ISSUE.fullmatch(value):
            return self.root / "tracking/proposals" / (value + ".json")
        return Path(value)

    def prepare(self, proposal):
        self.schema.validate(proposal)
        files = {}
        for op in proposal["ops"]:
            filename = op["file"]
            path = self.target(filename)
            self.source(op["source"])
            if filename not in files:
                original = path.read_bytes() if path.is_file() else None
                require(original is not None or not path.exists(), f"Target is not a file: {filename}")
                value = json.loads(original.decode("utf-8")) if original is not None else None
                files[filename] = [original, value, []]
            original, value, pointers = files[filename]
            operation = op["op"]
            kind, group = self.kind(filename)
            if operation == "add_record":
                require(original is None and not pointers and path.parent.is_dir(),
                        f"add_record requires a new file in an existing group: {filename}")
                require(kind in {"instruction", "error_code", "memory_map"}, "Unsupported new record type")
                value = copy.deepcopy(op["value"])
                require(value.get("id") == path.stem, "Record ID must equal filename")
                for existing in (self.root / "20_structured" / ("instructions" if kind == "instruction"
                                 else "error_codes" if kind == "error_code" else "memory_maps")).rglob("*.json"):
                    if existing.stem == path.stem:
                        raise ValueError(f"Duplicate record ID: {path.stem}")
                Draft202012Validator(load_json(ROOT / SCHEMAS / (kind + ".schema.json"))).validate(value)
            else:
                require(value is not None, f"Target file absent: {filename}")
                parent, part = pointer_parent(value, op["pointer"])
                key = index_key(parent, part, append=operation == "add_alias")
                exists = isinstance(parent, list) and key < len(parent) or isinstance(parent, dict) and key in parent
                if operation in {"set", "remove_field"}:
                    require(exists, f"Pointer absent: {op['pointer']}")
                    require(identical(parent[key], op["old"]), f"Old value mismatch: {filename}{op['pointer']}")
                    if operation == "set":
                        parent[key] = copy.deepcopy(op["value"])
                    else:
                        del parent[key]
                elif filename == ALIAS_FILE:
                    require(parent is value and isinstance(parent, dict) and not exists,
                            "Alias must be a new instruction ID in aliases_en.json")
                    alias = op["value"]
                    require(isinstance(alias, dict) and set(alias) == {"text", "doc_id", "pages"}
                            and isinstance(alias["text"], str) and alias["text"].strip()
                            and {"doc_id": alias["doc_id"], "pages": alias["pages"]} == op["source"],
                            "Alias requires text, doc_id and pages matching source")
                    require(key in self.record_ids() or any(
                        self.kind(name)[0] == "instruction" and Path(name).stem == key
                        for name in files), f"Unknown alias instruction: {key}")
                    parent[key] = copy.deepcopy(alias)
                else:
                    require(isinstance(parent, list) and part == "-" and
                            len(pointer_parts(op["pointer"])) >= 2 and
                            pointer_parts(op["pointer"])[-2] in {"aliases", "aliases_en"},
                            "add_alias requires an alias array append pointer ending in /-")
                    require(isinstance(op["value"], str) and op["value"].strip(), "Alias must be text")
                    require(not any(isinstance(item, str) and item.casefold() == op["value"].casefold()
                                    for item in parent), "Duplicate alias")
                    parent.append(op["value"])
            baseline = json.loads(original.decode("utf-8")) if original is not None else None
            require(target_tested_paths(value) <= target_tested_paths(baseline),
                    "target_tested promotion requires the evidence workflow")
            pointers.append(op["pointer"])
            files[filename][1] = value
        # Detect duplicate new IDs across the entire proposal, even across groups.
        ids = [Path(name).stem for name, (old, _, _) in files.items() if old is None]
        require(len(ids) == len(set(ids)), "Duplicate new record ID in proposal")
        require(any(old is None or not identical(json.loads(old.decode("utf-8")), value)
                    for old, value, _ in files.values()), "Proposal makes no change")
        return files

    def approval(self, issue_id):
        rows = read_csv(self.root / APPROVALS, APPROVAL_FIELDS)
        approved = False
        for row in rows:
            if row["issue_id"] != issue_id:
                continue
            decision = row["decision"]
            require(decision in {"approved", "rejected"}, "Invalid approval decision")
            if decision == "rejected":
                approved = False
            elif row["approver"].strip() and row["approver"].strip().casefold() not in AGENTS and row["date"].strip():
                approved = True
            else:
                approved = False
        require(approved, f"No valid human approval for {issue_id}")
        ledger = read_csv(self.root / "tracking/knowledge_issues.csv")
        matching = [row for row in ledger if row.get("issue_id") == issue_id]
        require(len(matching) == 1 and matching[0].get("status") == "APPROVED" and
                matching[0].get("proposal") == f"tracking/proposals/{issue_id}.json",
                f"Issue must be APPROVED: {issue_id}")

    def validate_targets(self, files):
        checked = set()
        for filename in files:
            kind, group = self.kind(filename)
            path = self.target(filename)
            if kind in {"instruction", "error_code"}:
                check = (kind, group)
                if check in checked:
                    continue
                self.run_validator("validate_knowledge.py", "--group", group, "--kind", kind,
                                   "--root", str(self.root), "--library-root", str(self.library), "--no-report")
                checked.add(check)
            elif kind == "memory_map":
                if self.root == ROOT:
                    self.run_validator("validate_memory_map.py", "--map", path.stem)
                else:
                    # The existing memory-map CLI has no --root option.
                    script = ("import sys,pathlib; sys.path.insert(0,sys.argv[1]); "
                              "import validate_memory_map as v; "
                              "v.ROOT=pathlib.Path(sys.argv[2]); "
                              "v.MAP_DIR=v.ROOT/'20_structured/memory_maps'; "
                              "v.TEXT_DIR=pathlib.Path(sys.argv[3])/'10_processed/text'; "
                              "sys.argv=['validate_memory_map.py','--map',sys.argv[4]]; "
                              "raise SystemExit(v.main())")
                    self.run_command("-c", script, str(ROOT / "tools"), str(self.root),
                                     str(self.library), path.stem)
            elif kind == "ladder_ir":
                self.run_validator("ladder_ir.py", "validate", str(path))
            elif kind == "rules":
                require(self.root == ROOT, "Rules validator requires a complete repository")
                self.run_validator("validate_rules.py")
            elif kind == "alias":
                data = load_json(path)
                require(isinstance(data, dict), "Aliases must be an object")
                ids = self.record_ids()
                previous = json.loads(files[filename][0].decode("utf-8"))
                for key, alias in data.items():
                    require(key in ids and isinstance(alias, dict) and
                            set(alias) == {"text", "doc_id", "pages"} and
                            isinstance(alias["text"], str) and alias["text"].strip(),
                            f"Invalid alias: {key}")
                    source = {"doc_id": alias["doc_id"], "pages": alias["pages"]}
                    if not identical(alias, previous.get(key)):
                        self.source(source)
                print("PASS aliases")
            elif kind == "crossref":
                rows = load_json(path)
                require(isinstance(rows, list), "Crossref must be an array")
                ids = self.record_ids()
                concepts = set()
                for row in rows:
                    require(isinstance(row, dict) and isinstance(row.get("concept"), str)
                            and row["concept"] not in concepts and isinstance(row.get("note"), str),
                            "Invalid/duplicate crossref concept")
                    concepts.add(row["concept"])
                    for key, value in row.items():
                        if key in {"concept", "note"} or value is None:
                            continue
                        references = value if isinstance(value, list) else [value]
                        require(all(isinstance(ref, str) and ref in ids for ref in references),
                                f"Invalid crossref reference: {row['concept']} {key}")
                print("PASS crossref")

    @staticmethod
    def run_command(*args):
        subprocess.run([sys.executable, "-B", *args], cwd=ROOT, check=True)

    def run_validator(self, script, *args):
        self.run_command(str(ROOT / "tools" / script), *args)

    @staticmethod
    def snapshot(content, pointer=""):
        if content is None:
            return None
        value = json.loads(content.decode("utf-8"))
        present = True
        try:
            for part in pointer_parts(pointer):
                value = value[index_key(value, part)]
        except (ValueError, KeyError, IndexError):
            present, value = False, None
        return {"present": present, "value": value, "sha256": hashlib.sha256(content).hexdigest(),
                "bytes_b64": base64.b64encode(content).decode("ascii")}

    @staticmethod
    def unsnapshot(snapshot):
        if snapshot is None:
            return None
        content = base64.b64decode(snapshot["bytes_b64"], validate=True)
        require(hashlib.sha256(content).hexdigest() == snapshot["sha256"], "Corrupt journal snapshot")
        return content

    def append_changes(self, rows):
        path = self.root / CHANGES
        read_csv(path, CHANGE_FIELDS)
        original = path.read_bytes()
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=CHANGE_FIELDS, lineterminator="\n")
        writer.writerows(rows)
        separator = b"" if original.endswith(b"\n") else b"\n"
        atomic_write(path, original + separator + stream.getvalue().encode("utf-8"))

    def apply(self, issue_id, dry_run=False):
        require(ISSUE.fullmatch(issue_id), "Invalid issue ID")
        with mutation_lock(self.root):
            self.approval(issue_id)
            proposal = load_json(self.proposal_path(issue_id))
            require(proposal.get("issue_id") == issue_id, "Proposal issue ID mismatch")
            files = self.prepare(proposal)
            if dry_run:
                show_plan(files)
                return
            change_id = "KC-" + uuid.uuid4().hex
            rows = []
            with tempfile.TemporaryDirectory(prefix="plclib-backup-") as directory:
                backups = {}
                written = []
                try:
                    for filename, (old, data, pointers) in files.items():
                        path = self.target(filename)
                        require((path.read_bytes() if path.exists() else None) == old,
                                f"Target changed during plan: {filename}")
                        backup = Path(directory) / str(len(backups))
                        if old is not None:
                            backup.write_bytes(old)
                        backups[filename] = backup if old is not None else None
                        new = format_json(data, old)
                        atomic_write(path, new)
                        written.append(filename)
                        pointer = pointers[0] if len(pointers) == 1 else ""
                        rows.append(dict(change_id=change_id, date=timestamp(), issue_id=issue_id,
                                         file=filename, pointer=pointer,
                                         old=json.dumps(self.snapshot(old, pointer), ensure_ascii=False),
                                         new=json.dumps(self.snapshot(new, pointer), ensure_ascii=False),
                                         validator_result="PASS", eval_result=""))
                    self.validate_targets(files)
                    self.approval(issue_id)
                    self.append_changes(rows)
                except BaseException:
                    for filename in reversed(written):
                        backup = backups[filename]
                        atomic_write(self.target(filename), backup.read_bytes() if backup else None)
                    print("ROLLBACK: restored original files", file=sys.stderr)
                    raise
            print(f"APPLIED {issue_id}: {change_id}")
            print(f"python tools/knowledge_issues.py set-status {issue_id} APPLIED")

    def revert(self, change_id):
        with mutation_lock(self.root):
            journal = read_csv(self.root / CHANGES, CHANGE_FIELDS)
            rows = [row for row in journal if row["change_id"] == change_id]
            require(rows and all(row["validator_result"] == "PASS" for row in rows),
                    f"Unknown or non-apply change: {change_id}")
            changes = []
            for row in rows:
                require(not any(later["file"] == row["file"] for later in journal[journal.index(row) + 1:]),
                        f"Later journal change exists: {row['file']}")
                path = self.target(row["file"])
                old = self.unsnapshot(json.loads(row["old"]))
                new = self.unsnapshot(json.loads(row["new"]))
                require((path.read_bytes() if path.exists() else None) == new,
                        f"File changed since apply: {row['file']}")
                changes.append((path, old, new, row))
            written = []
            try:
                for path, old, new, row in changes:
                    atomic_write(path, old)
                    written.append((path, new))
                reversal = "KC-" + uuid.uuid4().hex
                self.append_changes([dict(row, change_id=reversal, date=timestamp(),
                                          old=row["new"], new=row["old"],
                                          validator_result="REVERTED", eval_result="")
                                     for _, _, _, row in changes])
            except BaseException:
                for path, new in reversed(written):
                    atomic_write(path, new)
                raise
            print(f"REVERTED {change_id}: {len(changes)} files")


def show_plan(files):
    for filename, (old, value, _) in files.items():
        before = old.decode("utf-8").splitlines() if old is not None else []
        after = format_json(value, old).decode("utf-8").splitlines()
        for line in difflib.unified_diff(before, after, fromfile=filename if old else "/dev/null",
                                         tofile=filename, lineterm=""):
            print(line)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    sub = parser.add_subparsers(dest="command")
    for name in ("validate", "plan"):
        sub.add_parser(name).add_argument("proposal")
    apply = sub.add_parser("apply")
    apply.add_argument("issue_id")
    apply.add_argument("--dry-run", action="store_true")
    sub.add_parser("revert").add_argument("change_id")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
            return 0
        app = Proposals()
        if args.command in {"validate", "plan"}:
            proposal = load_json(app.proposal_path(args.proposal))
            if ISSUE.fullmatch(args.proposal):
                require(proposal.get("issue_id") == args.proposal, "Proposal issue ID mismatch")
            files = app.prepare(proposal)
            if args.command == "plan":
                show_plan(files)
            else:
                print(f"VALID: {len(files)} target files")
        elif args.command == "apply":
            app.apply(args.issue_id, args.dry_run)
        elif args.command == "revert":
            app.revert(args.change_id)
        else:
            parser.error("Command required")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


def self_test():
    """Exercise the real validator and all mutations on copies in a temp directory."""
    fixtures = ROOT / "tools/fixtures/proposals"
    valid = load_json(fixtures / "valid_set.json")
    alias = load_json(fixtures / "valid_alias.json")
    target = valid["ops"][0]["file"]
    alias_id = pointer_parts(alias["ops"][0]["pointer"])[0]
    passes = 0

    def check(name, condition):
        nonlocal passes
        require(condition, f"SELF-TEST FAIL: {name}")
        passes += 1
        print(f"PASS {name}")

    def refused(name, action, expected):
        try:
            action()
        except Exception as exc:
            check(name, expected in str(exc))
        else:
            raise AssertionError(f"Expected refusal: {name}")

    with tempfile.TemporaryDirectory(prefix="plclib-proposal-test-") as directory:
        root = Path(directory)
        tracking = root / "tracking"
        (tracking / "proposals").mkdir(parents=True)
        sample_dir = Path(target).parent
        (root / sample_dir).mkdir(parents=True)
        for sample in (ROOT / sample_dir).glob("*.json"):
            (root / sample_dir / sample.name).write_bytes(sample.read_bytes())
        alias_record = next((ROOT / "20_structured/instructions").glob(f"*/{alias_id}.json"))
        alias_relative = alias_record.relative_to(ROOT)
        (root / alias_relative).parent.mkdir(parents=True, exist_ok=True)
        (root / alias_relative).write_bytes(alias_record.read_bytes())
        aliases = load_json(ROOT / ALIAS_FILE)
        # Use the real entries for the copied sample records only.
        subset = {key: value for key, value in aliases.items()
                  if (root / sample_dir / (key + ".json")).is_file()}
        (root / ALIAS_FILE).write_bytes(format_json(subset, None))
        (root / APPROVALS).write_bytes((",".join(APPROVAL_FIELDS) + "\n").encode())
        (root / CHANGES).write_bytes((",".join(CHANGE_FIELDS) + "\n").encode())
        (tracking / "knowledge_issues.csv").write_text(
            "issue_id,status,proposal\n" + valid["issue_id"] + ",APPROVED,tracking/proposals/" +
            valid["issue_id"] + ".json\n", encoding="utf-8")
        app = Proposals(root, ROOT)
        issue = valid["issue_id"]
        proposal_file = app.proposal_path(issue)
        original = (root / target).read_bytes()
        journal = (root / CHANGES).read_bytes()

        def save(proposal):
            proposal_file.write_bytes(format_json(proposal, None))

        def approve(approver, rejected=False):
            rows = f"{issue},approved,{approver},2026-12-09,test only\n"
            if rejected:
                rows += f"{issue},rejected,Human Test,2026-12-09,test only\n"
            (root / APPROVALS).write_bytes((",".join(APPROVAL_FIELDS) + "\n" + rows).encode())

        save(valid)
        refused("missing approval", lambda: app.apply(issue), "No valid human approval")
        approve("claude")
        refused("agent approval", lambda: app.apply(issue), "No valid human approval")
        approve("Human Test", rejected=True)
        refused("later rejection", lambda: app.apply(issue), "No valid human approval")
        approve("Human Test")
        invalid = copy.deepcopy(valid)
        invalid["ops"][0]["old"] = "wrong old value"
        save(invalid)
        refused("stale old value", lambda: app.apply(issue), "Old value mismatch")
        invalid = copy.deepcopy(valid)
        invalid["ops"][0]["value"] = None
        other = copy.deepcopy(valid["ops"][0])
        other["file"] = str((sample_dir / "plcopen_mc4v2_mc_groupenable.json").as_posix())
        other_record = load_json(root / other["file"])
        other["old"] = other_record["name"]
        other["pointer"] = "/name"
        other["value"] = other_record["name"] + " (MC_GroupEnable)"
        other["source"] = {"doc_id": "a0b1e688e7c6", "pages": [48, 48]}
        invalid["ops"].append(other)
        other_before = (root / other["file"]).read_bytes()
        save(invalid)
        refused("real validator rejects invalid record", lambda: app.apply(issue), "non-zero exit status")
        check("rollback all files and journal", (root / target).read_bytes() == original
              and (root / other["file"]).read_bytes() == other_before
              and (root / CHANGES).read_bytes() == journal)
        save(valid)
        app.apply(issue, dry_run=True)
        check("dry run is read only", (root / target).read_bytes() == original
              and (root / CHANGES).read_bytes() == journal)
        app.apply(issue)
        rows = read_csv(root / CHANGES, CHANGE_FIELDS)
        check("apply and validator PASS", len(rows) == 1 and rows[0]["validator_result"] == "PASS"
              and not rows[0]["eval_result"] and (root / target).read_bytes() != original)
        change_id = rows[0]["change_id"]
        changed = (root / target).read_bytes()
        (root / target).write_bytes(changed + b"\n")
        refused("revert protects subsequent edit", lambda: app.revert(change_id), "File changed")
        (root / target).write_bytes(changed)
        app.revert(change_id)
        check("apply/revert restores exact bytes", (root / target).read_bytes() == original)
        # Reuse the temporary issue only; this cannot approve any repository issue.
        alias["issue_id"] = issue
        save(alias)
        alias_before = (root / ALIAS_FILE).read_bytes()
        app.apply(issue)
        check("add_alias to existing alias map", alias_id in load_json(root / ALIAS_FILE))
        refused("duplicate alias", lambda: app.prepare(alias), "new instruction ID")
        app.revert(read_csv(root / CHANGES, CHANGE_FIELDS)[-1]["change_id"])
        check("alias revert exact bytes", (root / ALIAS_FILE).read_bytes() == alias_before)
        record = load_json(root / target)
        duplicate = copy.deepcopy(valid)
        duplicate["ops"] = [dict(op="add_record", file=target, pointer="", value=record,
                                 source=valid["ops"][0]["source"])]
        refused("add_record existing ID", lambda: app.prepare(duplicate), "new file")
        other_group = root / "20_structured/instructions/test_group"
        other_group.mkdir()
        duplicate["ops"][0]["file"] = (other_group / Path(target).name).relative_to(root).as_posix()
        refused("add_record duplicate ID across groups", lambda: app.prepare(duplicate), "Duplicate record ID")
        promoted = copy.deepcopy(valid)
        promoted["ops"][0].update(pointer="/verification/status", old="source_checked", value="target_tested")
        refused("target_tested gate", lambda: app.prepare(promoted), "evidence workflow")
        # A new file can be added and reverted when its ID is not already present.
        add = copy.deepcopy(valid)
        add["ops"] = [dict(op="add_record", file=other["file"], pointer="", value=other_record,
                           source=other["source"])]
        (root / other["file"]).unlink()
        save(add)
        app.apply(issue)
        check("add_record validates and creates file", load_json(root / other["file"]) == other_record)
        app.revert(read_csv(root / CHANGES, CHANGE_FIELDS)[-1]["change_id"])
        check("revert new record removes file", not (root / other["file"]).exists())
        (root / other["file"]).write_bytes(other_before)
        removal = copy.deepcopy(valid)
        removal["ops"][0].update(op="remove_field", pointer="/sources/0/note",
                                 old=record["sources"][0]["note"])
        removal["ops"][0].pop("value")
        save(removal)
        app.apply(issue)
        check("remove_field validates and removes optional field", "note" not in load_json(root / target)["sources"][0])
        app.revert(read_csv(root / CHANGES, CHANGE_FIELDS)[-1]["change_id"])
        check("remove_field revert exact bytes", (root / target).read_bytes() == original)
    print(f"SELF-TEST: {passes}/{passes} PASS")


if __name__ == "__main__":
    raise SystemExit(main())



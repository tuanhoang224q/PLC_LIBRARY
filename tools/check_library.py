#!/usr/bin/env python3
"""Read-only integrity checks for the PLC_LIBRARY knowledge repository."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
VALID_LANGUAGES = {"ST", "LD", "IL", "FBD", "SFC"}
VALID_VERIFICATION = {"source_checked", "software_checked", "target_tested"}
VALID_RADIX = {2, 8, 10, 16}
GROUP_PREFIXES = {
    "automationdirect_dl405": "ad_dl405_",
    "iec_61131_3_1996": "iec1996_",
    "mitsubishi_fx5": "fx5_",
    "omron_cp1e": "omron_cp1e_",
    "panasonic_fp0r": "panasonic_fp0r_",
    "plcopen_motion_part1_v2": "plcopen_mc1v2_",
    "plcopen_motion_part4_v2": "plcopen_mc4v2_",
    "siemens_pid": "s7pid_",
    "siemens_s7_1200": "s71200_",
    "veichi_vc": "veichi_vc_",
}
CROSSREF_GROUPS = {
    "iec": "iec_61131_3_1996",
    "fx5": "mitsubishi_fx5",
    "s7_1200": "siemens_s7_1200",
    "veichi_vc": "veichi_vc",
    "omron_cp1e": "omron_cp1e",
    "panasonic_fp0r": "panasonic_fp0r",
    "automationdirect_dl405": "automationdirect_dl405",
}
CHECK_NAMES = (
    "source_trace",
    "duplicates",
    "instruction_schema",
    "memory_maps",
    "templates",
    "sync",
    "verification",
)
PAGE_MARKER = re.compile(r"(?m)^<!--\s*page:\s*(\d+)\s*-->\s*$")
DOC_ID = re.compile(r"(?i)(?<![0-9a-f])[0-9a-f]{12}(?![0-9a-f])")
PAGE_LABEL = re.compile(r"(?i)\b(?:pdf|tr(?:ang)?\.?|pages?|pp?\.?)(?=\s|\d|[~≈]|$)\s*(?:pdf\s*)?(?:\*\*)?(?:~|≈)?\s*")
SYMBOL_WORDS = (
    ("<>", "ne"),
    (">=", "ge"),
    ("<=", "le"),
    (">", "gt"),
    ("<", "lt"),
    ("=", "eq"),
    ("+", "add"),
    ("-", "sub"),
    ("*", "mul"),
    ("/", "div"),
    ("↓", "fall"),
    ("↑", "rise"),
)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def relpath(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def page_numbers_from_list(text: str) -> list[int]:
    """Read a comma-separated list of page numbers and ranges."""
    numbers: list[int] = []
    cursor = 0
    while cursor < len(text):
        while cursor < len(text) and (text[cursor].isspace() or text[cursor] == "*"):
            cursor += 1
        match = re.match(r"(\d{1,5})(?:\s*[-–—]\s*(\d{1,5}))?", text[cursor:])
        if not match:
            break
        first = int(match.group(1))
        last = int(match.group(2) or first)
        if last >= first and last - first <= 10000:
            numbers.extend(range(first, last + 1))
        cursor += match.end()
        while cursor < len(text) and text[cursor].isspace():
            cursor += 1
        if cursor >= len(text) or text[cursor] != ",":
            break
        cursor += 1
    return numbers


def markdown_page_numbers(text: str) -> list[int]:
    pages: list[int] = []
    for match in PAGE_LABEL.finditer(text):
        pages.extend(page_numbers_from_list(text[match.end():match.end() + 120]))
    return sorted(set(pages))


def mnemonic_key(mnemonic: str, group: str) -> str:
    value = mnemonic.strip().lower()
    upward = value.startswith("@")
    value = value.removeprefix("@")
    if group == "omron_cp1e":
        match = re.fullmatch(r"(\+\+|--)([a-z]*)", value)
        if match:
            operation = "inc" if match.group(1) == "++" else "dec"
            return operation + match.group(2) + ("up" if upward else "")
    if group == "panasonic_fp0r":
        fixed = {
            "an/": "an_nc",
            "df/": "df_fall",
            "/": "not",
            "or/": "or_nc",
            "st/": "st_nc",
        }
        if value in fixed:
            return fixed[value]
        match = re.fullmatch(r"f(\d+)\s+(.+)", value)
        if match:
            operation_text = match.group(2).replace(" ", "")
            if operation_text in {"d+", "b+", "db+"}:
                operation = "add"
            elif operation_text in {"d-", "b-", "db-"}:
                operation = "sub"
            elif operation_text in {"d*", "b*", "db*", "d*d"}:
                operation = "mul"
            elif operation_text in {"b%", "db%"}:
                operation = "div"
            elif operation_text in {"+1", "d+1", "b+1", "db+1"}:
                operation = "inc"
            elif operation_text in {"-1", "d-1", "b-1", "db-1"}:
                operation = "dec"
            elif operation_text == "mv/":
                operation = "mv_not"
            elif operation_text == "dmv/":
                operation = "dmv_not"
            else:
                operation = ""
            if operation:
                return f"f{match.group(1)}_{operation}"
    if group == "siemens_s7_1200" and value in {"=", "<>", ">", ">=", "<", "<="}:
        value = "cmp" + next(word for symbol, word in SYMBOL_WORDS if symbol == value)
    elif value.startswith("bkcmp"):
        return "bkcmp"
    for symbol, word in SYMBOL_WORDS:
        value = value.replace(symbol, word)
    value = re.sub(r"[^a-z0-9]", "", value)
    return value + ("up" if upward else "")


def page_marker_index(text: str) -> dict[int, str]:
    matches = list(PAGE_MARKER.finditer(text))
    pages: dict[int, str] = {}
    for index, match in enumerate(matches):
        page = int(match.group(1))
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[match.end():end].strip()
        pages[page] = (pages.get(page, "") + "\n" + body).strip()
    return pages


class Checker:
    def __init__(self, root: Path, selected: set[str] | None = None) -> None:
        self.root = root.resolve()
        self.selected = selected or set(CHECK_NAMES)
        self.findings: list[dict[str, str]] = []
        self._finding_keys: set[tuple[str, str, str, str]] = set()
        self.registry: dict[str, dict[str, str]] = {}
        self.page_cache: dict[str, dict[str, Any]] = {}
        self.instruction_records: list[tuple[Path, dict[str, Any], str]] = []
        self.instruction_groups: dict[str, str] = {}
        self.stats: Counter[str] = Counter()

    def add(self, code: str, path: str | Path, detail: str, severity: str = "error") -> None:
        path_text = relpath(path, self.root) if isinstance(path, Path) else path
        key = (code, severity, path_text, detail)
        if key in self._finding_keys:
            return
        self._finding_keys.add(key)
        self.findings.append({
            "code": code,
            "severity": severity,
            "path": path_text,
            "detail": detail,
        })

    def load_registry(self) -> None:
        path = self.root / "tracking/registry.csv"
        try:
            rows = read_csv(path)
        except (OSError, csv.Error) as error:
            self.add("REGISTRY_READ_ERROR", path, str(error))
            return
        for row in rows:
            doc_id = (row.get("doc_id") or "").strip()
            if not doc_id:
                continue
            if doc_id in self.registry:
                self.add("REGISTRY_DUPLICATE_DOC_ID", path, f"duplicate doc_id {doc_id}")
            self.registry[doc_id] = row
        self.stats["registry_documents"] = len(self.registry)

    def page_info(self, doc_id: str) -> dict[str, Any]:
        if doc_id in self.page_cache:
            return self.page_cache[doc_id]
        entry = self.registry.get(doc_id)
        if not entry:
            info = {"total": 0, "pages": {}, "markdown": None, "metadata": None}
            self.page_cache[doc_id] = info
            return info
        group = (entry.get("group") or "").strip()
        base = self.root / "10_processed/text" / group / doc_id
        markdown = base.with_suffix(".md")
        metadata = base.with_suffix(".json")
        pages: dict[int, str] = {}
        if markdown.is_file():
            try:
                pages = page_marker_index(markdown.read_text(encoding="utf-8-sig"))
            except OSError:
                pages = {}
        metadata_pages: int | None = None
        if metadata.is_file():
            try:
                data = read_json(metadata)
                candidate = data.get("pages") if isinstance(data, dict) else None
                if integer(candidate) and candidate > 0:
                    metadata_pages = candidate
            except (OSError, ValueError, TypeError):
                metadata_pages = None
        marker_total = max(pages, default=0)
        info = {
            "total": metadata_pages or marker_total,
            "pages": pages,
            "markdown": markdown if markdown.is_file() else None,
            "metadata": metadata if metadata.is_file() else None,
        }
        self.page_cache[doc_id] = info
        return info

    def check_source_ref(
        self,
        reference: dict[str, Any],
        source_path: str,
        location: str,
    ) -> None:
        doc_id = reference.get("doc_id")
        if not isinstance(doc_id, str) or not re.fullmatch(r"[0-9a-fA-F]{12}", doc_id):
            self.add("SOURCE_DOC_ID_INVALID", source_path, f"{location}: invalid doc_id")
            return
        doc_id = doc_id.lower()
        entry = self.registry.get(doc_id)
        if entry is None:
            self.add("SOURCE_DOC_MISSING", source_path, f"{location}: {doc_id} not found in tracking/registry.csv")
            return
        status = (entry.get("status") or "").strip().upper()
        if status in {"DUP", "SKIP"}:
            self.add("SOURCE_DOC_EXCLUDED", source_path, f"{location}: {doc_id} has registry status={status}")
            return

        if source_path.replace("\\", "/").startswith("50_eval/"):
            info = self.page_info(doc_id)
            if info["markdown"] is None:
                self.add("SOURCE_TEXT_FILE_MISSING", source_path, f"{location}: missing 10_processed/text/{entry.get('group')}/{doc_id}.md")
                return
            page_keys = ("pages", "page", "page_start", "page_end", "$page_any")
            if not any(key in reference and reference[key] not in (None, []) for key in page_keys):
                self.add("SOURCE_PAGE_OPTIONAL", source_path, f"{location}: {doc_id} is eval data; source pages are optional", "warning")
            return

        pages_value = reference.get("pages")
        pages: list[int] = []
        if isinstance(pages_value, list):
            pages = [page for page in pages_value if integer(page)]
            if len(pages) != len(pages_value):
                self.add("SOURCE_PAGE_INVALID", source_path, f"{location}: pages must be a list of integers")
        elif pages_value is not None:
            if integer(pages_value):
                pages = [pages_value]
            else:
                self.add("SOURCE_PAGE_INVALID", source_path, f"{location}: pages must be an integer or a list")
        elif "page_start" in reference or "page_end" in reference:
            first = reference.get("page_start")
            last = reference.get("page_end")
            if integer(first) and integer(last) and first <= last and last - first <= 10000:
                pages = list(range(first, last + 1))
            else:
                self.add("SOURCE_PAGE_INVALID", source_path, f"{location}: invalid page_start/page_end")
        elif integer(reference.get("page")):
            pages = [reference["page"]]
        else:
            self.add("SOURCE_PAGE_MISSING", source_path, f"{location}: {doc_id} has no source pages declared")
            return
        if not pages:
            self.add("SOURCE_PAGE_MISSING", source_path, f"{location}: {doc_id} has no source pages declared")
            return

        info = self.page_info(doc_id)
        if info["markdown"] is None:
            self.add("SOURCE_TEXT_FILE_MISSING", source_path, f"{location}: missing 10_processed/text/{entry.get('group')}/{doc_id}.md")
            return
        total = info["total"]
        for page in sorted(set(pages)):
            if page < 1 or (total and page > total):
                self.add(
                    "SOURCE_PAGE_OUT_OF_RANGE",
                    source_path,
                    f"{location}: {doc_id} page {page}, total pages {total or 'unknown'}",
                )
                continue
            if page not in info["pages"]:
                self.add("SOURCE_PAGE_MARKER_MISSING", source_path, f"{location}: {doc_id} missing marker <!-- page: {page} -->")
            elif not info["pages"][page].strip():
                self.add("SOURCE_PAGE_EMPTY", source_path, f"{location}: {doc_id} page {page} has no text")

    def walk_source_refs(self, value: Any, source_path: str, location: str = "$") -> None:
        if isinstance(value, dict):
            if "doc_id" in value:
                self.check_source_ref(value, source_path, location)
            for key, child in value.items():
                self.walk_source_refs(child, source_path, f"{location}.{key}")
        elif isinstance(value, list):
            for index, child in enumerate(value):
                self.walk_source_refs(child, source_path, f"{location}[{index}]")

    def load_structured_records(self) -> None:
        categories = (
            ("instructions", self.root / "20_structured/instructions"),
            ("memory_maps", self.root / "20_structured/memory_maps"),
            ("error_codes", self.root / "20_structured/error_codes"),
        )
        seen_ids: dict[str, str] = {}
        for category, folder in categories:
            for path in sorted(folder.rglob("*.json")) if folder.exists() else []:
                if category == "instructions" and path.name == "aliases_en.json":
                    continue
                try:
                    data = read_json(path)
                except (OSError, ValueError) as error:
                    self.add("JSON_INVALID", path, str(error))
                    continue
                if not isinstance(data, dict):
                    self.add("RECORD_NOT_OBJECT", path, "JSON record must be an object")
                    continue
                if category == "instructions":
                    group = path.parent.name
                    self.instruction_records.append((path, data, group))
                    record_id = data.get("id")
                    if isinstance(record_id, str):
                        self.instruction_groups[record_id] = group
                record_id = data.get("id")
                if isinstance(record_id, str) and record_id:
                    if record_id in seen_ids:
                        self.add("DUPLICATE_RECORD_ID", path, f"id={record_id} already appears at {seen_ids[record_id]}")
                    else:
                        seen_ids[record_id] = relpath(path, self.root)
                self.walk_source_refs(data, relpath(path, self.root))
                verification = data.get("verification")
                if isinstance(verification, dict) and verification.get("status") not in VALID_VERIFICATION:
                    self.add(
                        "VERIFICATION_LEVEL_INVALID",
                        path,
                        f"verification.status={verification.get('status')!r}",
                    )
        self.stats["instruction_records"] = len(self.instruction_records)
        self.stats["memory_maps"] = len(list((self.root / "20_structured/memory_maps").glob("*.json")))
        self.stats["error_code_records"] = len(list((self.root / "20_structured/error_codes").rglob("*.json")))

    def check_source_trace(self) -> None:
        self.load_registry()
        self.load_structured_records()

        aliases_path = self.root / "20_structured/instructions/aliases_en.json"
        if aliases_path.is_file():
            try:
                aliases = read_json(aliases_path)
                if isinstance(aliases, dict):
                    for alias_id, value in aliases.items():
                        if alias_id not in self.instruction_groups:
                            self.add("ALIAS_TARGET_MISSING", aliases_path, f"alias key {alias_id} does not refer to an instruction ID")
                        self.walk_source_refs(value, relpath(aliases_path, self.root), f"$.{alias_id}")
            except (OSError, ValueError) as error:
                self.add("JSON_INVALID", aliases_path, str(error))

        for folder in (
            self.root / "20_structured/crossref",
            self.root / "40_rules",
            self.root / "50_eval",
        ):
            if not folder.exists():
                continue
            for path in sorted(folder.rglob("*.json")):
                if any(part.lower() in {"selftest", "self_test", "self-tests"} for part in path.parts):
                    continue
                try:
                    data = read_json(path)
                except (OSError, ValueError) as error:
                    self.add("JSON_INVALID", path, str(error))
                    continue
                self.walk_source_refs(data, relpath(path, self.root))

        markdown_files = list((self.root / "30_templates").rglob("README.md"))
        markdown_files += list((self.root / "30_templates").rglob("vendor_*.md"))
        for path in sorted(set(markdown_files)):
            try:
                content = path.read_text(encoding="utf-8-sig")
            except OSError as error:
                self.add("TEXT_READ_ERROR", path, str(error))
                continue
            for line_number, line in enumerate(content.splitlines(), start=1):
                matches = list(DOC_ID.finditer(line))
                for index, match in enumerate(matches):
                    end = matches[index + 1].start() if index + 1 < len(matches) else len(line)
                    segment = line[match.end():end]
                    if len(matches) == 1 and not PAGE_LABEL.search(segment):
                        segment = line
                    pages = markdown_page_numbers(segment)
                    reference = {"doc_id": match.group(0).lower(), "pages": pages}
                    self.check_source_ref(
                        reference,
                        relpath(path, self.root),
                        f"line {line_number}",
                    )
        self.stats["template_markdown_files"] = len(markdown_files)

    def check_duplicates(self) -> None:
        signatures: dict[tuple[Any, ...], str] = {}
        ids = set(self.instruction_groups)
        for path, record, group in self.instruction_records:
            record_id = record.get("id")
            if record_id and path.stem != record_id:
                self.add("INSTRUCTION_FILE_ID_MISMATCH", path, f"file stem={path.stem}, id={record_id}")
            signature_operands = []
            for operand in record.get("operands", []) if isinstance(record.get("operands"), list) else []:
                if not isinstance(operand, dict):
                    continue
                signature_operands.append((
                    str(operand.get("name", "")).strip().lower(),
                    str(operand.get("role", operand.get("direction", ""))).strip().lower(),
                    tuple(sorted(str(item).strip().lower() for item in operand.get("data_types", []) if isinstance(item, str))),
                ))
            signature = (
                str(record.get("vendor", "")).strip().lower(),
                str(record.get("family", "")).strip().lower(),
                str(record.get("mnemonic", "")).strip().lower(),
                tuple(signature_operands),
            )
            if signature in signatures:
                self.add(
                    "DUPLICATE_INSTRUCTION_SIGNATURE",
                    path,
                    f"same vendor/family, mnemonic and operands as {signatures[signature]}",
                )
            else:
                signatures[signature] = relpath(path, self.root)

        crossref_folder = self.root / "20_structured/crossref"
        for path in sorted(crossref_folder.glob("*.json")) if crossref_folder.exists() else []:
            try:
                records = read_json(path)
            except (OSError, ValueError):
                continue
            if not isinstance(records, list):
                self.add("CROSSREF_NOT_LIST", path, "Cross-reference must be a list")
                continue
            for index, record in enumerate(records):
                if not isinstance(record, dict):
                    self.add("CROSSREF_RECORD_INVALID", path, f"record[{index}] is not an object")
                    continue
                for field, expected_group in CROSSREF_GROUPS.items():
                    for key in (field, field + "_related"):
                        if key not in record:
                            continue
                        targets = record[key]
                        if targets is None or targets == "":
                            continue
                        if not isinstance(targets, list):
                            targets = [targets]
                        for target in targets:
                            if not isinstance(target, str) or not target:
                                self.add("CROSSREF_TARGET_INVALID", path, f"record[{index}].{key} contains an invalid target")
                            elif target not in ids:
                                self.add("CROSSREF_TARGET_MISSING", path, f"record[{index}].{key} refers to a nonexistent ID: {target}")
                            elif self.instruction_groups.get(target) != expected_group:
                                self.add(
                                    "CROSSREF_GROUP_MISMATCH",
                                    path,
                                    f"record[{index}].{key} refers to {target} in {self.instruction_groups.get(target)}, expected {expected_group}",
                                )

    def check_instruction_schema(self) -> None:
        for path, record, group in self.instruction_records:
            record_id = record.get("id")
            prefix = GROUP_PREFIXES.get(group)
            if prefix and (not isinstance(record_id, str) or not record_id.startswith(prefix)):
                self.add("INSTRUCTION_ID_PREFIX_INVALID", path, f"id={record_id!r}, required group prefix {prefix}")
            mnemonic = record.get("mnemonic")
            if not isinstance(mnemonic, str) or not mnemonic.strip():
                self.add("INSTRUCTION_MNEMONIC_MISSING", path, "Missing mnemonic")
            elif prefix and isinstance(record_id, str) and record_id.startswith(prefix):
                suffix = re.sub(r"[^a-z0-9]", "", record_id[len(prefix):].lower())
                if group == "siemens_s7_1200" and suffix.startswith("stmt"):
                    suffix = suffix[4:]
                expected = re.sub(r"[^a-z0-9]", "", mnemonic_key(mnemonic, group).lower())
                if not (suffix.startswith(expected) or expected.startswith(suffix)):
                    self.add(
                        "INSTRUCTION_MNEMONIC_ID_MISMATCH",
                        path,
                        f"mnemonic={mnemonic!r}, id suffix={record_id[len(prefix):]!r}",
                    )

            languages = record.get("languages")
            if not isinstance(languages, list) or not languages:
                self.add("INSTRUCTION_LANGUAGES_INVALID", path, "languages must be a nonempty list")
            else:
                for language in languages:
                    if language not in VALID_LANGUAGES:
                        self.add("INSTRUCTION_LANGUAGE_UNKNOWN", path, f"invalid language: {language!r}")

            operands = record.get("operands")
            if not isinstance(operands, list):
                self.add("INSTRUCTION_OPERANDS_INVALID", path, "operands must be a list")
                continue
            for index, operand in enumerate(operands):
                location = f"operands[{index}]"
                if not isinstance(operand, dict):
                    self.add("OPERAND_INVALID", path, f"{location} must be an object")
                    continue
                if not isinstance(operand.get("name"), str) or not operand["name"].strip():
                    self.add("OPERAND_NAME_MISSING", path, f"{location} missing name")
                role = operand.get("role", operand.get("direction"))
                if not isinstance(role, str) or not role.strip():
                    self.add("OPERAND_ROLE_MISSING", path, f"{location} missing role/direction")
                data_types = operand.get("data_types")
                if not isinstance(data_types, list) or not data_types or any(not isinstance(item, str) or not item.strip() for item in data_types):
                    self.add("OPERAND_DATA_TYPES_INVALID", path, f"{location}.data_types must be a nonempty list of data types")

    @staticmethod
    def region_scope(region: dict[str, Any]) -> set[str] | None:
        text_parts = [str(region.get("name", ""))]
        constraints = region.get("constraints", [])
        if isinstance(constraints, list):
            text_parts.extend(str(item) for item in constraints)
        text = " ".join(text_parts)
        model_values = re.findall(r"(?i)\bModel\s*:\s*([^.;]+)", text)
        parent_values = re.findall(r"\(([^()]*)\)", str(region.get("name", "")))
        scopes: set[str] = set()
        for value in model_values + parent_values:
            cleaned = re.sub(r"(?i)\bCPU\b", "", value)
            candidates = re.split(r"\s*(?:/|,|\bvà\b|\band\b)\s*", cleaned)
            for candidate in candidates:
                token = re.sub(r"[^A-Za-z0-9]+", "", candidate).upper()
                if token and re.search(r"\d", token):
                    scopes.add(token)
        return scopes or None

    @staticmethod
    def overlap_documented(first: dict[str, Any], second: dict[str, Any]) -> bool:
        notes = []
        for region in (first, second):
            notes.append(str(region.get("description", "")))
            notes.extend(str(item) for item in region.get("constraints", []) if isinstance(item, str))
        text = " ".join(notes).lower()
        return any(term in text for term in ("overlap", "alias", "chồng lấn", "trùng vùng", "dùng chung", "shared range"))

    def check_memory_maps(self) -> None:
        folder = self.root / "20_structured/memory_maps"
        for path in sorted(folder.glob("*.json")) if folder.exists() else []:
            try:
                data = read_json(path)
            except (OSError, ValueError):
                continue
            if not isinstance(data, dict):
                continue
            map_id = data.get("id")
            if map_id != path.stem:
                self.add("MEMORY_MAP_ID_MISMATCH", path, f"id={map_id!r}, file stem={path.stem}")
            regions = data.get("regions")
            if not isinstance(regions, list):
                self.add("MEMORY_REGIONS_INVALID", path, "regions must be a list")
                continue
            valid_regions: list[dict[str, Any]] = []
            for index, region in enumerate(regions):
                if not isinstance(region, dict):
                    self.add("MEMORY_REGION_INVALID", path, f"regions[{index}] must be an object")
                    continue
                start, end = region.get("start"), region.get("end")
                if not integer(start) or not integer(end):
                    self.add("MEMORY_RANGE_INVALID", path, f"regions[{index}] start/end must be integers")
                    continue
                if start > end:
                    self.add("MEMORY_RANGE_REVERSED", path, f"{region.get('name', index)} start={start} > end={end}")
                radix = region.get("radix")
                if not integer(radix) or radix not in VALID_RADIX:
                    self.add("MEMORY_RADIX_INVALID", path, f"{region.get('name', index)} radix={radix!r}, valid values {sorted(VALID_RADIX)}")
                if not isinstance(region.get("prefix"), str) or not region["prefix"].strip():
                    self.add("MEMORY_PREFIX_MISSING", path, f"regions[{index}] missing prefix")
                if start <= end:
                    valid_regions.append(region)

            for index, first in enumerate(valid_regions):
                for second in valid_regions[index + 1:]:
                    first_area = str(first.get("area", first.get("prefix", ""))).upper()
                    second_area = str(second.get("area", second.get("prefix", ""))).upper()
                    if first_area != second_area:
                        continue
                    first_scope = self.region_scope(first)
                    second_scope = self.region_scope(second)
                    if first_scope is not None and second_scope is not None and first_scope.isdisjoint(second_scope):
                        continue
                    if max(first["start"], second["start"]) > min(first["end"], second["end"]):
                        continue
                    if self.overlap_documented(first, second):
                        continue
                    contained = (
                        (first["start"] <= second["start"] and first["end"] >= second["end"])
                        or (second["start"] <= first["start"] and second["end"] >= first["end"])
                    )
                    code = "MEMORY_OVERLAP_REVIEW" if contained else "MEMORY_OVERLAP"
                    severity = "warning" if contained else "error"
                    self.add(
                        code,
                        path,
                        f"{first.get('name')} [{first['start']},{first['end']}] and "
                        f"{second.get('name')} [{second['start']},{second['end']}] in the same area/model",
                        severity,
                    )

    def check_templates(self) -> None:
        folder = self.root / "30_templates"
        template_dirs: dict[str, Path] = {}
        if folder.exists():
            for group in folder.iterdir():
                if not group.is_dir() or group.name == "00_conformance":
                    continue
                for candidate in group.iterdir():
                    if candidate.is_dir() and any(item.is_file() for item in candidate.iterdir()):
                        template_dirs[candidate.name] = candidate
        required = {
            "program.ladder.json": "Ladder-IR",
            "program.st": "ST",
            "program.plcopen.xml": "PLCopen XML",
            "siemens_lad.md": "Siemens",
            "testcases.json": "testcases.json",
            "README.md": "README",
        }
        for name, path in sorted(template_dirs.items()):
            for filename, label in required.items():
                if not (path / filename).is_file():
                    self.add("TEMPLATE_ARTIFACT_MISSING", path, f"{name} missing {label} ({filename})")
            if not list(path.glob("program.*.il")):
                self.add("TEMPLATE_ARTIFACT_MISSING", path, f"{name} missing IL (program.*.il)")
        self.stats["template_folders"] = len(template_dirs)

    def check_sync(self) -> None:
        instruction_folder = self.root / "20_structured/instructions"
        instruction_files = {
            path.relative_to(self.root).as_posix()
            for path in instruction_folder.rglob("*.json")
            if path.name != "aliases_en.json"
        }
        csv_path = self.root / "tracking/instructions_done.csv"
        try:
            rows = read_csv(csv_path)
        except (OSError, csv.Error) as error:
            self.add("INSTRUCTIONS_CSV_READ_ERROR", csv_path, str(error))
            rows = []
        csv_paths: set[str] = set()
        for index, row in enumerate(rows, start=2):
            value = (row.get("json_path") or "").replace("\\", "/").strip()
            if not value:
                self.add("INSTRUCTIONS_CSV_PATH_MISSING", csv_path, f"line {index} missing json_path")
                continue
            if value in csv_paths:
                self.add("INSTRUCTIONS_CSV_DUPLICATE_PATH", csv_path, f"line {index} duplicate json_path {value}")
            csv_paths.add(value)
            if not (self.root / value).is_file():
                self.add("INSTRUCTIONS_JSON_MISSING", csv_path, f"line {index} cannot find {value}")
            doc_id = (row.get("source_doc_id") or "").strip()
            pages_text = (row.get("source_pages") or "").strip()
            if doc_id:
                page_list = page_numbers_from_list(pages_text)
                self.check_source_ref(
                    {"doc_id": doc_id, "pages": page_list},
                    relpath(csv_path, self.root),
                    f"line {index}",
                )
        for path in sorted(instruction_files - csv_paths):
            self.add("INSTRUCTION_JSON_UNTRACKED", path, "Instruction JSON is not listed in instructions_done.csv")
        for path in sorted(csv_paths - instruction_files):
            self.add("INSTRUCTIONS_CSV_EXTRA_PATH", csv_path, f"CSV refers to a file outside the instruction set: {path}")
        self.stats["instructions_done_rows"] = len(rows)
        self.stats["instruction_json_files"] = len(instruction_files)

        template_folder = self.root / "30_templates"
        template_dirs = {
            path.name: path
            for path in template_folder.glob("*/*")
            if path.is_dir() and any(item.is_file() for item in path.iterdir())
        } if template_folder.exists() else {}
        template_csv = self.root / "tracking/templates_done.csv"
        try:
            template_rows = read_csv(template_csv)
        except (OSError, csv.Error) as error:
            self.add("TEMPLATES_CSV_READ_ERROR", template_csv, str(error))
            template_rows = []
        names: set[str] = set()
        for index, row in enumerate(template_rows, start=2):
            name = (row.get("name") or "").strip()
            if not name:
                self.add("TEMPLATE_CSV_NAME_MISSING", template_csv, f"line {index} missing name")
                continue
            if name in names:
                self.add("TEMPLATE_CSV_DUPLICATE_NAME", template_csv, f"line {index} duplicate name {name}")
            names.add(name)
            path = template_dirs.get(name)
            if path is None:
                self.add("TEMPLATE_FOLDER_MISSING", template_csv, f"line {index} cannot find template directory {name}")
                continue
            expected_category = path.parent.name
            category = (row.get("category") or "").strip()
            if expected_category == "00_conformance":
                expected_category = "G04_conformance"
            if category and category != expected_category:
                self.add("TEMPLATE_CATEGORY_MISMATCH", template_csv, f"line {index} {name}: category={category}, directory={expected_category}")
            verified = (row.get("verified") or "").strip()
            if verified not in VALID_VERIFICATION:
                self.add("VERIFICATION_LEVEL_INVALID", template_csv, f"line {index} {name}: verified={verified!r}")
            for field in ("st", "ladder_ir", "mitsubishi", "siemens", "codesys"):
                relative = (row.get(field) or "").replace("\\", "/").strip()
                if relative and not (self.root / relative).is_file():
                    self.add("TEMPLATE_CSV_ARTIFACT_MISSING", template_csv, f"line {index} {name}: {field} refers to {relative}")
        for name, path in list(template_dirs.items()):
            if path.parent.name == "00_conformance" and name not in names:
                del template_dirs[name]
        for name in sorted(set(template_dirs) - names):
            self.add("TEMPLATE_FOLDER_UNTRACKED", template_dirs[name], f"Template {name} is not listed in templates_done.csv")
        for name in sorted(names - set(template_dirs)):
            self.add("TEMPLATE_CSV_EXTRA_NAME", template_csv, f"CSV lists a nonexistent template: {name}")
        if len(template_dirs) != len(template_rows):
            self.add(
                "TEMPLATE_COUNT_MISMATCH",
                template_csv,
                f"template directories={len(template_dirs)}, CSV rows={len(template_rows)}",
            )
        self.stats["templates_done_rows"] = len(template_rows)

    def check_verification(self) -> None:
        for path, record, _group in self.instruction_records:
            verification = record.get("verification")
            if not isinstance(verification, dict) or verification.get("status") not in VALID_VERIFICATION:
                value = verification.get("status") if isinstance(verification, dict) else None
                self.add("VERIFICATION_LEVEL_INVALID", path, f"verification.status={value!r}")

        for csv_name in ("tracking/instructions_done.csv", "tracking/templates_done.csv"):
            path = self.root / csv_name
            try:
                rows = read_csv(path)
            except (OSError, csv.Error):
                continue
            for index, row in enumerate(rows, start=2):
                value = (row.get("verified") or "").strip()
                if value not in VALID_VERIFICATION:
                    self.add("VERIFICATION_LEVEL_INVALID", path, f"line {index} verified={value!r}")

    def run(self) -> dict[str, Any]:
        if "source_trace" in self.selected:
            self.check_source_trace()
        else:
            self.load_registry()
            self.load_structured_records()
        if "duplicates" in self.selected:
            self.check_duplicates()
        if "instruction_schema" in self.selected:
            self.check_instruction_schema()
        if "memory_maps" in self.selected:
            self.check_memory_maps()
        if "templates" in self.selected:
            self.check_templates()
        if "sync" in self.selected:
            self.check_sync()
        if "verification" in self.selected:
            self.check_verification()
        counts = Counter(finding["code"] for finding in self.findings)
        severities = Counter(finding["severity"] for finding in self.findings)
        grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
        for finding in self.findings:
            if len(grouped[finding["code"]]) < 20:
                grouped[finding["code"]].append(finding)
        return {
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "root": str(self.root),
            "checks": sorted(self.selected),
            "stats": dict(self.stats),
            "summary": {
                "findings": len(self.findings),
                "errors": severities["error"],
                "warnings": severities["warning"],
                "codes": len(counts),
            },
            "by_code": {
                code: {"count": counts[code], "examples": grouped[code]}
                for code in sorted(counts)
            },
        }


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# PLC_LIBRARY integrity report",
        "",
        f"- Generated UTC: {report['generated_at_utc']}",
        f"- Checks: {', '.join(report['checks'])}",
        f"- Findings: {summary['findings']} (errors {summary['errors']}, warnings {summary['warnings']})",
        "",
        "## Measured repository counts",
        "",
    ]
    for key, value in sorted(report["stats"].items()):
        lines.append(f"- {key}: {value}")
    lines.extend(["", "## Findings by code", ""])
    if not report["by_code"]:
        lines.append("No findings.")
    for code, entry in report["by_code"].items():
        lines.extend(["", f"### {code} ({entry['count']})", ""])
        for finding in entry["examples"]:
            lines.append(f"- [{finding['severity']}] {finding['path']} - {finding['detail']}")
        if entry["count"] > len(entry["examples"]):
            lines.append(f"- ... {entry['count'] - len(entry['examples'])} more findings with the same code.")
    return "\n".join(lines) + "\n"


def write_report(root: Path, report: dict[str, Any]) -> tuple[Path, Path]:
    output = root / "tracking/optimization"
    output.mkdir(parents=True, exist_ok=True)
    json_path = output / "integrity_report.json"
    markdown_path = output / "integrity_report.md"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    markdown_path.write_text(render_markdown(report), encoding="utf-8", newline="\n")
    return json_path, markdown_path


def self_test() -> int:
    with TemporaryDirectory(prefix="plc_library_check_") as temporary:
        root = Path(temporary)
        (root / "tracking").mkdir()
        (root / "10_processed/text/GROUP").mkdir(parents=True)
        (root / "tracking/registry.csv").write_text(
            "doc_id,group,status,pages\nabcdef123456,GROUP,INDEXED,2\n",
            encoding="utf-8",
        )
        (root / "10_processed/text/GROUP/abcdef123456.md").write_text(
            "<!-- page: 1 -->\nfirst page\n<!-- page: 2 -->\nsecond page\n",
            encoding="utf-8",
        )
        (root / "10_processed/text/GROUP/abcdef123456.json").write_text(
            '{"doc_id":"abcdef123456","pages":2}',
            encoding="utf-8",
        )
        checker = Checker(root)
        checker.load_registry()
        checker.check_source_ref(
            {"doc_id": "abcdef123456", "pages": [1, 2]},
            "fixture.json",
            "$.source",
        )
        assert not checker.findings, checker.findings
        checker.check_source_ref(
            {"doc_id": "abcdef123456", "page_start": 1, "page_end": 3},
            "fixture.json",
            "$.bad_source",
        )
        assert any(item["code"] == "SOURCE_PAGE_OUT_OF_RANGE" for item in checker.findings)
        checker.check_source_ref(
            {"doc_id": "abcdef123456", "pages": []},
            "fixture.json",
            "$.missing_pages",
        )
        assert any(item["code"] == "SOURCE_PAGE_MISSING" for item in checker.findings)
        assert markdown_page_numbers("source abcdef123456 tr.19–20, 22") == [19, 20, 22]
        assert markdown_page_numbers("source abcdef123456 tr.~1017–1064") == list(range(1017, 1065))
        assert markdown_page_numbers("source abcdef123456 PDF 90-103, 185-204") == [90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204]
        eval_checker = Checker(root)
        eval_checker.load_registry()
        eval_checker.check_source_ref(
            {"doc_id": "abcdef123456", "$page_any": [1, 2]},
            "50_eval/bench.json",
            "$.results[0]",
        )
        assert not eval_checker.findings, eval_checker.findings
        eval_checker.check_source_ref(
            {"doc_id": "abcdef123456"},
            "50_eval/bench.json",
            "$.results[1]",
        )
        assert any(
            item["code"] == "SOURCE_PAGE_OPTIONAL" and item["severity"] == "warning"
            for item in eval_checker.findings
        ), eval_checker.findings
        eval_checker.check_source_ref(
            {"doc_id": "invalid"},
            "50_eval/bench.json",
            "$.results[2]",
        )
        assert any(item["code"] == "SOURCE_DOC_ID_INVALID" for item in eval_checker.findings), eval_checker.findings
        assert mnemonic_key("@+B", "omron_cp1e") == "addbup"
        assert mnemonic_key("@--B", "omron_cp1e") == "decbup"
        assert mnemonic_key("F21 D+", "panasonic_fp0r") == "f21_add"
        assert mnemonic_key("DF/", "panasonic_fp0r") == "df_fall"
        assert mnemonic_key("CASE", "siemens_s7_1200") == "case"
    print("PASS check_library self-test")
    return 0


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--json", action="store_true", help="Print JSON report to stdout")
    parser.add_argument("--only", choices=CHECK_NAMES, help="Run only one check group")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    selected = {args.only} if args.only else set(CHECK_NAMES)
    checker = Checker(ROOT, selected)
    report = checker.run()
    json_path, markdown_path = write_report(ROOT, report)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        summary = report["summary"]
        print(
            f"Integrity checks: {summary['findings']} findings, "
            f"{summary['errors']} errors, {summary['warnings']} warnings"
        )
        for code, entry in report["by_code"].items():
            print(f"{code}: {entry['count']}")
        print(f"JSON: {relpath(json_path, ROOT)}")
        print(f"Markdown: {relpath(markdown_path, ROOT)}")
    return 1 if report["summary"]["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

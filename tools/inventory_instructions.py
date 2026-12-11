#!/usr/bin/env python3
"""Inventory agent-facing Markdown and report instruction classification."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "tracking" / "optimization"
INVENTORY_JSON = OUTPUT_DIR / "inventory.json"
INVENTORY_MD = OUTPUT_DIR / "inventory.md"
DRAFT_DIR = OUTPUT_DIR / "drafts"
CLASSES = ("redundant", "enforceable", "domain", "judgment", "historical")


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def unique_paths(paths: Iterable[Path]) -> list[Path]:
    return sorted({path for path in paths if path.is_file()}, key=lambda p: relative(p).casefold())


def inventory_paths() -> tuple[list[Path], list[str]]:
    found: list[Path] = []
    expected = ["CLAUDE.md", "GOAL_MAP.md", ".mcp.json", "40_rules/rules.json", "tracking/SESSION_LOG.md", "tracking/proposals/README.md"]

    for name in expected:
        path = ROOT / name
        if path.is_file():
            found.append(path)

    skill_root = ROOT / ".claude" / "skills"
    if skill_root.exists():
        found.extend(skill_root.rglob("SKILL.md"))

    rules_root = ROOT / "40_rules"
    if rules_root.exists():
        found.extend(rules_root.glob("*.md"))

    schemas_root = ROOT / "20_structured" / "schemas"
    if schemas_root.exists():
        found.extend(schemas_root.glob("*.md"))

    for root_name in ("20_structured/instructions", "30_templates"):
        group_root = ROOT / root_name
        if group_root.exists():
            found.extend(group_root.glob("*/README.md"))

    structured_root = ROOT / "20_structured"
    if structured_root.exists():
        found.extend(path for path in structured_root.rglob("S??_*.md") if re.fullmatch(r"S.._.+\.md", path.name, re.IGNORECASE))

    tracking_root = ROOT / "tracking"
    if tracking_root.exists():
        found.extend(tracking_root.glob("*README*.md"))

    missing = [name for name in expected if not (ROOT / name).is_file()]
    return unique_paths(found), missing


def file_metrics(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    return {
        "file": relative(path),
        "bytes": path.stat().st_size,
        "lines": len(lines),
        "characters": len(text),
        "estimated_tokens_chars_div_4": round(len(text) / 4, 1),
        "headings": sum(bool(re.match(r"^\s{0,3}#{1,6}\s+", line)) for line in lines),
    }


def normalize_whitespace(value: str) -> str:
    return " ".join(value.split())


def duplicate_fragments(paths: list[Path]) -> list[dict]:
    occurrences: dict[str, set[str]] = defaultdict(set)
    for path in paths:
        text = path.read_text(encoding="utf-8")
        fragments: set[str] = set()
        for line in text.splitlines():
            fragments.add(normalize_whitespace(line))
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                fragments.add(normalize_whitespace(sentence))
        for fragment in fragments:
            if len(fragment) >= 60:
                occurrences[fragment].add(relative(path))

    duplicates = [
        {"fragment": fragment, "file_count": len(files), "files": sorted(files)}
        for fragment, files in occurrences.items()
        if len(files) >= 2
    ]
    return sorted(duplicates, key=lambda item: (-item["file_count"], -len(item["fragment"]), item["fragment"]))


def static_usage(paths: list[Path]) -> dict[str, int]:
    sources: list[Path] = []
    for name in ("CLAUDE.md", "GOAL_MAP.md"):
        path = ROOT / name
        if path.is_file() and name == "CLAUDE.md":
            sources.append(path)
    skill_root = ROOT / ".claude" / "skills"
    if skill_root.exists():
        sources.extend(skill_root.rglob("SKILL.md"))
    tools_root = ROOT / "tools"
    if tools_root.exists():
        sources.extend(tools_root.glob("*.py"))

    corpus = "\n".join(path.read_text(encoding="utf-8") for path in unique_paths(sources)).replace("\\", "/").casefold()
    counts: dict[str, int] = {}
    for path in paths:
        needle = relative(path).replace("\\", "/").casefold()
        counts[needle] = len(re.findall(re.escape(needle), corpus))
    return counts


def markdown_blocks(text: str) -> list[dict]:
    lines = text.splitlines()
    blocks: list[dict] = []
    headings: list[tuple[int, str]] = []
    index = 0

    def add(kind: str, start: int, end: int, content: list[str]) -> None:
        value = "\n".join(content).strip()
        if value:
            blocks.append({
                "kind": kind,
                "line_start": start,
                "line_end": end,
                "section": " / ".join(label for _, label in headings) or "(root)",
                "text": value,
            })

    while index < len(lines):
        line = lines[index]
        number = index + 1
        if not line.strip():
            index += 1
            continue

        heading_match = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            headings = [(depth, label) for depth, label in headings if depth < level]
            headings.append((level, title))
            add("heading", number, number, [line])
            index += 1
            continue

        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            fence = line.lstrip()[:3]
            collected = [line]
            index += 1
            while index < len(lines):
                collected.append(lines[index])
                if lines[index].lstrip().startswith(fence):
                    index += 1
                    break
                index += 1
            add("code", number, index, collected)
            continue

        if line.lstrip().startswith("|"):
            add("table_row", number, number, [line])
            index += 1
            continue

        if re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", line):
            collected = [line]
            index += 1
            while index < len(lines):
                current = lines[index]
                if not current.strip() or re.match(r"^\s{0,3}#{1,6}\s+", current) or current.lstrip().startswith("|"):
                    break
                if re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", current):
                    break
                collected.append(current)
                index += 1
            add("list_item", number, index, collected)
            continue

        collected = [line]
        index += 1
        while index < len(lines):
            current = lines[index]
            if not current.strip() or re.match(r"^\s{0,3}#{1,6}\s+", current) or current.lstrip().startswith("|") or current.lstrip().startswith(("```", "~~~")):
                break
            if re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", current):
                break
            collected.append(current)
            index += 1
        add("paragraph", number, index, collected)

    return blocks


DOMAIN_PATTERN = re.compile(
    r"\b(?:FX[1235](?:U|S|N|NC)?|S7[- ]?(?:1200|1500|200)|VC1S?|VC[235]|CP1[HE]?|FP0R|DL405|"
    r"CODESYS|PLCopen|IEC\s*61131|PID_Compact|PID_3Step|PID_Temp|MC_Power|DRVA|DRVI|DSZR|ZRN|PLSV|"
    r"TON|CTU|ZCP|SQT|DMUL|FROM|DFROM|DTO|WSFR|DSUM|RSQT|FNC88|ADPRW|MB_MASTER|MB_CLIENT|MB_SERVER|"
    r"USS_CTRL|MODRW|SM8[0125]|M8028|D7000|M7000|I0\.0|IW64|MD20|DB\d+\.DBX|VB\d+|R10F|W5\.03|"
    r"X/Y|bát phân|byte_bit|ErrorBits|REAL|DINT|INT|Ladder-IR|retentive|latch|PLCopen Motion|Modbus|VFD)\b",
    re.IGNORECASE,
)
DOMAIN_FACT_PATTERN = re.compile(
    r"(?:\b(?:X/Y|I0\.0|IW\d+|MD\d+|DB\d+\.DBX|VB\d+|VW\d+|VD\d+|AIW\d+|"
    r"W\d+\.\d+|R\d+[A-F]|CIO\s*\d+\.\d+|D\d{2,}|M\d{2,}|T\d+|SM\d+|"
    r"FROM|DFROM|DTO|TO|DRVA|DRVI|DSZR|ZRN|PLSV|TON|CTU|ZCP|SQT|DMUL|WSFR|DSUM|RSQT|"
    r"ADPRW|MB_MASTER|MB_CLIENT|MB_SERVER|USS_CTRL|MODRW|PID_Compact|PID_3Step|PID_Temp)\b|"
    r"bát phân|octal|byte.bit|byte addressing|time base|cơ sở\s*\d+\s*ms|\d+\s*ms|"
    r"REAL\s*(?:→|->)\s*(?:INT|DINT)|truncate toward zero|cắt về 0|mẫu số 0|"
    r"không dùng REAL|chỉ dùng cho VC[235]|giữ đến Done|ít nhất 1 scan|interlock cứng)",
    re.IGNORECASE,
)
ENFORCEABLE_PATTERN = re.compile(
    r"(?:python\s+tools/|powershell\s+(?:-File|-ExecutionPolicy)|--self-test|validator|validate|"
    r"evaluate_|status\.py|ingest\.py|extract\.py|registry\.csv|XSD|schema|checklist|harness|PASS\b)",
    re.IGNORECASE,
)
JUDGMENT_PATTERN = re.compile(
    r"(?:chỉ khi|không đoán|không suy|giả định|quyết định|người dùng|cân nhắc|đánh đổi|"
    r"không dựng|không tự ghi|cần kiểm trên PLC|chỉ dùng|phải giải thích|giới hạn)",
    re.IGNORECASE,
)
HISTORICAL_PATTERN = re.compile(r"\b(?:S\d{2}[a-z]?|GĐ\s*\d|20\d{2}-\d{2}-\d{2})\b", re.IGNORECASE)
HISTORICAL_TEXT_PATTERN = re.compile(
    r"(?:đã hoàn thành|hoàn tất|đã xong|kết quả S\d+|phiên trước|gói tiếp|tiếp theo|"
    r"snapshot|tại thời điểm|review ở|validator PASS|\b\d+\s+(?:mẫu|lệnh|bản ghi|luồng|phiên)\b)",
    re.IGNORECASE,
)


def redundant_evidence(source: str, section: str, text: str) -> str | None:
    lower = f"{section}\n{text}".casefold()
    if "registry" in lower:
        return "Dữ liệu tài liệu nằm trong `tracking/registry.csv`; trạng thái được kiểm bằng `tools/status.py`."
    if "checklist" in lower or "instructions_done" in lower or "templates_done" in lower:
        return "Tiến độ bản ghi/mẫu nằm trong `tracking/instructions_done.csv` và `tracking/templates_done.csv`."
    if "rules" in lower and ("quy tắc" in lower or "rule" in lower):
        return "Quy tắc máy đọc nằm trong `40_rules/rules.json` và các file `40_rules/*.md`."
    if "schema" in lower or "ladder-ir" in lower:
        return "Cấu trúc dữ liệu được định nghĩa trong `20_structured/schemas/` và kiểm bằng `tools/validate_knowledge.py` hoặc `tools/ladder_ir.py`."
    if "template" in lower or "mẫu code" in lower:
        return "Mẫu và metadata hiện có trong `30_templates/*/`; danh sách hoàn thành nằm trong `tracking/templates_done.csv`."
    if "cấu trúc" in lower or "thư mục" in lower:
        return "Cây thư mục thực tế của repo là nguồn chuẩn cho các đường dẫn; các script pipeline nằm trong `tools/`."
    return None


def classify_block(source: str, block: dict) -> tuple[str, str]:
    text = block["text"]
    section = block["section"]
    combined = f"{section}\n{text}"
    lower_source = source.casefold()

    if block["kind"] == "heading" and HISTORICAL_PATTERN.search(text):
        return "historical", "Tiêu đề phiên/giai đoạn; nội dung tiến độ được rút gọn trong DEVELOPMENT.md."

    if DOMAIN_PATTERN.search(text) and DOMAIN_FACT_PATTERN.search(text):
        return "domain", "Có ràng buộc, địa chỉ, mnemonic hoặc ngữ nghĩa PLC cụ thể; giữ trong `CLAUDE_domain.md`."

    if HISTORICAL_PATTERN.search(combined) or HISTORICAL_TEXT_PATTERN.search(text):
        return "historical", "Ghi nhận phiên, tiến độ, số lượng hoặc kết quả tại thời điểm lịch sử; chuyển gọn sang DEVELOPMENT.md."

    if ENFORCEABLE_PATTERN.search(text):
        command = re.search(r"(?:python\s+tools/[^\s`]+|powershell\s+[^`\n]+|`[^`]*(?:validate|evaluate|status|ingest)[^`]*`)", text, re.IGNORECASE)
        if command:
            command_text = command.group(0).strip("`")
            tool_match = re.search(r"tools/[A-Za-z0-9_.-]+", command_text)
            if tool_match and (ROOT / tool_match.group(0)).is_file():
                return "enforceable", f"Validator/công cụ đã có tại `{tool_match.group(0)}`; lệnh kiểm tra được nêu trong block."
            return "enforceable", f"Lệnh kiểm tra được nêu là `{command_text}`; xác nhận script/harness trước khi chạy."
        return "enforceable", "Có thể chuyển thành validator/schema/test; cần ghi rõ lệnh kiểm tra trong DEVELOPMENT.md."

    redundant = redundant_evidence(source, section, text)
    if redundant and ("registry" in lower_source or "goal_map.md" in lower_source or "cấu trúc" in section.casefold()):
        return "redundant", redundant

    if JUDGMENT_PATTERN.search(text):
        return "judgment", "Quyết định kỹ thuật hoặc điều kiện cần phán đoán/người duyệt; giữ lý do và điều kiện áp dụng."

    if "skill.md" in lower_source:
        return "judgment", "Quy tắc chọn ngữ cảnh, xử lý thiếu dữ liệu và trình bày kết quả cần agent áp dụng theo yêu cầu."

    if redundant:
        return "redundant", redundant

    if "goal_map.md" in lower_source:
        return "judgment", "Nguyên tắc tổ chức công việc và lựa chọn phạm vi; giữ phần còn hiệu lực trong DEVELOPMENT.md."

    return "historical", "Ghi chú bối cảnh/phát triển; chuyển vào DEVELOPMENT.md nếu còn giá trị vận hành."


def classify_sources() -> tuple[list[dict], Counter]:
    sources = [ROOT / "CLAUDE.md", ROOT / "GOAL_MAP.md"]
    skill_root = ROOT / ".claude" / "skills"
    if skill_root.exists():
        sources.extend(skill_root.rglob("SKILL.md"))
    items: list[dict] = []
    counts: Counter = Counter()
    for path in sources:
        source = relative(path)
        for block in markdown_blocks(path.read_text(encoding="utf-8")):
            category, evidence = classify_block(source, block)
            counts[category] += 1
            items.append({
                "file": source,
                "section": block["section"],
                "kind": block["kind"],
                "class": category,
                "evidence": evidence,
                "bytes": len(block["text"].encode("utf-8")),
                "line_start": block["line_start"],
                "line_end": block["line_end"],
                "text": block["text"],
            })
    return items, counts


FILENAME_PATTERN = re.compile(r"(?<![\w.-])[\w.-]+\.(?:md|json|py|csv|ps1|pdf|xml|txt|yaml|yml|toml|log|db|zip)(?![\w.-])", re.IGNORECASE)
DOC_ID_PATTERN = re.compile(r"(?<![0-9a-f])[0-9a-f]{12}(?![0-9a-f])", re.IGNORECASE)
ADDRESS_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])(?:DB\d+\.DBX\d+\.\d+|I\d+\.\d+(?::P)?|Q\d+\.\d+|"
    r"IW\d+|QW\d+|MD\d+|MW\d+|VB\d+|VW\d+|VD\d+|AIW\d+|"
    r"CIO\s*\d+\.\d+|W\d+\.\d+|R\d+[A-F]|(?:X|Y|M|D|T|C|H)\d{1,5}(?:\.\d+)?)(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
MNEMONIC_PATTERN = re.compile(r"\b(?:[A-Z]{2,}[A-Za-z0-9_]*|[A-Z][A-Z0-9_]{1,})\b")
MNEMONIC_IGNORE = {
    "PLC", "MCP", "CPU", "PDF", "JSON", "XML", "CSV", "README", "CLAUDE", "GOAL", "MAP", "ST", "IL", "IR",
    "DB", "FTS", "ZIP", "NEW", "DUP", "SKIP", "ERROR", "OLD_REV", "INDEXED", "STRUCTURED", "VERIFIED",
    "EXTRACTED", "CLASSIFIED", "OFFICE", "PASS", "FAIL", "TRUE", "FALSE", "AND", "OR", "NOT", "NO", "NC",
    "XSD", "PID", "VFD", "IEC", "GĐ", "S", "T", "A", "B", "C", "D", "E", "I", "Q", "M", "R", "W",
}


def coverage_tokens(text: str) -> dict[str, set[str]]:
    code_spans = re.findall(r"`([^`]+)`", text)
    mnemonic_candidates: set[str] = set()
    for span in code_spans:
        for token in re.split(r"[\s,;(){}\[\]<>:=+→↔]+", span):
            if not token or FILENAME_PATTERN.search(token) or "/" in token or "\\" in token:
                continue
            if MNEMONIC_PATTERN.fullmatch(token) and token.upper() not in MNEMONIC_IGNORE and token.upper() != "ZIP_DELETED":
                if not re.fullmatch(r"S\d{2}[A-Z]?|[A-Z]\d{2,}|CE\d+|L\d+", token, re.IGNORECASE):
                    mnemonic_candidates.add(token)
    for token in ("ST/", "OR↑", "ST=", "X/Y", "MC_*", "Ax*Exec"):
        if token in text:
            mnemonic_candidates.add(token)
    return {
        "doc_ids": {item.casefold() for item in DOC_ID_PATTERN.findall(text)},
        "filenames": {item.casefold() for item in FILENAME_PATTERN.findall(text)},
        "mnemonics": {item.casefold() for item in mnemonic_candidates},
        "addresses": {item.casefold().replace(" ", "") for item in ADDRESS_PATTERN.findall(text) if not re.fullmatch(r"S\d{2}|A\d{2}|C\d{2}|L\d{3}|MD800", item, re.IGNORECASE)},
    }


def coverage_report() -> dict:
    source = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    target_parts = []
    for name in ("tracking/optimization/drafts/DEVELOPMENT.md", "tracking/optimization/drafts/CLAUDE_domain.md"):
        path = ROOT / name
        if path.is_file():
            target_parts.append(path.read_text(encoding="utf-8"))
    source_tokens = coverage_tokens(source)
    target_tokens = coverage_tokens("\n".join(target_parts))
    categories = {}
    for name, values in source_tokens.items():
        missing = sorted(values - target_tokens[name])
        categories[name] = {
            "source_count": len(values),
            "covered_count": len(values) - len(missing),
            "missing_count": len(missing),
            "missing": missing,
        }
    return {"method": "So khớp doc_id, tên file có phần mở rộng, mnemonic trong code span (loại đường dẫn/tên file và mã phiên/eval), cùng địa chỉ PLC theo mẫu thiết bị phổ biến từ CLAUDE.md với DEVELOPMENT.md ∪ CLAUDE_domain.md. Đây là kiểm tra bao phủ identifier, không chứng minh ngữ nghĩa.", "categories": categories, "all_clear": all(item["missing_count"] == 0 for item in categories.values())}


def draft_metrics() -> list[dict]:
    pairs = [
        ("CLAUDE_minimal.md", ["CLAUDE.md"]),
        ("CLAUDE_domain.md", ["CLAUDE.md"]),
        ("DEVELOPMENT.md", ["CLAUDE.md", "GOAL_MAP.md", ".claude/skills/plc-programming/SKILL.md"]),
        ("SKILL_compact.md", [".claude/skills/plc-programming/SKILL.md"]),
    ]
    results = []
    for draft_name, source_names in pairs:
        draft = DRAFT_DIR / draft_name
        if not draft.is_file():
            continue
        draft_text = draft.read_text(encoding="utf-8")
        source_text = "\n".join((ROOT / name).read_text(encoding="utf-8") for name in source_names)
        draft_bytes = draft.stat().st_size
        source_bytes = sum((ROOT / name).stat().st_size for name in source_names)
        draft_chars = len(draft_text)
        source_chars = len(source_text)
        results.append({
            "draft": draft_name,
            "sources": source_names,
            "draft_bytes": draft_bytes,
            "source_bytes": source_bytes,
            "draft_chars": draft_chars,
            "source_chars": source_chars,
            "draft_estimated_tokens_chars_div_4": round(draft_chars / 4, 1),
            "source_estimated_tokens_chars_div_4": round(source_chars / 4, 1),
            "bytes_ratio_percent": round(draft_bytes / source_bytes * 100, 1) if source_bytes else 0,
            "token_ratio_percent": round(draft_chars / source_chars * 100, 1) if source_chars else 0,
        })
    return results


def build_inventory() -> dict:
    paths, missing = inventory_paths()
    metrics = [file_metrics(path) for path in paths]
    usage = static_usage(paths)
    for item in metrics:
        item["static_reference_count"] = usage[item["file"].casefold()]
    blocks, counts = classify_sources()
    return {
        "generated_by": "tools/inventory_instructions.py",
        "token_estimate": "Ước lượng thô = số ký tự Unicode / 4, không phải tokenizer của model.",
        "static_usage_note": "static_reference_count đếm số lần chuỗi đường dẫn tương đối xuất hiện trong CLAUDE.md, .claude/skills/**/SKILL.md và tools/*.py. Đây là tham chiếu tĩnh, không phải telemetry hay số lần agent thực sự đọc file.",
        "files": metrics,
        "missing_expected_files": missing,
        "duplicates": duplicate_fragments(paths),
        "classification": {
            "classes": list(CLASSES),
            "counts": {name: counts.get(name, 0) for name in CLASSES},
            "items": blocks,
        },
        "draft_metrics": draft_metrics(),
        "coverage": coverage_report(),
    }


def render_markdown(data: dict) -> str:
    lines = [
        "# Kiểm kê chỉ dẫn agent – Luồng A",
        "",
        "> Token là ước lượng chars/4, không phải số token thực của model. `static_reference_count` là số tham chiếu đường dẫn trong văn bản/mã nguồn, không phải telemetry.",
        "",
        "## File agent có thể đọc",
        "",
        "| File | Bytes | Dòng | Token ước lượng | Heading | Tham chiếu tĩnh |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for item in data["files"]:
        lines.append(f"| `{item['file']}` | {item['bytes']} | {item['lines']} | {item['estimated_tokens_chars_div_4']} | {item['headings']} | {item['static_reference_count']} |")
    if data["missing_expected_files"]:
        lines.extend(["", "File kỳ vọng chưa tồn tại: " + ", ".join(f"`{name}`" for name in data["missing_expected_files"]) + "."])

    lines.extend(["", "## Phân loại nội dung", "", "| Class | Số block | Ý nghĩa |", "|---|---:|---|"])
    meanings = {
        "redundant": "Đã có trong code, schema, registry hoặc cấu trúc dữ liệu.",
        "enforceable": "Có thể kiểm bằng script, schema, validator hoặc trạng thái máy đọc.",
        "domain": "Tri thức PLC, ràng buộc hãng/model, mnemonic, địa chỉ và ngữ nghĩa.",
        "judgment": "Quyết định kỹ thuật hoặc hướng dẫn cần phán đoán/người duyệt.",
        "historical": "Mốc phiên, tiến độ, kết quả cũ và ghi chú phát triển.",
    }
    for name in CLASSES:
        lines.append(f"| `{name}` | {data['classification']['counts'][name]} | {meanings[name]} |")
    lines.extend(["", "Chi tiết từng block nằm trong `inventory.json`, gồm file, section, loại block, class, evidence, bytes và số dòng."])

    lines.extend(["", "## Đoạn trùng lặp từ 60 ký tự", ""])
    duplicates = data["duplicates"][:30]
    if not duplicates:
        lines.append("Không phát hiện đoạn trùng lặp đủ ngưỡng.")
    else:
        lines.extend(["| Số file | Đoạn chuẩn hóa |", "|---:|---|"])
        for item in duplicates:
            fragment = item["fragment"].replace("|", "\\|")
            if len(fragment) > 220:
                fragment = fragment[:217] + "..."
            lines.append(f"| {item['file_count']} | {fragment} |")
            lines.append("  - File: " + ", ".join(f"`{name}`" for name in item["files"]))

    lines.extend(["", "## So sánh draft với nguồn", "", "| Draft | Nguồn | Bytes draft / nguồn | Token ước lượng draft / nguồn | Tỷ lệ bytes | Tỷ lệ token |", "|---|---|---:|---:|---:|---:|"])
    for item in data["draft_metrics"]:
        source = " + ".join(f"`{name}`" for name in item["sources"])
        lines.append(f"| `{item['draft']}` | {source} | {item['draft_bytes']} / {item['source_bytes']} | {item['draft_estimated_tokens_chars_div_4']} / {item['source_estimated_tokens_chars_div_4']} | {item['bytes_ratio_percent']}% | {item['token_ratio_percent']}% |")

    coverage = data["coverage"]
    lines.extend(["", "## Coverage CLAUDE.md gốc", "", coverage["method"], "", "| Nhóm | Nguồn | Có trong draft | Thiếu |", "|---|---:|---:|---:|"])
    for name, item in coverage["categories"].items():
        lines.append(f"| `{name}` | {item['source_count']} | {item['covered_count']} | {item['missing_count']} |")
    if coverage["all_clear"]:
        lines.append("\nCoverage identifier đạt đủ theo phép so khớp của script.")
    else:
        for name, item in coverage["categories"].items():
            if item["missing"]:
                lines.append(f"\nThiếu `{name}`: " + ", ".join(f"`{value}`" for value in item["missing"]))

    lines.extend([
        "",
        "## Đề xuất",
        "",
        "- Dùng `CLAUDE_minimal.md` làm cấu hình gốc khi cần giảm context. Dùng `CLAUDE_domain.md` khi agent cần sẵn các khác biệt PLC phổ biến.",
        "- Đưa quy trình ingest, validator, Codex và lịch sử sang `DEVELOPMENT.md`. Khi phát triển thư viện, chỉ nạp tài liệu này theo nhu cầu.",
        "- Giữ `SKILL_compact.md` làm bản thay thế ứng viên sau khi đối chiếu với skill gốc. Kiểm thử bằng các câu hỏi/eval hiện có trước khi thay file thật.",
        "- Duy trì trích dẫn `doc_id` + trang và tách biệt vendor/family/model/firmware. Chỉ thêm tri thức sau validator và phê duyệt.",
        "- FTS qua `60_index/library.db` cần Claude chạy trong môi trường có DB. Sandbox Codex không mở được DB, nên khi cần đọc nguồn hãy dùng `10_processed/text/<nhóm>/<doc_id>.md` với marker `<!-- page: N -->`.",
        "",
    ])
    return "\n".join(lines)


def write_reports() -> dict:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = build_inventory()
    INVENTORY_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    INVENTORY_MD.write_text(render_markdown(data), encoding="utf-8", newline="\n")
    return data


def self_test() -> int:
    sample = "# Title\n\n- one item\n  continuation\n\n| a | b |\n|---|---|\n\nParagraph one.\n\n```\nx = 1\n```\n"
    blocks = markdown_blocks(sample)
    kinds = [item["kind"] for item in blocks]
    expected = ["heading", "list_item", "table_row", "table_row", "paragraph", "code"]
    assert kinds == expected, (kinds, expected)
    assert normalize_whitespace("a  b\n c") == "a b c"
    assert len(DOC_ID_PATTERN.findall("source 0123456789ab")) == 1
    assert "I0.0".casefold() in coverage_tokens("Address `I0.0`")["addresses"]
    category, _ = classify_block("CLAUDE.md", {"kind": "list_item", "section": "PLC", "text": "FX3U X/Y bát phân, TON T0"})
    assert category == "domain", category
    category, _ = classify_block("CLAUDE.md", {"kind": "heading", "section": "", "text": "## GĐ 5.5 Veichi VC – S25"})
    assert category == "historical", category
    tokens = coverage_tokens("Source `63b123cc9026`, address `I0.0`, mnemonic `DRVA`, file `tools/status.py`, session `S05`.")
    assert tokens["doc_ids"] == {"63b123cc9026"}
    assert "i0.0" in tokens["addresses"] and "drva" in tokens["mnemonics"]
    assert "s05" not in tokens["addresses"] and "status.py" in tokens["filenames"]
    print("self-test: PASS (markdown blocks, normalization, identifiers, classification)")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run internal tests without writing reports")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    data = write_reports()
    print(f"files={len(data['files'])}")
    print(f"classified_blocks={len(data['classification']['items'])}")
    print("class_counts=" + json.dumps(data["classification"]["counts"], ensure_ascii=False))
    print(f"duplicate_fragments={len(data['duplicates'])}")
    print("coverage=" + json.dumps({name: item["missing_count"] for name, item in data["coverage"]["categories"].items()}, ensure_ascii=False))
    print(f"inventory_json={relative(INVENTORY_JSON)}")
    print(f"inventory_md={relative(INVENTORY_MD)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

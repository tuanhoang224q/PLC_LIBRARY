"""Shared helpers for the PLC library pipeline: paths, registry I/O, hashing.

Registry files (CSV, UTF-8 with BOM so Excel opens them correctly):
  tracking/registry.csv  - one row per document (PDF, DOCX, CHM, ...)
  tracking/packages.csv  - one row per ZIP package (code/projects/archives)
"""
from __future__ import annotations

import csv
import hashlib
import os
import pathlib
import sys
import tempfile
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "00_raw"
INBOX = ROOT / "00_inbox"
ARCHIVES = RAW / "_archives"
TRACKING = ROOT / "tracking"
REGISTRY = TRACKING / "registry.csv"
PACKAGES = TRACKING / "packages.csv"

TESSDATA = ROOT / "tools" / "tessdata"   # OCR language data (eng, osd, vie, chi_sim, jpn)

UNZIP_DIR = "_unzipped"  # created inside each vendor folder

# Files that go through the document pipeline (extract -> classify -> index ...)
DOC_EXTS = {".pdf", ".docx", ".doc", ".chm", ".pptx", ".ppt", ".xlsx", ".xls", ".txt", ".rtf", ".htm", ".html"}
ARCHIVE_EXTS = {".zip"}

# Document lifecycle (see GOAL_MAP.md section 2.2)
STATUS_FLOW = ["NEW", "EXTRACTED", "CLASSIFIED", "INDEXED", "STRUCTURED", "VERIFIED"]
STATUS_TERMINAL = ["DUP", "OLD_REV", "SKIP", "ERROR"]

REGISTRY_FIELDS = [
    "doc_id", "sha256", "path", "group", "ext", "size", "pages", "title", "source",
    "vendor", "family", "doc_type", "lang", "doc_code", "revision", "priority",
    "status", "dup_of", "session", "added_utc", "note",
]
PACKAGE_FIELDS = [
    "pkg_id", "sha256", "path", "group", "size", "extracted_to", "n_files",
    "n_docs", "top_ext", "status", "dup_of", "session", "added_utc", "note",
]

# Keyword -> vendor folder, used to auto-sort files dropped into 00_inbox
GROUP_HINTS = [
    ("01_VEICHI", ["veichi", "vc1-", "vc5-", "vh200", "vh600"]),
    ("02_MITSUBISHI", ["mitsubishi", "melsec", "gx works", "gxworks", "jy99", "ib08", "ib66", "sh08", "bcnp", "fx3", "fx5", "iq-r", "iq-f"]),
    ("03_SIEMENS", ["siemens", "simatic", "s7-1200", "s7-1500", "s7-300", "tia portal", "step7", "logo!"]),
    ("04_OMRON", ["omron", "sysmac", "cx-programmer", "cp1", "nj5", "nx1"]),
    ("05_DELTA", ["delta", "dvp", "ispsoft"]),
    ("06_ROCKWELL", ["rockwell", "allen-bradley", "allen bradley", "logix", "studio5000", "micro800", "1756-"]),
    ("09_PANASONIC", ["panasonic", "fp0", "fp7", "fpwin", "fp-x"]),
    ("12_INOVANCE", ["inovance", "h3u", "h5u", "am600", "autoshop"]),
    ("14_AUTOMATIONDIRECT", ["automationdirect", "productivity", "click plc", "do-more", "directlogic"]),
    ("15_CoDeSys", ["codesys"]),
    ("16_BECKHOFF", ["beckhoff", "twincat"]),
    ("17_PLCOPEN", ["plcopen", "61131"]),
    ("18_COMMUNICATION", ["modbus", "profinet", "ethercat", "cc-link", "canopen", "profibus", "ethernet/ip"]),
    ("19_HMI", ["hmi", "weintek", "easybuilder", "wincc", "gt designer", "proface"]),
    ("20_TEXTBOOKS", ["textbook", "giao trinh", "giaotrinh"]),
    ("22_VIETNAM", ["tieng viet", "vietnam"]),
]
UNSORTED_GROUP = "99_UNSORTED"


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def lp(p: pathlib.Path | str) -> str:
    """Windows extended-length path so deep unzipped paths (>260 chars) still work."""
    s = os.path.abspath(str(p))
    if os.name == "nt" and not s.startswith("\\\\?\\"):
        return "\\\\?\\" + s
    return s


def rel(p: pathlib.Path) -> str:
    """Path relative to project root, with forward slashes (stable registry key)."""
    return pathlib.Path(os.path.abspath(str(p))).relative_to(ROOT).as_posix()


def sha256_file(p: pathlib.Path | str, bufsize: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(lp(p), "rb") as f:
        while chunk := f.read(bufsize):
            h.update(chunk)
    return h.hexdigest()


def guess_group(name: str) -> str:
    n = name.lower()
    for group, keys in GROUP_HINTS:
        if any(k in n for k in keys):
            return group
    return UNSORTED_GROUP


def load_csv(path: pathlib.Path, fields: list[str]) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in fields:
            r.setdefault(k, "")
    return rows


def save_csv(path: pathlib.Path, fields: list[str], rows: list[dict]) -> None:
    """Atomic write: temp file then replace, so an interrupted run never corrupts the registry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def load_registry() -> list[dict]:
    return load_csv(REGISTRY, REGISTRY_FIELDS)


def save_registry(rows: list[dict]) -> None:
    rows.sort(key=lambda r: r["path"].lower())
    save_csv(REGISTRY, REGISTRY_FIELDS, rows)


def load_packages() -> list[dict]:
    return load_csv(PACKAGES, PACKAGE_FIELDS)


def save_packages(rows: list[dict]) -> None:
    rows.sort(key=lambda r: r["path"].lower())
    save_csv(PACKAGES, PACKAGE_FIELDS, rows)


def group_of(relpath: str) -> str:
    parts = relpath.split("/")
    return parts[1] if len(parts) > 2 and parts[0] == "00_raw" else ""


def console_utf8() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

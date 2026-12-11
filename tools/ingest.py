"""Ingest new files into the library. Safe to run any number of times.

    python tools/ingest.py --session S00            # normal run
    python tools/ingest.py --group 03_SIEMENS       # force vendor folder for inbox files
    python tools/ingest.py --dry-run                # report only, change nothing

Steps
  1. 00_inbox/  -> hash every file; already known -> 00_inbox/_duplicates/,
                   new -> 00_raw/<vendor>/ (vendor guessed from filename or --group)
  2. ZIPs in 00_raw -> register in tracking/packages.csv and extract safely to
                   <vendor>/_unzipped/<zip name>/ (nested ZIPs too). ZIPs in
                   00_raw/_archives are backups: registered as ARCHIVE, not extracted.
  3. Documents in 00_raw (PDF, DOCX, ...) not yet in tracking/registry.csv
                   -> added with status NEW (or DUP if same sha256 already registered).
"""
from __future__ import annotations

import argparse
import collections
from functools import lru_cache
import os
import pathlib
import shutil
import sys
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import (  # noqa: E402
    ARCHIVES, DOC_EXTS, INBOX, RAW, ROOT, UNZIP_DIR, group_of,
    guess_group, load_packages, load_registry, lp, now_utc, rel, save_packages,
    save_registry, sha256_file,
)

# Inside code packages only real manuals are documents; README/.txt/.htm stay part of the package.
PKG_DOC_EXTS = {".pdf", ".docx", ".doc", ".chm", ".pptx", ".ppt"}
MAX_ZIP_DEPTH = 3


def walk_files(base: pathlib.Path):
    """os.walk using extended-length paths; yields normal pathlib paths."""
    prefix = lp(ROOT)[: -len(str(ROOT))] if lp(ROOT) != str(ROOT) else ""
    for dirpath, _dirs, files in os.walk(lp(base)):
        d = dirpath[len(prefix):] if prefix and dirpath.startswith(prefix) else dirpath
        for name in files:
            yield pathlib.Path(d) / name


@lru_cache(maxsize=1)
def registered_package_dirs() -> frozenset[pathlib.Path]:
    """Include extracted packages moved out of _unzipped, even if ZIP was deleted."""
    return frozenset(ROOT / row["extracted_to"] for row in load_packages()
                     if row.get("extracted_to"))


def in_package(p: pathlib.Path) -> bool:
    return UNZIP_DIR in p.parts or any(parent in registered_package_dirs() for parent in p.parents)


def pdf_pages(p: pathlib.Path) -> tuple[str, str]:
    try:
        import pymupdf
        with pymupdf.open(lp(p)) as d:
            return str(d.page_count), ""
    except Exception as e:  # noqa: BLE001
        return "", f"cannot open: {type(e).__name__}: {e}"[:200]


def unique_dest(dest: pathlib.Path, sha: str) -> pathlib.Path:
    if not os.path.exists(lp(dest)):
        return dest
    return dest.with_name(f"{dest.stem}_{sha[:8]}{dest.suffix}")


# ---------------------------------------------------------------- step 1: inbox
def step_inbox(args, reg, pkgs, report) -> set[str]:
    moved: set[str] = set()
    known = {r["sha256"] for r in reg} | {p["sha256"] for p in pkgs}
    dupdir = INBOX / "_duplicates"
    for p in list(walk_files(INBOX)):
        if dupdir in p.parents or p.name.startswith("."):
            continue
        sha = sha256_file(p)
        if sha in known:
            report["inbox_duplicate"].append(p.name)
            if not args.dry_run:
                dupdir.mkdir(exist_ok=True)
                shutil.move(lp(p), lp(unique_dest(dupdir / p.name, sha)))
            continue
        group = args.group or guess_group(p.name)
        dest = unique_dest(RAW / group / p.name, sha)
        report["inbox_new"].append(f"{p.name} -> {group}")
        known.add(sha)
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(lp(p), lp(dest))
            moved.add(rel(dest))
    return moved


# ---------------------------------------------------------------- step 2: zips
def safe_extract(zpath: pathlib.Path, dest: pathlib.Path) -> tuple[int, int, str]:
    n_files = n_docs = 0
    exts = collections.Counter()
    dest_abs = os.path.abspath(str(dest))
    with zipfile.ZipFile(lp(zpath)) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            name = info.filename.replace("\\", "/")
            target = os.path.abspath(os.path.join(dest_abs, *[s for s in name.split("/") if s not in ("", ".")]))
            if not target.startswith(dest_abs + os.sep):  # zip-slip guard
                continue
            os.makedirs(lp(os.path.dirname(target)), exist_ok=True)
            with z.open(info) as src, open(lp(target), "wb") as out:
                shutil.copyfileobj(src, out)
            n_files += 1
            ext = pathlib.Path(name).suffix.lower()
            exts[ext or "(none)"] += 1
            if ext in PKG_DOC_EXTS:
                n_docs += 1
    top = " ".join(f"{e}:{c}" for e, c in exts.most_common(6))
    return n_files, n_docs, top


def office_kind(zpath: pathlib.Path) -> str:
    """'pptx' / 'docx' / 'xlsx' when a .zip is really an Office Open XML file, else ''."""
    try:
        with zipfile.ZipFile(lp(zpath)) as z:
            names = z.namelist()
    except Exception:  # noqa: BLE001
        return ""
    if "[Content_Types].xml" not in names:
        return ""
    for prefix, kind in (("ppt/", "pptx"), ("word/", "docx"), ("xl/", "xlsx")):
        if any(n.startswith(prefix) for n in names):
            return kind
    return ""


def step_office_fix(args, reg, pkgs, report) -> None:
    """Packages extracted earlier that are really Office files: remove the exploded folder,
    drop registry rows for files inside it, and mark the package OFFICE (document row is added in step_docs)."""
    for p in pkgs:
        if p["status"] != "EXTRACTED" or not p["extracted_to"]:
            continue
        kind = office_kind(ROOT / p["path"])
        if not kind:
            continue
        report["zip_office"].append(p["path"] + " (sua lai)")
        if args.dry_run:
            continue
        d = p["extracted_to"]
        shutil.rmtree(lp(ROOT / d), ignore_errors=True)
        reg[:] = [r for r in reg if not r["path"].startswith(d + "/")]
        p.update(status="OFFICE", extracted_to="", n_files="", n_docs="", top_ext=kind,
                 note=f"Office .{kind} file saved with .zip extension; registered as document")


def step_zips(args, pkgs, report) -> None:
    by_path = {p["path"]: p for p in pkgs}
    by_sha = {p["sha256"]: p for p in pkgs if p["status"] in ("EXTRACTED", "ARCHIVE")}
    for _round in range(MAX_ZIP_DEPTH):
        found_new = False
        for z in sorted(walk_files(RAW)):
            if z.suffix.lower() != ".zip":
                continue
            key = rel(z)
            if key in by_path:
                continue
            found_new = True
            sha = sha256_file(z)
            row = {
                "pkg_id": sha[:12], "sha256": sha, "path": key, "group": group_of(key),
                "size": str(os.path.getsize(lp(z))), "session": args.session,
                "added_utc": now_utc(),
            }
            kind = office_kind(z)
            if ARCHIVES in z.parents:
                row.update(status="ARCHIVE", note="backup archive of a vendor folder; not extracted")
            elif kind:
                row.update(status="OFFICE", top_ext=kind,
                           note=f"Office .{kind} file saved with .zip extension; registered as document")
            elif sha in by_sha:
                row.update(status="DUP", dup_of=by_sha[sha]["pkg_id"], pkg_id=sha[:12] + "~d")
            else:
                dest = z.parent / UNZIP_DIR / z.stem
                row["extracted_to"] = rel(dest)
                if args.dry_run:
                    row["status"] = "EXTRACTED"
                else:
                    try:
                        n, nd, top = safe_extract(z, dest)
                        row.update(status="EXTRACTED", n_files=str(n), n_docs=str(nd), top_ext=top)
                    except Exception as e:  # noqa: BLE001
                        row.update(status="ERROR", note=f"{type(e).__name__}: {e}"[:200])
            report[f"zip_{row['status'].lower()}"].append(key)
            pkgs.append(row)
            by_path[key] = row
            if row["status"] in ("EXTRACTED", "ARCHIVE"):
                by_sha.setdefault(sha, row)
        if not found_new or args.dry_run:
            break


# ---------------------------------------------------------------- step 3: documents
def step_docs(args, reg, pkgs, moved, report) -> None:
    by_path = {r["path"]: r for r in reg}
    by_sha: dict[str, dict] = {}
    for r in reg:
        if r["status"] not in ("DUP",):
            by_sha.setdefault(r["sha256"], r)
    pkg_by_dir = {p["extracted_to"]: p["pkg_id"] for p in pkgs if p.get("extracted_to")}
    dup_counter = collections.Counter(r["doc_id"].split("~")[0] for r in reg)

    for p in pkgs:   # Office files saved as .zip -> document with their real type
        if p["status"] != "OFFICE" or p["path"] in by_path:
            continue
        sha, ext = p["sha256"], "." + p["top_ext"]
        row = {"sha256": sha, "path": p["path"], "group": p["group"], "ext": ext, "size": p["size"],
               "source": "raw", "session": args.session, "added_utc": now_utc(),
               "note": f"real type {ext} (file name ends .zip)"}
        first = by_sha.get(sha)
        if first:
            dup_counter[sha[:12]] += 1
            row.update(doc_id=f"{sha[:12]}~{dup_counter[sha[:12]]}", status="DUP", dup_of=first["doc_id"])
            report["doc_dup"].append(p["path"])
        else:
            dup_counter[sha[:12]] += 1
            row.update(doc_id=sha[:12], status="NEW")
            by_sha[sha] = row
            report["doc_new"].append(p["path"])
        reg.append(row)
        by_path[p["path"]] = row

    for p in sorted(walk_files(RAW)):
        if ARCHIVES in p.parents:
            continue
        ext = p.suffix.lower()
        if ext not in (PKG_DOC_EXTS if in_package(p) else DOC_EXTS):
            continue
        key = rel(p)
        size = str(os.path.getsize(lp(p)))
        old = by_path.get(key)
        if old and old["size"] == size:
            continue
        sha = sha256_file(p)
        if old:  # same path, content changed -> refresh and restart pipeline
            old.update(sha256=sha, size=size, status="NEW", session=args.session,
                       note=(old["note"] + " | content changed " + now_utc()).strip(" |"))
            report["doc_changed"].append(key)
            continue
        source = "inbox" if key in moved else "raw"
        if in_package(p):
            for d, pid in pkg_by_dir.items():
                if key.startswith(d + "/"):
                    source = f"zip:{pid}"
                    break
        row = {
            "sha256": sha, "path": key, "group": group_of(key), "ext": ext, "size": size,
            "source": source, "session": args.session, "added_utc": now_utc(),
        }
        first = by_sha.get(sha)
        if first:
            dup_counter[sha[:12]] += 1
            row.update(doc_id=f"{sha[:12]}~{dup_counter[sha[:12]]}", status="DUP",
                       dup_of=first["doc_id"], pages=first["pages"])
            report["doc_dup"].append(f"{key}  ==  {first['path']}")
        else:
            row["doc_id"] = sha[:12]
            dup_counter[sha[:12]] += 1
            pages, err = pdf_pages(p) if ext == ".pdf" else ("", "")
            row.update(pages=pages, status="ERROR" if err else "NEW", note=err)
            report["doc_error" if err else "doc_new"].append(key)
            by_sha[sha] = row
        reg.append(row)
        by_path[key] = row


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", default="manual", help="session id written to the registry, e.g. S00")
    ap.add_argument("--group", help="vendor folder for inbox files, e.g. 02_MITSUBISHI")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    INBOX.mkdir(exist_ok=True)
    reg, pkgs = load_registry(), load_packages()
    report: dict[str, list[str]] = collections.defaultdict(list)

    moved = step_inbox(args, reg, pkgs, report)
    step_office_fix(args, reg, pkgs, report)
    step_zips(args, pkgs, report)
    step_docs(args, reg, pkgs, moved, report)

    if not args.dry_run:
        save_packages(pkgs)
        save_registry(reg)

    print("=== INGEST REPORT" + (" (dry run)" if args.dry_run else "") + " ===")
    labels = [
        ("inbox_new", "Inbox: file moi"), ("inbox_duplicate", "Inbox: trung, chuyen vao _duplicates"),
        ("zip_extracted", "ZIP: da giai nen"), ("zip_archive", "ZIP: ban sao luu (khong giai nen)"),
        ("zip_office", "ZIP: thuc ra la file Office (pptx/docx/xlsx)"), ("zip_dup", "ZIP: trung"), ("zip_error", "ZIP: loi"),
        ("doc_new", "Tai lieu: moi (NEW)"), ("doc_dup", "Tai lieu: trung (DUP)"),
        ("doc_changed", "Tai lieu: noi dung thay doi"), ("doc_error", "Tai lieu: loi (ERROR)"),
    ]
    for k, label in labels:
        items = report.get(k, [])
        print(f"{label:45s} {len(items)}")
        if k in ("inbox_new", "inbox_duplicate", "zip_error", "zip_office", "doc_error", "doc_changed", "doc_dup"):
            for it in items[:30]:
                print("    -", it)
            if len(items) > 30:
                print(f"    ... (+{len(items) - 30})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Pipeline tools (moved verbatim from CLAUDE.md)

## Tools
- `tools/plclib.py` – shared helpers (paths, safe registry read/write, sha256, Windows long paths).
- `tools/ingest.py` – takes new files, unpacks ZIPs, registers them, de-duplicates. Safe to re-run; it does not redo finished work.
- `tools/extract.py` – phase 1: PDF → `10_processed/text/<group>/<doc_id>.md` + `.json` (NEW → EXTRACTED). Needs `pymupdf4llm<2` for Markdown extraction. OCR of scanned pages uses Tesseract 5.4+ and the data in `tools/tessdata/` (eng, osd, vie, jpn; chi_sim is kept locally only, not in Git).
- `tools/extract_report.py` – extraction quality report → `tracking/extract_report.csv`. `extract.py` also reads .pptx/.docx (including Office files with a .zip extension – `ingest.py` detects them; the package gets status `OFFICE`).
- `tools/classify.py` – phase 2.1: auto-fills title/vendor/family/doc_type/doc_code/revision/lang, OLD_REV (layer 2), proposes near-duplicates → `tracking/near_dups.csv`; review table → `tracking/classification_review.csv`.
- `tools/apply_review.py` – phase 2.2: priority rules A/B/C + near-duplicate decisions + `tracking/classification_overrides.csv` (manual decisions with reasons) → `CLASSIFIED`. Always run AFTER `classify.py`; to change a classification, add an override row and re-run; do NOT hand-edit the registry.
- `tools/status.py` – overview table + consistency checks; `--brief` prints the session-start digest; `--todo <STEP>` lists files waiting for that step.

## Setup and rebuilding the index after a clone

Create a Python environment and install the core dependencies with `python -m pip install -r requirements.txt`. For `tools/extract.py`, also run `python -m pip install "pymupdf4llm<2"`. OCR needs a separate Tesseract 5.4+ install and the language data kept in `tools/tessdata/`; `pytest` and `tiktoken` are only needed for tests and optional token counting. After cloning all data, rebuild the index with `python tools/index_library.py --session Sxx --rebuild`.

## MCP response shape (S49)
- get_template: default = metadata, ST, `rung_table`; extra files only via `formats`.
- get_instruction: exact mnemonic = compact record (operands, semantics, 1 example per language); `full=true` = raw JSON.
- search_manual: cleaned snippet, fields doc_id, page(s), vendor, family, section, snippet.
- map_address: repeated citations use `sources_from_result`; validate_code: pass counts + failed cases only.

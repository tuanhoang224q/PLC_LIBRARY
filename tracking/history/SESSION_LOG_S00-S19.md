## S00 – 2026-12-06 – Phase 0: Build the foundation
- **Completed**:
  - Created the directory structure `00_raw`, `00_inbox`, `10_processed`, `20_structured`, `30_templates`, `40_rules`, `50_eval`, `60_index`, `tools`, `tracking`.
  - Moved 17 vendor directories into `00_raw/`; moved `02_MITSUBISHI.zip` and `19_HMI.zip` (backups) into `00_raw/_archives/`.
  - Moved `manifest.csv`, `manual_sources.csv`, and `source_catalog.csv` into `tracking/download_logs/`; `failed.csv` was open in another program, so it was only **copied** – the original remains in the root directory.
  - Wrote `tools/plclib.py`, `tools/ingest.py`, `tools/status.py`, and `CLAUDE.md`.
  - Extracted 123 ZIP files (122 + 1 ZIP nested in 15_CoDeSys) → 5.752 files.
- **Registry results**: 765 documents, 45.235 pages → 760 `NEW`, 5 `DUP` (4 duplicate AutomationDirect PDFs across EP-MISC-011 packages, 1 PLCopen OPC UA PDF duplicated from the ZIP copy). 0 errors. 125 ZIP packages (123 `EXTRACTED`, 2 `ARCHIVE`).
- **Checks**: ran ingest a second time → 0 changes; dropped a renamed copy into `00_inbox` → it was correctly identified as a duplicate.
- **Issues**:
  - `01_VEICHI.zip` was already missing from the root directory before the move (not caused by the script). The `01_VEICHI` directory still contains all 19 PDFs, so no data was lost.
  - Empty directories skipped: 05_DELTA, 06_ROCKWELL, 22_VIETNAM.
  - 21_PROJECTS contains 269 PDFs from GitHub repos → requires careful review in Phase 2 (likely priority C).
- **Next session**: Phase 1.1 – write `tools/extract.py` (PDF → page-based Markdown, detect scanned pages), test on 20 files.

## S01 – 2026-12-06 – Phase 1.1: Write extract.py + test on 20 files
- **Completed**:
  - Installed `pymupdf4llm 0.3.4` (version 2.0 on the machine is only an empty package intended for PyMuPDF 2.x; the machine uses PyMuPDF 1.28.2).
  - Wrote `tools/extract.py`: PDF → page-based Markdown (`<!-- page: N -->`), preserve tables as Markdown, save the PDF table of contents (toc) to `.json`.
    - Split long documents into 60-page chunks to run in parallel across multiple CPUs, then merge when all chunks are complete.
    - If Markdown loses >50% of the text on a page → use raw text (fallback). Found that pymupdf4llm returns empty output for pages containing code/XML → fallback recovers them.
    - Clean tables: remove `ColN` headers, remove repeated cells caused by merged cells (keep columns straight), remove empty columns/rows, convert junk tables (timing charts) → one line of text; merge blank lines.
    - Mark scanned pages (little text + images), font-error pages, and language (en/zh/ja/vi). Documents with >50% scanned pages → note `needs_ocr`.
    - Checkpoint registry every 10 files; use `--redo --doc-id` to redo a specific file.
  - Tested 20 varied files (11 groups, 1.688 pages).
- **Results**: 20 files `NEW → EXTRACTED`, 0 errors. 80 seconds with 16 workers (21 pages/s; the first version without chunking took 283 s). 119/1688 pages used fallback, 8 scanned pages, 0 font-error pages. Output was 3,3 MB in `10_processed/text/`.
- **Quality checks**: Omron CP1E (instructions, sample program) and Veichi (IL, operand table, applicable memory areas) read well. Nested tables in PDFs were collapsed into one cell (acceptable for search; Phase 5 will inspect PDF page images when accuracy is needed).
- **Issues / deferred**:
  - Repeated headers/footers on every page (e.g. "2-84 CP1E CPU Unit Instructions Reference Manual(W483)") → remove when chunking in Phase 3.
  - Tesseract OCR was not installed on the machine → Phase 1.2 will count `needs_ocr` files and then decide.
  - Language detection only distinguishes en/zh/ja/vi (Panasonic documents in German/Spanish → en).
- **Next session**: Phase 1.2 – process all 740 remaining NEW files (~43.500 pages, estimated 30–40 minutes):
  `python tools/extract.py --session S02 --workers 20`, sau đó thống kê lỗi / needs_ocr / fallback.

## S01b – 2026-12-06 – Add OCR (before Phase 1.2)
- **Completed**:
  - Tesseract 5.4.0 was already available at `C:\Program Files\Tesseract-OCR\` (not yet in PATH, only `eng`, `osd` available). The machine does not have winget.
  - Downloaded additional language data `vie`, `chi_sim`, `jpn` (tesseract-ocr/tessdata repo) into `tools/tessdata/` (along with copies of `eng`, `osd`) → no admin rights required.
  - `extract.py` v3: scanned pages → OCR at 300 dpi via PyMuPDF; automatically select OCR language based on document language (en→eng, zh→chi_sim+eng, ja→jpn+eng, vi→vie+eng); keep OCR results only if they resemble real text (≥150 characters, ≥55% words) → pages containing drawings/diagrams are not filled with junk text. Added `ocr_pages`, `ocr_lang` to metadata; registry note `ocr_pages=N`.
- **Checks**: reran 4 files with scanned pages: OCR retained 4/8 scanned pages (CLICK instruction set in the AutomationDirect handbook reads well), and correctly discarded 4 drawing pages. Tested Vietnamese + Chinese images: `vie+eng` read almost perfectly, `chi_sim+eng` correctly read Chinese characters.
- **Note**: When OCRing chi_sim/jpn, Tesseract prints "Parameter not found: ..." warnings – harmless. OCR speed ~1–1,5 s/page.
- **Next session**: Phase 1.2 – `python tools/extract.py --session S02 --workers 20` for 740 NEW files.

## S02 – 2026-12-06 – Phase 1.2: Extract the entire library
- **Completed**:
  - Ran `extract.py --workers 20` on the remaining 738 PDFs (43.479 pages) in 1.575 s (~26 minutes, 27,6 pages/s), 0 errors. Log: `tracking/logs/extract_S02.log`.
  - Wrote `tools/extract_report.py` → `tracking/extract_report.csv` (characters/page, % empty pages, % fallback, scan/OCR, quality flags).
  - Found that 12 "ZIP" files in 17_PLCOPEN were actually PowerPoint files (.pptx stored with a .zip extension). `ingest.py` added automatic Office-in-ZIP detection (package → `OFFICE`, register document with its real extension, delete redundant extracted folders, remove 2 fake embedded .ppt/.pptx rows). `extract.py` added XML-based reading of pptx (slide titles + content + notes) and docx (headings, tables, page breaks), without external libraries. 12 presentations → 489 slides.
- **Results**: registry 775 documents → **770 `EXTRACTED` (45.656 pages)**, 5 `DUP`, 0 NEW, 0 ERROR. Text: 88 MB in `10_processed/text/`. 470/770 files have a PDF table of contents (used for chunking in Phase 3).
- **Quality**: 373 scanned pages → OCR retained 277 pages (the rest were drawings). 8 "garbled" pages were actually dimensioned drawings with a few unusual characters – the text is still readable and needs no correction. 37 `many_fallback` files (mostly 1–2-page datasheets, 21_PROJECTS), 7 `low_text` files. Languages: 766 en, 4 ja (1–2-page bilingual Mitsubishi notices).
- **Issues / deferred**:
  - A one-page Mitsubishi installation instruction sheet contains many vector lines → ~40 s per page (affects speed only).
  - Repeated headers/footers → remove in Phase 3.
- **Next session**: Phase 2.1 – script to automatically classify `vendor/family/doc_type/doc_code/revision` (filename + cover page + PDF metadata) and deduplicate at levels 2 (same doc_code, different revision) + 3 (near-duplicate content).

## S03 – 2026-12-06 – Phase 2.1: Automatic classification + level 2 and 3 deduplication
- **Completed**:
  - Wrote `tools/classify.py` (safe to rerun, ~15 s): populate `title` (new registry column), `vendor`, `family`, `doc_type`, `doc_code`, `revision`, `lang` (add de/fr/es/it based on filename/path).
    - vendor based on directory group; infer mixed groups (18, 20, 21) from content.
    - doc_code: Mitsubishi `JY99xDxxxxx`/`SH-`/`IB-`/`BCN-P` (cross-check filename + cover/last page), Omron `W483-E1` + rev, Siemens `A5E…` + rev, AutomationDirect `AD-<book code>` taken from URLs in `download_logs/manifest.csv` (note `part=chN`).
  - Level 2 (same doc_code, different revision → `OLD_REV`): **0 cases** – the library does not contain two editions of the same book.
  - Level 3 (near-duplicates, 5-word shingles sampled at 1/8, excluding shingles appearing in >25 documents such as safety warnings): write proposals to `tracking/near_dups.csv` – **not applied yet**.
- **Results**: 770 documents; 312 have doc_code, 158 have revision. Mitsubishi 133/134 have a code.
  - doc_type: example_project 274, hardware 110, programming 94, spec_standard 92, io_module 51, communication 47, software 38, other 15, datasheet 12, presentation 12, motion 11, errata 7, textbook 5, safety_notice 1, app_note 1.
  - vendor: siemens 200 (including ~190 LGF library documents in 21_PROJECTS), automationdirect 181, mitsubishi 134, plcopen 98, generic 68, panasonic 42, veichi 19, rockwell 16, modbus 5, omron 2, inovance 2, codesys/semi/weintek 1.
  - lang: en 625, **de 135** (all 124 LGF de-DE documents have corresponding en-US versions), ja 4, fr 3, es 3.
  - near_dups: **contained 165** (mainly AutomationDirect chapters included in complete books: brxuserm 30, pcdsoft6m 21, pcdplcm 16, pcdwplcm 14…), near_identical 28 (LGF FB/FC pairs – different blocks, should NOT be marked as duplicates; AD warning/license), overlap 83 (reference only).
- **Next session (Phase 2.2)**: review `tracking/classification_review.csv` (correct wrong doc_type/family, especially `other` and `hardware` for io/module), decide the `decision` column in `near_dups.csv` (contained → DUP part_of; 124 LGF de-DE → SKIP; retain FB/FC pairs), assign `priority` A/B/C, then write the application step → status `CLASSIFIED`.

## S04 – 2026-12-06 – Phase 2.2: Review classification, assign A/B/C priorities → CLASSIFIED
- **Completed**:
  - Reviewed all of `classification_review.csv` by group (read titles + first pages of PLCopen documents with poor titles).
  - Recorded manual decisions in `tracking/classification_overrides.csv` (~190 rows: doc_id, field, value, reason) – corrected doc_type/title/family, raised/lowered priority, and assigned SKIP/DUP/OLD_REV with reasons.
  - Wrote `tools/apply_review.py`: description overrides → general priority rules → near-duplicate decisions (populate the `decision` column in `near_dups.csv`) → status/priority overrides → `CLASSIFIED`. Idempotent (rows decided by review carry the `review:` note and are recalculated each time).
  - Updated `classify.py` to account for documents marked DUP/SKIP by review decisions (near-duplicate proposals remain stable). Check: ran classify + apply twice → 0 differences.
- **Registry results (775)**: **CLASSIFIED 514 (42.679 pages)**, DUP 101 (5 sha + 96 review), SKIP 153, OLD_REV 7.
  - **A 57 files / 20.233 pages**: Mitsubishi 20 (FX1/FX2, FX3, FX5 instructions + design + Application + Communication, FX/Q structured, Q common/ST/SFC/PID, QnU), Siemens 4 (S7-1200 System Manual, S7-200 SMART, PID, Programming Guideline), Omron 2, Panasonic 2, Veichi 3, PLCopen 24 (IEC 61131-3 core excerpts, Motion Part 1/2/4/5/6, Safety Part 1/2/3, XML), Modbus 2.
  - **B 239 files / 20.402 pages**, **C 218 files / 2.044 pages**.
  - SKIP: 124 German LGF documents, Spanish AD versions (h2wplcmsp, dakepplcmsp), de/es/fr/nl documents from Panasonic/PLCopen, VC5 EtherCAT version with 90% duplication.
  - DUP: 128 AD chapters/boilerplate included in complete books (DUP chain linked to the original), Veichi vc-io quick ref, PLCopen FBD textual. OLD_REV: Modbus serial V1.0, 6 older Kobierski reports.
- **Priority convention**: A = core programming reference → Phase 5; B = useful, index + sample source in Phase 6; C = index only.
- **Next session**: Phase 3 – chunk by table of contents/pages, remove repeated headers/footers, attach metadata (vendor/family/doc_type/priority/page), SQLite FTS5 index + `tools/search.py`. Index CLASSIFIED (A+B+C); do not index OLD_REV/SKIP/DUP.


## Maintenance – 2026-12-07 – Sync project locations and deleted ZIPs
- At the user's request, updated the registry, extraction metadata, classification/extraction/near-duplicate reports, and extracted_to to point directly to project locations in 21_PROJECTS.
- Preserved doc_id, SHA-256, classification, priority, and status for all 775 documents.
- 8 packages have status ZIP_DELETED: 6 project ZIPs and 2 backup ZIPs; retained historical ZIP paths and previous status in the note.
- Verified that 269/269 project document SHA-256 hashes match; 6 directories contain a total of 1.098 files, matching the registered count.
- `ingest.in_package` now also recognizes registered extracted_to directories to avoid mistakenly ingesting auxiliary files after the move. Did not rerun extraction or classification.


## S05 – 2026-12-07 – Phase 3: Chunking and building the search index
- Wrote tools/index_library.py, tools/search.py, and tools/evaluate_search.py (Python standard library + SQLite FTS5).
- 514 CLASSIFIED documents (42.679 pages) → INDEXED; preserved doc_id, sha256, sources, classification, and priority. 101 DUP, 153 SKIP, 7 OLD_REV unchanged and not indexed.
- Created 514 JSONL files in 10_processed/chunks/<group>/ and 60_index/library.db: 65.680 chunks of up to 4.500 characters, without crossing page boundaries; used tables of contents (292 documents) and Markdown headings; each chunk has a source and 1-based physical page number.
- Removed 28.693 repeated page-boundary lines using a conservative threshold; preserved extracted text and original documents. Pages without text are recorded in index_report.json, with no empty chunks created.
- Checks: SQLite integrity/FTS integrity passed; all 514 documents and all chunks have valid pages; 20/20 search queries found the expected document in the top 5, and cited content matched the original Markdown page. Tested vendor/family/priority filters, empty/no-result/special-character queries; rerunning the index did not rewrite data.
- Reports: tracking/index_report.json, tracking/search_eval.json. Backed up the registry and deployment guide in the Codex workspace.
- Limitations: AND keyword search, no vector search/query translation yet; table-of-contents labels are page-based and do not identify the exact position of multiple sections on the same page. The 20 sample queries are not claimed to cover every search scenario.
- Next session: Phase 4 – Ladder-IR + instruction/memory/error/module schemas; 3 start-stop, timer, and counter examples in ST + Ladder-IR + Mitsubishi IL.


## S06 – 2026-12-07 – Phase 4: Ladder-IR standard and data schemas
- Completed 5 JSON Schema Draft 2020-12 v1.0 (Ladder-IR, instruction, memory_map, error_code, module), scan semantics rules, and mappings to ST / Mitsubishi FX3U IL / PLCopen XML LD / Siemens LAD descriptions.
- Ladder-IR core includes NO/NC contacts, series/parallel branches, normal/set/reset coils, TON and CTU boxes. Validates references, roles, alias addresses, Q order, duplicate coils, FB instances, and timer presets; unsupported structures are rejected.
- 3 conformance examples: start-stop seal-in, TON 2 seconds, counter 3 edges. Each example has source doc_id + page, assumptions, ST, JSON IR, IL, PLCopen XML, and Siemens network-building instructions.
- Verification: 107 schema/semantics/error-case/truth-table/scan-sequence checks passed in the ST-subset and IL-subset models; all three XML files passed the PLCopen TC6 2.01 XSD available in the library. Reports at tracking/ladder_validation.json and tracking/ladder_xml_validation.json.
- Main sources: FX3 manual 42ccf0ec3a21 physical pages 96–109, 185–193, 201–204; XSD tc6_xml_v201.xsd; official CODESYS Standard TON/CTU documentation. FX3 IL uses ANI, not ANDI; timer T0 K20 corresponds to 2000ms.
- Limitations: not opened/imported/built in an IDE, hardware not tested; model timer uses ideal 100ms ticks; reset while CU remains TRUE after reset release needs checking on the target CPU. Example requires Pulse to be FALSE before a new edge after reset. Siemens description is a mapping for building a network, not an import file.
- Added 3 category G04_conformance rows, verified=software_checked, to templates_done.csv; did not mark the Phase 6 template complete. instructions_done.csv unchanged, no Phase 5 instructions extracted yet.
- Document registry remains at 514 INDEXED, 101 DUP, 153 SKIP, 7 OLD_REV. Backed up the guide/checklist before deployment in the Codex workspace.
- Next session: Phase 5.1 IEC 61131-3 / CODESYS / PLCopen; complete one knowledge package within the limit, with page sources and validation against the new schema.


## S07 – 2026-12-07 – Phase 5.1, package 1: 51 basic IEC functions/FBs
- Under the limit of one package per session: 51 records from Common Elements (1996), doc_id 63b123cc9026, physical pages 24–30 and 38–39. Groups: numeric 11, arithmetic/MOVE 7, bit 8, selection/comparison 10, string 9, conversion 2, bistable/edge 4.
- Each JSON contains operands/types, semantics, reset/state, constraints, page source, and ST and LD symbol-box examples. LD is not yet exportable to Ladder-IR; do not assume the Phase 4 exporter supports new boxes.
- Schema and provenance: 51/51 passed, no duplicate IDs/signatures, PDF SHA-256 matches registry. New tool validate_knowledge.py; report knowledge_validation_iec_61131_3_1996.json.
- Random sample with seed 20261207: DIV, CONCAT, SIN, XOR, SUB, SEL (6/51=11,76%). Inspected PDF page images 26–29, results matched. Also checked TRUNC, SR, RS, R_TRIG, F_TRIG on pages 25,38,39. Audit s07_review_sample.json records rendered-image hashes and verification limits.
- Version notes: generic ANY_INT TRUNC differs from the CODESYS DINT profile; F_TRIG initialization behavior depends on M; IEC CTU uses PVmax, not extracted in this package and not identical to the Phase 4 example.
- Added 51 source_checked rows to the checklist. Registry only received a partial-extraction note and session S07 for the source; overall status remains 514 INDEXED / 101 DUP / 153 SKIP / 7 OLD_REV. No IDE or physical PLC testing yet.
- Phase 5.1 is NOT complete. Next: remaining type/time conversions, NE, counters/timers, compare with CODESYS, then PLCopen Motion. Do not redo items already in instructions_done.csv.


## Maintenance – 2026-12-07 – Sync 15_CoDeSys
- Three projects are directly in 15_CoDeSys; recorded 3 ZIPs outside ZIP_DELETED and updated extracted_to. Nested APPN0061 ZIP retains its original SHA-256.
- Initial inspection found only 34 files; restored 5 members from the nested ZIP into a same-named directory beside the ZIP, and verified that the PDF SHA-256 matches document 02edb5d0d5ae.
- Updated the registry, reports, MD/JSON/chunks, and SQLite sources for 72 chunks; preserved doc_id, INDEXED status, classification, and search content. Synchronized the index fingerprint without re-extracting.
- Backed up management files and SQLite before editing in the Codex workspace.


## S08 – 2026-12-08 – Phase 5.1, package 2
- Added 40 source-verified records. 24 IEC Common Elements functions/signatures/FBs, 9 ST constructs, and 7 PLCopen Motion blocks for reading axis data. Total of 91 records across S07–S08.
- Schema, unique signatures, PDF SHA-256, and page numbers passed. Random sample of 4/40 matched PDF images. Also checked timer/counter tables and RTC pin labels. See tracking/s08_review_sample.json.
- Compared against CODESYS Standard 3.5.22.0 in 20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md. CTU/CTD/CTUD differ in types/pins, and behavior at thresholds or simultaneous priorities must not be generalized. No IDE/PLC compilation yet.
- Added 40 checklist rows with session S08. Registry notes the extraction scope and keeps all three sources INDEXED. Existing search index data retained.
- Next: PLCopen Motion package for axis control and compare with SoftMotion, then review Phase 5.1 completion criteria.


## S09 – 2026-12-08 – Phase 5.1, package 3 and group closeout
- Added 38 PLCopen Motion Part 1 blocks and 2 Part 4 blocks. Total of 131 records across S07–S09 (84 IEC/ST, 47 Motion).
- Schema, uniqueness, PDF SHA-256, and page numbers passed. Random sample of 4/40 passed PDF-image comparison. Explicitly recorded the Active discrepancy between the table and MC_HaltSuperimposed figure on page 44.
- Compared against CODESYS SM3_Basic 4.17.0.0 in 20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md. No IDE or PLC testing yet.
- Updated checklist and notes for the two Motion sources. Registry remains INDEXED because extraction covers only the selected records. Completed the planned Phase 5.1 scope in three packages. Next is Phase 5.2 Mitsubishi FX5.


## S10 – 2026-12-08 – Phase 5.2 Mitsubishi FX5, package 1
- Added 48 Sequence instructions/variants from JY997D55801-AC (31932c6bc71b, PDF pages 120–164). Used JY997D55701-M pages 44–45 for Ladder cross-reference.
- Schema, uniqueness, SHA-256, and page numbers passed 48/48. Compared 5/48 random samples against PDF images and additional pages on timers/counters, inversion, and INV. Report tracking/s10_review_sample.json.
- Explicitly documented OUT/OUTH/OUTHS, T/ST and C/LC differences, Ladder-only instructions, and example scope. GX Works3 compilation and PLC execution have not been tested.
- Checklist total is 179 items, including 131 from Phase 5.1 and 48 FX5 items. Registry notes the scope and keeps the source INDEXED. Phase 5.2 is in progress. The next package continues after PDF page 164, prioritizing comparison, data, and arithmetic.


## S11 – 2026-12-08 – Phase 5.2 Mitsubishi FX5, package 2
- Added 59 items from JY997D55801-AC: 22 bit/word shift instructions, 5 sequence-control instructions, 16 CMP/DCMP/ZCP/DZCP comparisons, 8 data-transfer instructions, and 8 signed increment/decrement instructions. FX5 now has 107 items, and the full checklist has 238.
- Schema, unique signatures, page sources, and SHA-256 passed. Randomly compared 6/59 against PDF images successfully. Audit tracking/s11_review_sample.json. GX Works3 compilation and PLC execution have not been tested.
- Documented result-bit order and CMP/ZCP hold status, Ladder/ST parameters for shift instructions and BMOV/FMOV, and device width.
- Registry notes the scope and keeps the source INDEXED. Next is package 3: comparison contacts, block comparisons, and binary addition/subtraction/multiplication/division.


## S12 – 2026-12-08 – Phase 5.2 Mitsubishi FX5, package 3

- Added 60 signed items from JY997D55801-AC, including 36 comparison contacts, 12 block comparisons, and 12 addition, subtraction, multiplication, and division records. FX5 now has 167 items and the full checklist has 298.
- Cross-checked Ladder and ST operand order for BKCMP/DBKCMP, multiplication destination area, and quotient/remainder locations. PDF-image checks passed for 6/60 new samples.
- Updated the validator to recognize complete comparison-instruction symbols containing operators. Schema and sources passed for 167/167 FX5 items. Check results for the 131 IEC/PLCopen items match the previous report.
- Recorded the scope in the registry. Source remains INDEXED. Examples have not been compiled in GX Works3 or run on a PLC.


## S13 – 2026-12-08 – Phase 5.2 Mitsubishi FX5, package 4

- Added 60 items from JY997D55801-AC, including 28 arithmetic variants, 16 three-operand word-logic items, 8 BCD conversions, and 8 bit inversions or byte swaps. FX5 now has 227 items and the full checklist has 358.
- Schema and source checks passed for 227/227 FX5 items. ST signatures for all 60/60 new items match the instruction tables in the PDF, and 6 random samples were checked against PDF images. Examples have not been compiled in GX Works3 or run on a PLC.
- Track two-operand forms, bit processing, and functions/FBs in the next package. Source remains INDEXED.


## S14 – 2026-12-08 – Phase 5.2 Mitsubishi FX5, package 5

- Added 60 items, including 16 two-operand word-logic signatures, 12 bit-processing and range-reset instructions, 18 unsigned 32-bit comparison contacts, 4 functions, and 10 standard blocks. There are 287 FX5 items and 418 items in the full checklist.
- All 287/287 FX5 items passed schema and source checks. PDF-image checks passed for 6/60 new samples and 29/287 cumulatively. Retained 16 word-logic mnemonic pairs by signature, with a separate JSON path for each signature.
- Completed the planned Phase 5.2 scope in 5 packages. GOAL_MAP records priority comparison variants for a future expansion. Source is INDEXED. Examples have not been compiled in GX Works3 or run on a PLC. Next is Phase 5.3.


## S15 – 2026-12-08 – Phase 5.3 Legacy Mitsubishi FX, package 1

- Created an FX3U table with 32 areas covering X/Y, M/S, T/C, D/R/ER, and V/Z. Cross-checked how timers, counters, latches, and special devices map to FX5U.
- Schema, address bounds 32/32, and 4 PDF-image samples passed. Report tracking/s15_memory_map_validation.json. The table has not been tested in GX Works2/GX Works3 or on a PLC.
- This package extracts the memory-area table and uses the existing instruction checklist of 418 items. Registry records the table scope against the FX3U source. Next, compare FX1S/FX1N/FX2N/FX2NC.


## S16 – 2026-12-08 – Phase 5.3 Legacy Mitsubishi FX, package 2

- Created comparison tables for FX1S, FX1N, FX2N, and FX2NC along with 3 memory-map profiles. Covers 57 M/S/T/C/D areas. FX2N and FX2NC share a profile within the scope checked.
- Schema and address bounds passed 57/57, with 6 random PDF-image comparisons and additional checks. Documented how to handle discrepancies in the manufacturer's manual for T250–T255 and D512–D7999. The table has not been tested in GX Works or on a PLC.
- Completed Phase 5.3 scope in 2 packages. The instruction checklist has 418 items. Next is Phase 5.4 Siemens S7-1200/1500.


## Maintenance – 2026-12-08 – Beckhoff ApplicationDevelopment Sample paths

- Package 170a4f8e32e6 uses 00_raw/16_BECKHOFF/AppDev_Sample/ after removing the _unzipped level and shortening the outer directory name. The source ZIP was deleted and marked ZIP_DELETED in packages.csv.
- Matched SHA-256 hashes for 730/730 files against the reference ZIP at commit 0f351db, whose SHA-256 matches the package registry. Maximum path length decreased from 285 to 238 characters. All checked internal paths still resolve.
- The source contains an external reference to SPT Core/Core/Core/Events_TcEventClass.tmc. The sample ZIP does not contain this file. Not built in TwinCAT XAE.


## Maintenance – 2026-12-08 – Shorten 21_PROJECTS paths and optimize Git

- Removed the `<repo>-<sha>` directory level from 6 projects in 00_raw/21_PROJECTS. Moved 1098 files, with SHA-256 matching 1098/1098. Updated paths in registry.csv, near_dups.csv, classification_review.csv, extract_report.csv, and 538 files in 10_processed/text. Old logs in tracking/logs were retained as history.
- Paths longer than 180 characters decreased from 394 to 9. The remaining nine files are in TIA/TwinCAT project structures and were not renamed. Rebuilt the index with 514 documents and 65680 chunks. status.py reported 0 errors; evaluate_search.py passed 20/20.
- Added to .gitignore and untracked (while retaining locally): library.db, 10_processed/chunks, __pycache__, tracking/logs. Deleted the empty nested PLC_LIBRARY/PLC_LIBRARY repository. Not committed. Commit bfba98d (not pushed) still contains a 265 MB library.db and a 103 MB PDF, so history must be rewritten before pushing.


## S17 – 2026-12-08 – Phase 8.0 MCP and minimal Skill

- Added tools/mcp_server.py: read-only MCP stdio requiring no external libraries. It has 4 tools: list_sources, get_instruction (418 IEC/PLCopen/FX5 records, supports Vietnamese keyword search with or without diacritics), map_address (FX1S/FX1N/FX2N-FX2NC/FX3U tables, validates octal X/Y addressing), and search_manual (wraps search.py). Registered in .mcp.json; Claude Code detects the server and waits for approval.
- Added Skill .claude/skills/plc-programming/SKILL.md: ask for context → research → write ST + Ladder-IR → validate → cite sources and state limitations.
- Tests: JSON-RPC protocol (initialize, tools/list, tools/call, tool errors, unknown methods) passed. All 5 test questions passed with correct sources: IEC TON (63b123cc9026 pp.40–41), FX5 DMOV (31932c6bc71b pp.405–406), FX3U T250 retentive, FX1S T32 step controlled by M8028, MC_MoveAbsolute (adac5d8d5f77 p.35). Siemens has no structured data yet, and search_manual returns S7-200 SMART p.358.
- Gaps recorded for Phase 7.0: synonym searches fail ("so sánh vùng" does not find ZCP because the record uses "dải"). Removing diacritics merges words ("dich" matches both "đích" and "dịch"); queries with diacritics rank correctly. search_manual only works with AND-connected English keywords. MCP has not been tested in a new Claude session because the user must approve the server.
- Next: Phase 7.0 – early evaluation with 30–50 questions.


## S18 – 2026-12-08 – Phase 7.0 Early evaluation

- Created 50_eval/eval_v0.json with 44 questions: 29 Vietnamese (66%), 14 paraphrased questions (32%). Groups: instruction 15, address 11, cross 8, manual 3, code 7. Each question has an answer, source doc_id + page, facts, and literal/translated MCP checks. Answer pages for manual-search questions were checked against excerpts.
- Added tools/evaluate_eval.py: validate gold data (id, memory area, doc_id, page, Vietnamese/paraphrase ratios), run checks through mcp_server.call_tool, and score end-to-end answers (--answers). Tested sample correct/incorrect answers and confirmed they are distinguished.
- Baseline scores (tracking/eval_baseline.json), literal → assisted: overall 82% → 93%; keyword 100%; paraphrase 43% → 79%; Vietnamese 79% → 97%. search_manual returned 0 results for all Vietnamese queries (A09, C06, M02). get_instruction missed English paraphrases (I06, I15) because records only had Vietnamese names, and missed a synonym (I03 "vùng" vs "dải").
- Conclusion: Phase 3.1 REQUIRED. Priorities: (1) Vietnamese–English glossary to expand search_manual queries; (2) English aliases/synonyms for get_instruction. No end-to-end score yet because the model has not answered the 44 questions.
- Next: Phase 3.1.


## S19 – 2026-12-08 – Phase 3.1 Search using English terminology

- Finalized usage policy: users communicate in Vietnamese, while the agent searches using English terminology/mnemonics. Recorded this in the plc-programming Skill. evaluate_eval.py uses assisted as the primary metric and retains literal for reference.
- Assigned Codex CLI (0.174) to write tools/build_aliases.py and alias scoring in mcp_server.get_instruction. Output 20_structured/instructions/aliases_en.json contains 372/418 records (89%), with each alias extracted from the title and opening sentence of the original manual at the corresponding doc_id and source page. No knowledge generated by an LLM and no instruction records modified.
- Review: reran against the real library.db, and results matched byte-for-byte with the version Codex built from the temporary index (the sandbox could not read the DB). Codex added a small synonym table (clamp→limit…). Removing clamp still lets I06 pass. Added 15 English questions outside the evaluation set: all 15/15 reached the top 5. validate_knowledge PASS for 3 groups.
- Evaluation (tracking/eval_s19.json): assisted 93% → 100%, literal 82% → 86%; paraphrase assisted 79% → 100%. Original Vietnamese queries to search_manual still return 0 results, which is outside the policy scope. No embedding approach needed.
- Next: Phase 5.4 Siemens S7-1200/1500.



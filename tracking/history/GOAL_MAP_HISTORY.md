# GOAL MAP – AI PLC Programming Knowledge Library (for Claude)

> Updated: 2026-12-08 (after S16, order adjusted – see section 3A) · Registry: 775 documents; 514 INDEXED / 42.679 pages / 65.680 chunks; 101 DUP, 153 SKIP, 7 OLD_REV. Packages: 105 EXTRACTED, 12 OFFICE, 8 ZIP_DELETED.
> **2026-12-11: the priority is section 3B (English-only library + token reduction), ahead of the remaining Phase 5 queue.**
> Finalized decisions: do not backfill failed files, skip empty folders (05_DELTA, 06_ROCKWELL, 22_VIETNAM),
> proceed through each phase in order, produce both **Text (ST)** and **Ladder** outputs for Claude, and do not build a user interface.

---

## 1. Multi-session Workflow Rules

1. **At the start of each session**: read `GOAL_MAP.md` → `tracking/SESSION_LOG.md` (where the previous session stopped) → run `python tools/status.py`.
2. **Each session handles only one "work package"** listed in the phase table below. Do not go beyond it.
3. **Every file must go through `registry`** – no file may be processed unless it has a row in the registry.
4. **At the end of each session**: update the status in the registry + add one entry to `SESSION_LOG.md` (what was done, which files were completed, any errors, and what to do in the next session).
5. Do not modify/delete original files in `00_raw/`. All generated results must be placed in other directories.

---

## 2. Anti-rework and Deduplication Checklist System

### 2.1 Registry (`tracking/registry.csv`) – 1 row / document
| Column | Meaning |
|---|---|
| `doc_id` | First 12 characters of sha256 (unique identifier, independent of the file name) |
| `sha256`, `path`, `size`, `pages` | Physical metadata |
| `vendor`, `family`, `doc_type`, `lang` | Classification (filled in during Phase 2) |
| `doc_code`, `revision` | E.g. Mitsubishi `JY997D16601` + `R` – used to detect older/newer revisions |
| `priority` | A = programming manuals/instruction sets · B = communications/motion/modules · C = installation, hardware, catalogs |
| `status` | Current status (see 2.2) |
| `dup_of` | Original `doc_id` if this is a duplicate |
| `session` | Most recent session that processed this file |
| `note` | Error notes, OCR, etc. |

### 2.2 File Status Lifecycle
```
NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED
          │            │
          └─ ERROR     ├─ DUP        (duplicate, skip)
                       ├─ OLD_REV    (older revision of the same doc_code, keep indexed only, do not extract)
                       └─ SKIP       (priority C or irrelevant – index only, do not process in L2)
```
The script always **selects only files whose status is incomplete** for the current step → rerunning it any number of times will not repeat completed work.

### 2.3 Three-layer Deduplication
1. **Exact duplicates**: identical sha256 → `DUP`.
2. **Same document, different revisions**: same `doc_code` (e.g. `JY997D16601R` vs `JY997D16601P`) → keep the newest revision, mark the older one as `OLD_REV`.
3. **Near-duplicates** (different names and files but identical content, e.g. a retranslated or rescanned copy): compare text fingerprints from the first 3 pages (simhash) → add matches to a list for human confirmation.

### 2.4 Files Added Later
- Drop new files into `00_inbox/` (no standard naming required).
- Run `python tools/ingest.py` → automatically hash files, check all 3 duplicate layers, extract ZIPs, move files into the correct vendor directories, add `NEW` rows to the registry, and print a report: *X new files, Y duplicates, Z older revisions*.
- In the next session, rerun the pipeline steps → only `NEW` files will be processed.

### 2.5 Checklist for Extracted Knowledge (L2, L3)
- `tracking/instructions_done.csv` – which instructions from each vendor/family have been extracted + verified.
- `tracking/templates_done.csv` – which code templates have ST / Ladder / vendor-specific versions / tests.

---

## 3A. Adjusted Implementation Order (finalized 2026-12-08)

**Architecture direction**: the core is *File-based Knowledge* (JSON with schemas and page-level sources). The library is packaged for Claude using *Agent Skills + MCP tools*. Upgrade search to *Hybrid* (keyword + semantic) **only if evaluation shows it is needed**.
Reason: for PLCs, accuracy and verifiability are more important than a complex retrieval architecture. The library should be put to practical use early and measured through evaluation.

**Next implementation order** (original phase numbers remain unchanged; new steps use the .0 / 3.1 suffixes):

| Step | Work package | Sessions | Status |
|---|---|---|---|
| 1 | **Phase 8.0** – Minimal Skill + MCP (read existing data only) | 1 | ✅ S17 |
| 2 | **Phase 7.0** – Early evaluation with 30–50 questions, establish baseline scores | 1 | ✅ S18 – concluded that 3.1 was needed |
| 3 | **Phase 3.1** – Search using English terminology + aliases from manuals | 1 | ✅ S19 – 100% assisted, no embeddings needed |
| 4 | Phase 5.4 → 5.10 according to the Phase 5 table; add cross-reference fields with each vendor package (see 5.11). Run `python tools/build_aliases.py` after each package | ~14–17 | ⬜ ← **next** |
| 5 | Phase 6 template library, interleaved with Phase 5 after 5.4 (Siemens) is available | 8–10 | ⬜ |
| 6 | Phases 7.1–7.4: rules, expanded evaluation, validation tools, human-approved update cycle | 3–4 | ✅ 7.1–7.3 S45; 7.4 S46 |
| 7 | Full Phases 8.1–8.2: add `get_template`, `validate_code`, `convert_ladder` | 1–2 | 🟡 8.1 ✅ S42 |

**Out of scope** (considered and rejected because costs/risks outweigh the benefits):
- GraphRAG with a graph DB or automatic entity extraction using an LLM. Use a **JSON cross-reference table** between vendors instead (instructions, devices, models ↔ manuals), extending the approach from S15/S16.
- A separate Agentic RAG framework. Claude and the MCP tools already handle retrieval across multiple sources.
- Unsupervised self-evolving knowledge. AI must not write directly to `20_structured/` or `30_templates/`. Every change must pass validation and be approved by the user.

---

## 3B. Convert Library to ENGLISH ONLY + Optimize Tokens/Retrieval (finalized 2026-12-11) ← **prioritized ahead of the remaining Phase 5 queue**

**User decision**: the library supports **English only**. Knowledge data, code templates, rules, evaluations, tool messages/outputs, and agent instructions must all be written in English; search parameters accept English only. Chat communication with the user remains in Vietnamese (per CLAUDE.md): Claude translates questions into English terminology when calling tools and translates answers when presenting them.
Reason: source manuals are in English, so terminology matches the FTS index and aliases; Vietnamese diacritics consume more tokens; removing Vietnamese matching also eliminates an inaccurate matching layer (for example, `get_template "sao tam giac"` returns both `car_wash` and `tank_mixing`).

**Measured status on 2026-12-11** (files containing Vietnamese / total): `20_structured` 942/1540 (917 JSON) · `30_templates` 358/623 · `40_rules` 6/6 · `50_eval` 65/96 · `tools` 92/157 (30 .py, 62 .json fixtures) · skill 2/2 · `docs` 1/1.
Measured MCP responses: `get_instruction query=timer` 35 KB, `crossref_lookup TON→siemens` 25 KB, `get_template query` 23 KB, `get_instruction ADD` 19 KB, `list_sources` 7,6 KB, `map_address X10 FX3U` 5,2 KB (11 sources across the entire table, each repeating title + path).

**Translation rules (mandatory for every L* package)**
- Translate only free-text fields: `name`, `description`, `constraints`, `note`, `semantics.*`, `verification.method/limitations`, descriptive text in `examples[].code`, README, vendor_*.md, and code comments. **Do not change** `id`, `mnemonic`, `doc_id`, page numbers, addresses, variable names/identifiers in ST/IL/IR, or numeric values.
- Prefer the **exact terminology used in the manuals** (open source pages at `10_processed/text/<group>/<doc_id>.md`) instead of translating back from Vietnamese; cross-check ≥10% of records against PDF pages as in Phase 5.
- `20_structured/` and `30_templates/` contain approved knowledge → use `tools/apply_proposal.py` (one proposal batch per group), **the user records approvals in `tracking/approvals.csv`**; AI must not write approvals itself. If `apply_proposal.py` does not yet support large batches, expand package L1 first.
- Combine noise cleanup in the same batch: `\u0007` character (313 files in `20_structured`), page-tab string `"1 2 3 4 S 6 7 8 9 10 11 12 13 14 A B C D |"` (80 entries in `aliases_en.json`), and truncated aliases `…` (100 entries).
- After each batch: `validate_knowledge.py --group <group>` → `build_aliases.py` → `evaluate_mcp_tools.py` → evaluation (from L5 onward, use English evaluations). Scores must not fall below baseline.

**Work packages (one session per package)**

| Package | Scope | Completion criteria | Status |
|---|---|---|---|
| L0 | **Check language in CI**: script `tools/check_language.py` (count/block Vietnamese characters by directory, with an allowlist for `tracking/`, `GOAL_MAP.md`, `CLAUDE.md`, `00_raw/`, `10_processed/`); add to `ci.py` in report mode (not blocking yet). Record the initial counts in `tracking/optimization/language_baseline.json` | CI runs and reports counts by directory | ✅ S48 (1466/2426 files still contain Vietnamese) |
| L1 | **English and token-efficient Tool + MCP** (combined because they modify the same files): translate all messages/hints/notes/errors in `mcp_server.py`, `plc_templates.py`, `plc_lint.py`, `plc_validate.py`, `plc_convert.py`… into English; compact sources in the form `{"doc":"…","p":"90-93"}` + a `docs {doc_id: title}` table once per response, remove `path`; searches by `query` return summaries by default (`full=false`, `limit=5`); `crossref_lookup` returns summaries for both sides; `map_address` returns only the source for the matching region; consolidate repeated `verification.limitations` into one `note`; `list_sources` returns only counts + brief `gaps` (`detail=true` includes categories); minify JSON; `get_template` uses a score threshold and accepts IDs in the forms `G01_star_delta` and `G01_basic/star_delta`; remove Vietnamese matching. Update fixtures/harness | `evaluate_mcp_tools.py` PASS; the 6 commands measured above reduce bytes by ≥60%; eval_v1 assisted does not decline | ✅ S48 (byte reduction: summary query −93%, ADD −83%, template search −97%, crossref −67%, list_sources −64%, map_address −58%; remaining translations: Vietnamese synonyms in plc_templates → L4, Siemens LAD emitter strings in `ladder_ir.py` → L4 together with regenerated exports, pipeline tools and lint2/property/proposals/st fixtures → clean up in L7) |
| L2 | **Translate `20_structured/instructions/`** by group, 1–2 groups per session (order: iec_61131_3_1996 + plcopen → mitsubishi_fx5 → siemens_s7_1200 + siemens_pid → veichi_vc → omron_cp1e → panasonic_fp0r → automationdirect_dl405), including noise cleanup. Estimated 5–7 sessions | 0 Vietnamese characters in each group, validator PASS, proposal applied | ✅ S48 (JSON portion): 4643 strings translated via `tools/l2_translate.py`, KI-0063…0069 APPLIED (787 files, 5254 op), validate_knowledge 7/7 PASS, harness 305/305. Remaining Vietnamese text: group READMEs and S08–S14 `*.md` (~3.4k characters) + noise in `aliases_en.json` → combine with L3. eval_v1 literal 83%→75%, assisted 100%→96% only because of 84 Vietnamese questions (I04, I05, I12 use Vietnamese queries); English/keyword questions remain at 100% → replace with eval_v2_en in L5 |
| L3 | **Translate `memory_maps/`, `error_codes/`, `crossref/`, `schemas/*.md`** (LADDER_IR_SPEC, CONVERSION_RULES, ANALOG_V1_NOTES) | `validate_memory_map.py` PASS, 0 Vietnamese characters | ✅ S48: 24 markdown files translated by Codex; KI-0070…0073 APPLIED (129 files, 1037 op); validate_knowledge/memory_map PASS, harness 305/305, ci quick 25/25. Remaining noise in `aliases_en.json` (combine with L4/L5); eval_v1 gold updated 10 region names to English |
| L4 | **Translate `30_templates/`** (README, vendor_*.md, testcase descriptions, ST/IL comments) by groups G01–G10, 2–3 groups/session; preserve variable identifiers. Estimated 4 sessions | `evaluate_templates.py` + `mutate_templates.py` PASS | ✅ S48: 3498 markdown/testcase lines translated via `tools/l4_md.py` (112 files) + 1790 ladder strings via KI-0074 (76 `program.ladder.json`, 223 op, APPLIED); Siemens emitter in English, 82 exports regenerated; evaluate_templates 2264/76, harness 305/305, ci quick 25/25. Remaining Vietnamese text: `G09…/pneumatic_pick_place_station/.build_s43.py` (old build script, clean up in L7) |
| L5 | **`40_rules/` and `50_eval/`**: translate rules; create `eval_v2_en.json` (English questions, preserve answers/sources), remeasure the new baseline in `tracking/eval_baseline_en.json`; move the old Vietnamese version to the archive without deleting it | English baseline available; assisted score ≥ old baseline | ✅ S48: 849 strings translated (`l4_md.py --scope l5`, 70 files: `40_rules`, `eval_v2_en.json`, `eval_v0.json`, 30 code exercises, README/retrieval/mcp_bench); `eval_v1.json` + `parts/B_items.json` archived in `50_eval/archive/`; baseline `tracking/eval_baseline_en.json` (84 questions): literal 95%, assisted 100%; eval_v0 literal 83%→93%; code 30/30 (232/232 cases); validate_rules 0 errors (md headings synchronized with rules.json) |
| L6 | **Agent instructions + session startup**: rewrite the `plc-programming` skill in English, concise at ~4 KB (correct numbering 6/6a/6b/6c0/6c1/6c; move vendor-specific addressing rules into the `hint` for `map_address`); write the `library-autopilot` skill in English. Reduce `GOAL_MAP.md` to ~4 KB (rules + queue), move the history verbatim to `tracking/history/GOAL_MAP_HISTORY.md`; archive old `SESSION_LOG.md` sessions (99 KB) by phase; add `status.py --brief` to print the latest log entry + next package; keep a single source of truth for the queue | Read ≤ 6 KB at session startup; ablation/eval scores do not decline | ⬜ |
| L7 | **Enable CI blocking**: switch `check_language.py` to error mode for completed directories; skills/tools reject or warn about non-English parameters | CI quick PASS with blocking enabled | ⬜ |
| L8 | **Repository cleanup (each removal from Git requires user approval)**: remove `tools/tessdata/chi_sim` (44 MB, 0 Chinese documents), review `jpn` (4 ja documents), consider adding `deu` (135 German documents); remove `tracking/_eval82`, `_prompts_s45`, `_prompts_s47`, `audit_s46` (296 files) and `50_eval/ablation/runs` (30 MB) from Git or compress them; check whether `eval_baseline.json` and `eval_last.json` are duplicates | User approves the list; `.gitignore` updated | ⬜ |

**Questions for the user to decide when the relevant package is reached** (do not decide autonomously): (1) Should the 135 German documents remain in the search index or be excluded (L1/L8)? (2) Should project management documents (`CLAUDE.md`, `GOAL_MAP.md`, `SESSION_LOG.md`) be translated into English (default is to keep them in Vietnamese because the user reads them)?

---

## 3. Phase roadmap (execute in order)

Workload legend: 🟢 script runs automatically (light for Claude) · 🟡 Claude reads selectively · 🔴 Claude handles heavy work (drafting/reviewing content)

### Phase 0 – Foundation setup · **1 session** 🟢 ✅ Completed in S00
- [x] Create the directory structure (`00_raw`, `00_inbox`, `10_processed`, `20_structured`, `30_templates`, `40_rules`, `50_eval`, `60_index`, `tools`, `tracking`)
- [x] Move existing vendor directories into `00_raw/` (preserve their names), and move original .zip files from the root into `00_raw/_archives/`
- [x] Write `tools/ingest.py` and `tools/status.py`, and create `registry.csv` from all existing PDFs
- [x] Extract 122 ZIP files → register their contents (PDFs, sample projects, .lib libraries…)
- [x] Create `CLAUDE.md` (instructions for reading automatically at session startup) + `SESSION_LOG.md`
- **Completion criteria**: `status.py` prints the full file count, with 0 files outside the registry.

### Phase 1 – Extract text from the entire library · **2 sessions** 🟢
- ✅ Session 1.1 (S01): write `tools/extract.py` (PDF → page-based Markdown, preserve page numbers, detect scanned pages requiring OCR), test on 20 files, and check quality.
- ✅ Session 1.2 (S02): process the entire library (~44k pages, background script), handle failed files, and count files requiring OCR.
- **Completion criteria**: every file ≠ `ERROR` is in the `EXTRACTED` state.

### Phase 2 – Classification & prioritization · **2 sessions** 🟡
- ✅ Session 2.1 (S03): script automatically infers `vendor/family/doc_type/doc_code/revision` from filenames + cover pages; run deduplication levels 2 and 3.
- ✅ Session 2.2 (S04): Claude reviews the classification table (~600 rows, reading cover pages/tables of contents) and assigns `priority` A/B/C.
- **Completion criteria**: every file has `doc_type` + `priority`; the priority A list is finalized (estimated 60–100 documents).

### Phase 3 – Chunking & search indexing · **1–2 sessions** 🟢 ✅ Completed in S05
- Split by chapter/section (using PDF tables of contents), attach metadata, and save to `10_processed/chunks/*.jsonl`.
- SQLite FTS5 keyword index (`60_index/library.db`) – no external service dependency; vector index deferred.
- `tools/search.py "TON timer" --vendor mitsubishi --family FX5` works.
- **Completion criteria**: all eligible `CLASSIFIED` documents transition to `INDEXED`; 20 sample queries return the correct document in the top 5.
- **S05 results**: 514 documents / 42.679 pages → 65.680 chunks; 292 documents have tables of contents; 20/20 sample queries passed, with page citations checked. DUP/SKIP/OLD_REV are excluded from the index.

#### Phase 3.1 – Hybrid search (conditional) · **0–2 sessions** 🟢
- **Proceed only if** Phase 7.0 evaluation shows that Vietnamese or intent-based queries score below 80% in the top 5, or at least 15 points below keyword queries. If this condition is not met, record "skip" in SESSION_LOG and move on.
- Option 1 (low-cost, do first): Vietnamese–English glossary `20_structured/glossary_vi_en.json`, used to expand queries in `search.py`.
- Option 2 (only if option 1 is insufficient): run multilingual embeddings locally (e.g. bge-m3), store them alongside `library.db`, and combine with FTS5 using Reciprocal Rank Fusion. Do not use external services.
- **Completion criteria**: Vietnamese/intent-based query groups exceed the threshold above; keyword query scores do not decline; `evaluate_search.py` still achieves 20/20.

### Phase 4 – Standardize Ladder & data formats · **1 session** 🔴 ✅ Completed in S06
Must be completed before Phases 5–6 because Ladder is the most difficult format.
- [x] Define **intermediate Ladder (Ladder-IR)** in text/JSON form: rungs, NO/NC contacts, coils, parallel branches, function blocks (FB).
- [x] Define conversion rules from Ladder-IR → Mitsubishi IL (LD/AND/OUT, importable into GX Works), → PLCopen XML LD (CODESYS), → LAD representation for Siemens.
- [x] Define JSON schemas for instructions, memory maps, error codes, and modules.
- **Completion criteria**: 3 examples (start-stop, timer, counter) can be represented in ST + Ladder-IR + Mitsubishi IL.
- **S06**: `20_structured/schemas/` contains 5 v1.0 schemas and conversion rules; `30_templates/00_conformance/` contains 3 examples. All 107 software checks passed; 3 XML files passed PLCopen 2.01 XSD validation. IDE import/compilation or testing on a real PLC has not been verified. The registry remains INDEXED, and Phase 5 knowledge extraction has not started.

### Phase 5 – Structured knowledge extraction (L2) · **multiple sessions** 🔴 ← largest workload
**Per-session limit**: **40–60 instructions** *or* **1 memory map/error-code table for 1 CPU family** *or* **~150–250 reference pages**.
The script pre-extracts pages containing instruction tables → Claude normalizes them into JSON and validates them → mark them in `instructions_done.csv`.

| Order | Group | Main documents | Estimated sessions |
|---|---|---|---|
| 5.1 | IEC 61131-3 / CODESYS / PLCopen (base standards, used as the comparison reference) | 15_CoDeSys, 17_PLCOPEN | 2–3 |
| 5.2 | Mitsubishi FX5 (iQ-F) | FX5_Program_Design + FX5 instruction manual | 4–5 |
| 5.3 | Mitsubishi FX3 / FX1-FX2 (only features that differ from FX5) | FX3_Programming, FX1_FX2 | 2 |
| 5.4 | Siemens S7-1200/1500 | 03_SIEMENS | 3–4 |
| 5.5 | Veichi VC/VH | VC_Programming_Manual | 1–2 |
| 5.6 | Inovance | 12_INOVANCE | 1 |
| 5.7 | Omron | 04_OMRON | 2 |
| 5.8 | Panasonic | 09_PANASONIC | 2 |
| 5.9 | AutomationDirect | 14_AUTOMATIONDIRECT | 2 |
| 5.10 | Communications (Modbus, CC-Link, Profinet, EtherCAT) | 18_COMMUNICATION + each vendor's comm section | 2 |
| 5.11 | **Cross-vendor comparison table** (instructions + memory areas) – build incrementally: each package from 5.4–5.9 also records instructions/devices equivalent to IEC and FX5; 5.11 then only requires consolidation and review | Consolidated from 5.1–5.9 | 1–2 |
| | | **Total** | **~23–27** |

**Completion criteria for each group**: JSON valid against the schema + a 10% random cross-check against the PDF (record source page numbers).

### Phase 6 – Code template library (L3) · **~8–10 sessions** 🔴
**Per-session limit**: **5–8 templates**, each including: description + I/O + ST + Ladder-IR + Mitsubishi version + Siemens/CODESYS version + test case.

| Session | Template group |
|---|---|
| 6.1 ✅ S33 | Basics: start-stop, reversing, star-delta, jog, seal-in, flashing |
| 6.2 ✅ S34 | Applied timers/counters, traffic lights, product counting |
| 6.3 ✅ S35 | Sequential control: state machines, SFC/steps, tank mixing, washing machines |
| 6.4 ✅ S37 | Analog: scaling 4-20mA, filtering, threshold alarms, PID |
| 6.5 ✅ S38 | Communications: Modbus RTU/TCP master-slave |
| 6.6 ✅ S39 | Variable-frequency drives: Veichi, Inovance, Mitsubishi FR, Siemens G120 |
| 6.7 ✅ S40 | Motion: PLCopen MC_*, pulse generation, servo |
| 6.8 ✅ S41 | Systems: alarms, Auto/Manual, recipes, runtime hours |
| 6.9 ✅ S43 | Integrated sample projects from 21_PROJECTS: 5 projects in `30_templates/G09_projects/` |
| 6.10 ✅ S44 | Sample projects compiled from 20_TEXTBOOKS: 5 projects in `30_templates/G10_textbook_projects/` |

### Phase 7 – Rules & test suite (L4) · **1 + 3–4 sessions** 🔴
- **7.0 (do early, immediately after 8.0)**: `50_eval/` – 30–50 practical questions, at least 30% in Vietnamese and at least 20% phrased as intent-based queries (without mnemonics). Includes 4 types: instruction/signature lookup, memory area/address lookup, differences between CPU families/vendors, and writing short code segments (ST + Ladder). Each question has an answer with `doc_id` + page and scoring criteria. Scoring script `tools/evaluate_eval.py`. Record baseline scores by group in `tracking/eval_baseline.json`.
  - **Completion criteria**: runs on the MCP/Skill from 8.0; baseline scores are available for each group; determine whether Phase 3.1 is needed.
- 7.1: `40_rules/` – mandatory safety rules, naming conventions, and program structure.
- 7.2: Expand `50_eval/` to 100–150 exercises (sourced from textbooks + projects), with answers and test cases.
- 7.3: Validation tools: ST parser, Ladder-IR checks (duplicate coils, missing interlocks…), and simple logic simulation in Python.
- 7.4: Controlled knowledge-update cycle. Incorrect eval answer → `tracking/knowledge_issues.csv` (cause: missing data / incorrect data / retrieval error) → fix → `validate_knowledge.py` → user review → rerun eval. Verification level may be raised from `source_checked` to `target_tested` only with evidence of IDE import/compilation or execution on a real PLC.

### Phase 8 – Package for Claude · **1 + 1–2 sessions** 🟡
- **8.0 (next, before 5.4)**: minimal version, read-only access to existing data.
  - MCP server `tools/mcp_server.py` with 3–4 tools: `search_manual` (wraps `search.py`), `get_instruction` (queries `20_structured/instructions/`), `map_address` (queries `20_structured/memory_maps/`), optional `list_sources`.
  - PLC programming workflow Skill: ask for PLC/CPU family and I/O → look up instructions and memory areas → generate ST + Ladder-IR → validate with `ladder_ir.py validate` → cite source `doc_id` + page → state limitations clearly (not tested on a real PLC). If data is unavailable, say so and do not guess.
  - **Completion criteria**: Claude can call the tools from a new session; 5 test questions (FX5, IEC, FX3U) are answered correctly with sources; record gaps in SESSION_LOG to guide Phase 7.0.
- 8.1 ✅ S42: Add `get_template`, `validate_code` (IR + lint + simulation tests; handwritten ST deferred to 7.3), `convert_ladder`. Harness `tools/evaluate_mcp_tools.py` 274/274.
- 8.2: Complete Skill/CLAUDE.md based on full evaluation results; run the Phase 7.2 evaluation suite and record scores against the Phase 7.0 baseline. **✅ S45b: end-to-end 84 questions, avg. 0,972 (81/84 cited); 30 Ladder code exercises 30/30 + ST 30/30; Skill/MCP updated.**

### Phase 9 – Maintenance (repeat when new files arrive) · **as needed** 🟢
`00_inbox/` → `ingest.py` → rerun Phases 1–3 (only `NEW` files) → if priority A, add to the Phase 5 queue.

---

## 4. Overview

| Phase | Description | Sessions |
|---|---|---|
| 0 | Foundation, registry, extraction | 1 |
| 1 | Text extraction | 2 |
| 2 | Classification, prioritization, deduplication | 2 |
| 3 | Search index (+ conditional 3.1 Hybrid) | 1–2 (+0–2) |
| 4 | Ladder-IR standardization + schemas | 1 |
| 5 | Structured knowledge | 22–26 |
| 6 | Template library | 8–10 |
| 7 | Early 7.0 eval + rules, testing, update cycle | 1 + 3–4 |
| 8 | Minimal 8.0 MCP/Skill + full version | 1 + 1–2 |
| **Total** | | **~45–55 sessions** |

**Early usable milestone**: after Phase 3 (~6 sessions), Claude can search the entire library with source citations. **After 8.0 + 7.0 (S17–S18)** Claude can look up IEC/FX5/FX3 instructions and memory areas through MCP, with baseline evaluation scores. After Phase 6.1, it can generate basic Mitsubishi FX5 code in both ST and Ladder.

---

## 5. Progress
| Phase | Status | Completed sessions |
|---|---|---|
| 0 | ✅ Xong | S00 |
| 1 | ✅ Complete – 770 documents / 45.656 pages EXTRACTED | S01, S02 |
| 2 | ✅ Xong – 514 CLASSIFIED (A 57 / B 239 / C 218) | S03, S04 |
| 3 | ✅ Complete – 514 INDEXED / 65.680 chunks; 20/20 search queries passed | S05 |
| 4 | ✅ Complete – 5 schemas + 3 ST/IR/FX3U IL/XML examples; software checks passed | S06 |
| 5 | 🟡 Completed 5.1, 5.2, 5.3. Siemens 5.4: packages 1–4 completed (102 S7-1200 instructions; S7-1200 and S7-200 SMART memory areas; qualitative S7-1500 coverage; PID + 57 error codes). Veichi 5.5: completed (264 instructions, VC1S/VC1 soft elements, 65 error codes). S30–S32: Omron 320 CP1E instructions + CP1H/CP1L memory areas; Panasonic 166 FP0R instructions + FP0R memory areas; AutomationDirect 100 DL405 IBox instructions (manual coverage complete). Inovance instruction manual unavailable | S07–S16, S20–S32 |
| 6 | ✅ Completed 6.1–6.10. 6.1 completed: 6 basic templates in `30_templates/G01_basic/`. 6.2 completed: 10 timer/counter templates in `30_templates/G02_timer_counter/` (traffic lights, intersections, batch counting, box/pallet counting, off-delay, toggle button, sequential start/stop, jam monitoring, periodic lubrication). ST+IL tests and XSD passed. 6.3 completed: 8 sequential templates in `30_templates/G03_sequence/` (4-step state machine, selective branching, tank mixing, heating/stirring, washing machine, car wash, cylinder sequence A+B+B−A−, drilling station). S36: extended Ladder-IR profile analog_v1 (INT/DINT/REAL, comparisons, MOVE, arithmetic, type conversion, LIMIT) + 3 analog conformance examples. 6.4 completed: 9 analog templates in `30_templates/G04_analog/` (4–20 mA REAL and integer scaling, first-order filter, moving average, threshold alarm with hysteresis, high-high trip, level-based pump, on/off heating, PI). 6.5 completed: 8 Modbus templates in `30_templates/G05_comm/` (cyclic RTU polling, timeout/retry, periodic TCP client, heartbeat, slave command handshake, slave setpoint/status word, combining two registers into DINT, fault diagnostics) – application layer around an abstract driver + vendor_comm.md. 6.6 completed: 8 VFD templates in `30_templates/G06_drive/` (forward/reverse, status monitoring, building control word, decoding status word, bounded fault auto-reset, communication loss, preset speed selection, frequency ramp) – abstract VFD adapter + vendor_drive.md; Veichi/Inovance/G120 bits/registers await drive manuals. 6.7 completed: 8 motion templates in `30_templates/G07_motion/` (power/reset, jog, home, MoveAbsolute handshake, soft limits, Stop/Halt, DRVA-style pulse scaling, 2-axis gripper) – abstract PLCopen-style axes + vendor_motion.md; passed system mutations via `tools/mutate_templates.py`. 6.8 completed: 9 system templates in `30_templates/G08_system/` (latched alarm/Ack/Silence, first-out, controlled cycle stop in Off/Manual/Auto, simplified PackML-style state machine, recipe loading, recipe editing/validation, runtime hours, start counting/frequent-start prevention, duty/standby pump alternation); `--all` mutations (coil set/reset, move, compare), all surviving mutations have equivalent behavior. 6.9 completed: 5 integrated projects in `30_templates/G09_projects/` (Auto/Manual conveyor with jam monitoring, tank level pump/valve, DOL motor fault + HMI, 14-step pneumatic pick-and-place station, PI pressure pumping station + VFD) from 21_PROJECTS; `--all` mutations, all surviving mutations are equivalent. 6.10 completed: 5 projects from the curriculum in `30_templates/G10_textbook_projects/` (reversing motor with permissive/coast/buzzer, ultrasonic measuring hopper, bar-screen cleaning, temperature-flow cascade, blending ratio control); sources provide concepts from textbooks, so additional design details are documented separately | S33–S41, S43, S44 |
| 7 | 🟡 7.0 completed (44 questions). 7.1–7.3 completed in S45: 60 rules in `40_rules/`, eval_v1 with 84 questions (assisted 99%) + 30 code exercises with tests, ST parser/interpreter, lint L013–L024 + plc_property. 7.4 completed in S46: `knowledge_issues.csv` issue log (61 issues), `apply_proposal.py` with an approval gate, `verification_levels.py` (0 target_tested items) | S18 |
| 8 | 🟡 8.0 completed: tools/mcp_server.py (4 tools) + plc-programming Skill; 5/5 test questions passed. 8.1 completed: 8 tools (added get_template, validate_code + 12 lint rules, convert_ladder), Skill uses the template → validate → convert workflow; harness 274/274. 8.2 remains | S17, S42 |
| 3.1 | ✅ Agent searches in English; English aliases for 372/418 instructions sourced from manuals; assisted eval 100% | S19 |
| 3B | 🟡 Convert the library to English-only + optimize tokens (L0–L8, see section 3B). L0–L5 completed; L6 is next | S48 |


### Path maintenance – 2026-12-07
- [x] Synchronize paths for 269 project documents after removing the `_unzipped` layer; preserve doc_id and processing status.
- [x] Record 6 deleted project ZIPs and 2 deleted backup ZIPs (`ZIP_DELETED`). All 1.098 project files remain accounted for by package count; SHA-256 hashes of the 269 documents match the registry.
- At the time of maintenance, the next phase was Phase 3 (subsequently completed in S05).


### Phase 5.1 – detailed progress
- [x] S07: package 1 contains 51 basic functions/FBs from IEC 61131-3 Common Elements (1996 excerpt), doc_id 63b123cc9026. Includes schema, page sources, ST and symbolic LD; 6/51 random samples passed comparison against PDF images, with 5 additional sensitive items checked.
- [x] S08: package 2 adds 40 records (NE, BCD, time, timer/counter/RTC, ST, Motion axis reading) and cross-references CODESYS Standard 3.5.22.0. Schema/source checks passed. PDF image comparison passed for 4/40 random samples.
- [x] S09: package 3 adds 40 Motion blocks and cross-references CODESYS SoftMotion. Schema/source checks and PDF image comparison passed for 4/40 samples.
- [x] Close 5.1 with 131 records (84 IEC/ST, 47 Motion). Next is Phase 5.2 Mitsubishi FX5.
- Newly partially extracted sources remain INDEXED; the instruction-level checklist is the continuation point. Do not move an entire document to STRUCTURED/VERIFIED while planned content is still missing.


### 15_CoDeSys maintenance – 2026-12-07
- Project is directly under `00_raw/15_CoDeSys/<repository>/`; check packages.csv.extracted_to. Three outer ZIPs were deleted, while the nested APPN0061 ZIP was retained. The set of 5 nested files was extracted into a same-named directory beside the ZIP; registry and index paths were synchronized. Knowledge progress remains at S07: Phase 5.1 package 1.


### Phase 5.2 – detailed progress
- [x] S10 package 1: 48 FX5 instructions/variants from JY997D55801-AC, PDF pages 120–164. Contacts, Ladder logic, coils, timers/counters, annunciators. Schema/source checks passed for 48/48 and PDF comparison for 5/48 samples.
- [x] S11 package 2: added 59 bit/word transfer, sequence control, CMP/ZCP, increment/decrement, and MOV/DMOV/BMOV/FMOV items. Schema/source checks passed and PDF comparison passed for 6/59 samples.
- [x] S12 package 3 added 60 signed items, including 36 comparison contacts, 12 block comparisons, and 12 addition, subtraction, multiplication, and division operations. Schema and source checks passed for all 167/167 FX5 items. PDF image comparison passed for 6/60 new samples.
- [x] S13 package 4 added 60 items, including 28 arithmetic variants, 16 three-operand word logic instructions, 8 BCD conversions, and 8 bit inversion or byte-swap operations. Schema and source checks passed for 227/227 FX5 items. PDF image comparison passed for 6/60 new samples.
- [x] S14 package 5 added 60 items, including 16 two-operand word logic signatures, 12 bit-processing and range-reset instructions, 18 unsigned 32-bit comparison contacts, and 14 standard functions/FBs. Schema and source checks passed for 287/287 FX5 items. PDF image comparison passed for 6/60 new samples, bringing the cumulative total to 29/287.
- [x] Close the planned FX5 scope across 5 packages. Next is Phase 5.3, covering Mitsubishi FX3 and FX1/FX2 features that differ from FX5.
- FX5 can be extended when needed with 18 unsigned 16-bit comparison contacts and 36 block comparison variants (signed rising-edge and unsigned) on PDF pages 58–59, 195–197, and 208–213.

### Phase 5.3 – Mitsubishi FX3 and FX1/FX2

 - [x] S15 package 1 completed the FX3U device table with 32 areas from JY997D16601-R, including FX5U comparisons for timers, counters, latches, and special devices. Schema valid, address boundaries matched 32/32, PDF image comparison 4/32.
 - [x] S16 package 2 completed the comparison table for FX1S, FX1N, FX2N, and FX2NC. Includes 3 profiles with 57 M/S/T/C/D areas based on the programming manual and model-specific hardware. Schema valid, boundaries matched 57/57, PDF image comparison 6/57 samples.
 - [x] Close Phase 5.3 after two packages, including the FX3U-to-FX5U comparison table and FX1/FX2 device table. Next is 5.4 Siemens S7-1200/1500.

### Phase 5.4 – Siemens S7-1200/1500
 - [x] S20 package 1: 56 S7-1200 instructions from chapters 8.1–8.5 (2858fe1bb0a9 pp.193–224), validator PASS, PDF comparison 6/56. Cross-reference table `20_structured/crossref/instruction_equivalents.json`. Extracted by Codex, reviewed by Claude.
 - [x] S21 package 2: 46 instructions from chapters 8.6–8.10 (pp.227–302), total 102; validator PASS, PDF comparison 6/46. Complex topics (Serialize, Scatter/Gather, Variant, Array, legacy) deferred to an optional package.
 - [x] S22 package 3: S7-1200 memory map `20_structured/memory_maps/siemens_s7_1200_memory.json` (6 model-specific I/Q/I:P/Q:P/M regions; 2858fe1bb0a9 pp.25–28, 62–64, 81–95, 528) + FX3U/FX5U comparison. `map_address` understands byte.bit/B/W/D/:P/DB; `tools/validate_memory_map.py` PASS on 5/5 maps. PDF comparison matched 8 data groups. The manual does not specify DB number ranges → no DB region created.
 - [x] S23 package 3b: `siemens_s7_200_smart_memory.json` (37 model-specific regions, e01b21f7169d pp.67–76, 137–138, 865–907) + qualitative S7-1500 coverage from the Programming Guideline (fed04eaddbee pp.13–19, 61–66, 99). No S7-1500 System Manual is available, so I/Q/M ranges are unavailable. Validator PASS 6/6.
 - [x] S24 package 4: PID_Compact V2/V3, PID_3Step V2, PID_Temp (8a53125452ab pp.245–430) → `instructions/siemens_pid/` (3 instructions, 75 operands) + `error_codes/siemens_pid/` (57 ErrorBits). Added `get_error_code` to MCP. Validator PASS, all 57/57 error codes match the source.
 - [ ] Optional future package: PID basic functions (CONT_C/CONT_S/TCONT_*), functions 11.5–11.12 (Polyline, SplitRange, Ramp, Filter), S7-1500 Motion (9c929f5727b6).

### Phase 5.5 – Veichi VC/VH
 - [x] S25 package 1: 60 VC instructions (8d9225e42bea pp.70–107: chapters 5 and 6.1–6.2.8, through XCH) → `instructions/veichi_vc/`; +24 cross-reference rows (105 total), validator PASS, PDF comparison 6/60.
 - [x] S26 package 2: `memory_maps/veichi_vc_devices.json` (33 VC1S/VC1 regions, 8d9225e42bea pp.25, 31, 48–58, 341–342, 357–358): octal X/Y, T 100/10/1 ms, C 16/32 bit/high-speed, M/S/C/D retentivity per System block. No R or VC2/3/5 created (Planning). map_address filters VC1S/VC1 models; validator PASS 7/7.
 - [x] S27 package 3: 46 instructions 6.2.9–6.4.20 (DXCH → DEG, 8d9225e42bea pp.107–130): stack/FIFO/LIFO/WSFR/WSFL, 16/32-bit integer arithmetic, floating-point and trigonometric operations. Group has 106 records, 143 cross-reference rows, validator PASS, eval 100%.
 - [x] S28 package 4: 47 instructions 6.5.1–6.5.17, 6.6, 6.7, 6.8.1–6.8.8 (DTI → EROMWR, pp.130–158). Group has 153 records, 182 cross-reference rows, validator PASS, eval 100%.
 - [x] S29 package 5 (3 parallel Codex streams): 111 instructions: ATI/LCNV/RLCNV, PR/TKY, 6.9–6.23 (pp.137–263). Group has 264 records, covering all of chapters 5–6. Crossref 283 rows, validator PASS, eval 100%.
 - [x] Minor S27 correction (from Codex stream 2 cross-review): add flag numbers SM80/81/82 (pp.69, 344) for WSFR, DSUM, RSQT, POWER, DEG; add WSFR results D100–D109 and RSQT input 10000.2. (S30 stream A)
 - [x] S30: 65 VC error codes in `error_codes/veichi_vc/` (37 system codes from Appendix E pp.375–376, 19 Modbus codes from Appendix D p.374, 9 SD105/125/145 bits pp.361–365). Count matches the source tables. **5.5 complete.**

### Phases 5.6–5.9 – S30 (5 parallel Codex streams)
- [~] 5.6 Inovance: **SKIPPED by user decision on 2026-12-10** (do not download the manual or proceed; excluded from the remaining Phase 5 scope). Previous note: the library contains only 2 hardware guides (Easy320 40ed6fcc29a3, H3U-XA c4649808d19c, 77 pages total), with no instruction tables or soft elements. The H3U/Easy Programming Manual would need to be obtained before proceeding.
 - [x] 5.7 Omron package 1: 56 CP1E instructions (a06e9257be1d pp.41–68, LD → SETA/RSTA) `instructions/omron_cp1e/`; CP1H/CP1L memory map `memory_maps/omron_cp1_memory.json` (54e35e85ab3a, 14 regions), map_address accepts CIO/W/H/A/T/C/D/TR/IR/DR. Next package: SETB/RSTB p.69, Sequence Control, Timer/Counter, Comparison; CP1E memory map.
 - [x] 5.8 Panasonic package 1: 58 FP0R instructions (cf83f16babc5 pp.38–185: chapters 2–4 and comparisons 9.1–9.2) `instructions/panasonic_fp0r/`. Next package: 9.3 onward, chapters 5–8, 10 Transfer; FP0R memory map.
 - [x] 5.9 AutomationDirect package 1: 50 DL405 IBox instructions (a2e86730511d pp.10–119, ANSCL → NETWX) `instructions/automationdirect_dl405/` + 125 source ladder images. Next package: CTRIO p.120; DL405 V-memory table requires another manual.
 - [x] S31 (5 streams): Omron CP1E package 2: +108 instructions (pp.69–126 SETB/RSTB, sequence control, timer/counter, equality comparisons; pp.144–188 data movement/shift, ++/--), total 164. Remaining: comparisons pp.127–143, BCD inc/dec + symbol math pp.189–220, then conversion p.221 onward.
 - [x] S31: Panasonic FP0R package 2: +56 instructions (chapters 5–8, comparisons 9.3–9.9), total 114; memory map `memory_maps/panasonic_fp0r_devices.json` (37 C10–C32/T32/F32 regions), map_address accepts R10F/WR10/DT90000. Remaining: chapter 10 Transfer from p.201 onward.
 - [x] S31: AutomationDirect DL405 package 2: +50 IBox (CTRIO through the end, pp.120–240), total 100, **IBox manual coverage complete**. Remaining: basic instructions and DL405 V-memory require another manual (DL405 User Manual).
 - [x] S32 (5 streams): Omron CP1E package 3: +156 instructions, total 320. Includes 60 comparison-contact variants <>/</<=/>/>= (pp.124–126, all 72 variants); time comparisons/CMP/CPS/ZCP… pp.127–143; ++B/--B pp.189–193; binary addition and subtraction without carry pp.194–205; conversion/logic/special math pp.221–264. Remaining: subtraction with carry/BCD, multiplication, division pp.206–220; floating-point from p.265 onward.
 - [x] S32: Panasonic FP0R package 3: +52 instructions (chapter 10 Transfer 18, chapter 11 binary arithmetic 18, chapter 12 BCD 16; pp.201–318), total 166. Remaining: chapter 13 Data Comparison from p.319 onward.

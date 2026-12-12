# Notes by package/phase (verbatim transfer from CLAUDE.md, 2026-12-10)

## Structural adjustments 2026-12-07
- Extracted projects are located directly under `00_raw/21_PROJECTS/<project>/`. Refer to `packages.csv.extracted_to` to identify the package directory.
- `packages.csv.status=ZIP_DELETED`: the user deleted the ZIP. Retain the historical ZIP path, SHA-256, and extraction information for traceability. Do not treat this as missing documentation.


## Phase 3 – S05 completed (2026-12-07)
- `python tools/index_library.py --session S05`: split content by page, table of contents, and heading. Remove repeated header/footer lines at page boundaries when they meet the threshold. Create JSONL + SQLite FTS5. Do not rewrite unchanged inputs. Use `--rebuild` to rebuild. Only CLASSIFIED files transition to INDEXED. Exclude DUP/SKIP/OLD_REV.
- `python tools/search.py "TON timer" --vendor mitsubishi --family FX5`: offline keyword search. Filters: --vendor, --family (substring), --priority, --doc-type; --limit 5; --json for machine-readable output; --fts for advanced FTS5 syntax.
- Query terms are combined with AND by default. Use terminology from the documents (mostly English). This is not yet semantic search or automatic translation.
- Results include doc_id, source, page_start/page_end, section, and snippet. Page numbers are PDF page order (1-based) and may differ from printed book page numbers. Table-of-contents labels provide page-level context. Multiple entries on one page still require checking the chunk content.
- `python tools/evaluate_search.py`: 20 sample queries (expected document in the top 5), comparison against source-page content, and index consistency checks. Reports are in tracking/search_eval.json and tracking/index_report.json.
- Phase 4 was completed in S06. Next is Phase 5.1.


## Phase 4 – S06 completed (2026-12-07)
- Read `20_structured/schemas/LADDER_IR_SPEC.md` and `CONVERSION_RULES.md` before generating code. Draft 2020-12 schemas: ladder_ir, instruction, memory_map, error_code, module. The tool requires the Python package jsonschema.
- `tools/ladder_ir.py validate <file> [--schema <schema>]`: validate JSON and core semantics. `export <file> --out <folder>`: export the CODESYS Standard ST profile, FX3U IL mnemonics, PLCopen XML LD, and Siemens LAD descriptions.
- 3 examples in `30_templates/00_conformance/`: start_stop, on_delay, count_three. These are Phase 4 examples and do not count toward completion of the Phase 6 template group.
- `python tools/evaluate_ladder.py` → tracking/ladder_validation.json. `powershell -File tools/evaluate_ladder_xml.ps1` → tracking/ladder_xml_validation.json. Validated 107 software conditions + 3 XML files against the XSD. GX Works/CODESYS/TIA import/compile and real PLC operation have not been verified.
- The profile currently supports only NO/NC contacts, series/parallel, normal/set/reset coils, and TON/CTU. Structures outside this scope are rejected. FX3U timers T0–T191 use a 100ms time base. Preset values must not be rounded. Clearly document reset/cold-start assumptions and addresses in each example.
- The registry remains at 514 INDEXED. Do not mark items STRUCTURED automatically because only the schema exists so far. Next is Phase 5.1: IEC/CODESYS/PLCopen, one package of 40–60 instructions, or one memory-area/error-code table within the GOAL_MAP limits.


## Phase 5.1 – S07, first package completed (Phase 5.1 overall is not yet complete)
- 51 records in `20_structured/instructions/iec_61131_3_1996/`, entered in instructions_done.csv with verified=source_checked. Read the group README and tracking/s07_review_sample.json.
- `python tools/validate_knowledge.py --group iec_61131_3_1996` checks the schema, uniqueness, page sources, and PDF hashes. Do not promote items to target_tested automatically.
- The source is an excerpt from IEC 1996, not the current CODESYS signature. Do not mix the Phase 4 CTU profile with saturating PV and the IEC table's PVmax limit.
- Document 63b123cc9026 remains INDEXED, with a note that only part was extracted. Read the instruction-level checklist to avoid repeating work. Next package: remaining functions/type conversions, timers/counters, and CODESYS cross-checks, followed by PLCopen Motion.


### 15_CoDeSys maintenance – 2026-12-07
- The project is directly under `00_raw/15_CoDeSys/<repository>/`. Refer to packages.csv.extracted_to. The three outer ZIPs have been deleted, while the nested APPN0061 ZIP is retained. The five nested files have been extracted into a same-named directory beside the ZIP. Registry paths and the index have been synchronized. Knowledge progress remains S07: Phase 5.1 package 1.


## Phase 5.1 – S08 results
- The two packages now contain 91 records. Package 2 adds NE, BCD, 14 time signatures, timer/counter/RTC, 9 ST items, and 7 Motion blocks for axis reading.
- Read 20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md when switching between IEC and CODESYS profiles. Time overloads are distinguished by type. ST-specific structures use ST examples.
- Validate the iec_61131_3_1996 and plcopen_motion_part1_v2 groups with tools/validate_knowledge.py. Continue the Motion package for axis control and SoftMotion cross-checks according to GOAL_MAP.


## Phase 5.1 – completed at S09
- 131 records have been checked against their sources. Read 20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md for Motion interface differences.
- The source PDFs remain INDEXED with scope notes. The record-level checklist uses source_checked. The next phase is 5.2 Mitsubishi FX5.


## Phase 5.2 Mitsubishi FX5 – S10
- 48 Sequence items in 20_structured/instructions/mitsubishi_fx5/. Read 20_structured/instructions/S10_MITSUBISHI_FX5_SEQUENCE.md and check the checklist to avoid duplicates.
- Validate the mitsubishi_fx5 group with tools/validate_knowledge.py. The next package continues after PDF page 164. Verify that it uses the correct FX5 version.


## Phase 5.2 Mitsubishi FX5 – S11
- The two packages contain 107 items in 20_structured/instructions/mitsubishi_fx5/. Read 20_structured/instructions/S11_MITSUBISHI_FX5_SHIFT_COMPARE_DATA.md to use the correct pin order, result bits, and variants.
- Continue with comparison contacts, block comparisons, and binary addition/subtraction/multiplication/division according to GOAL_MAP. Use the checklist to avoid duplicate extraction.


## Phase 5.2 Mitsubishi FX5 – S12

- The three packages contain 167 items in 20_structured/instructions/mitsubishi_fx5/. Refer to 20_structured/instructions/S12_MITSUBISHI_FX5_COMPARE_ARITHMETIC.md for data types, parameter order, and destination areas.
- According to GOAL_MAP, continue with the missing arithmetic variants, word-level logic operations, and data processing. Use tracking/instructions_done.csv to avoid duplicate instructions.


## Phase 5.2 Mitsubishi FX5 – S13

- There are 227 FX5 items across four packages. Read 20_structured/instructions/S13_MITSUBISHI_FX5_WORD_LOGIC_CONVERSION.md for arithmetic destination types, BCD, and byte conversion.
- Continue according to GOAL_MAP. When extracting two-operand word-logic signatures, use a separate signature to distinguish them from the three-operand form in the checklist.


## Phase 5.2 Mitsubishi FX5 – S14

- Phase 5.2 is complete with 287 FX5 items across five packages. Read 20_structured/instructions/S14_MITSUBISHI_FX5_BIT_STANDARD_BLOCKS.md for Ladder/ST signatures and scope.
- In instructions_done.csv, a mnemonic may have two signatures. Use json_path as the record key and inspect the operands in the JSON when checking for duplicates. Next is Phase 5.3 according to GOAL_MAP.


## Phase 5.3 legacy Mitsubishi FX – S15

- The FX3U device table is in 20_structured/memory_maps/mitsubishi_fx3u_devices.json. Refer to 20_structured/memory_maps/S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md for timer increments, conversion of T to ST and C to LC, and latch behavior.
- Address bounds are stored as numeric values and displayed in the relevant radix. For example, the X/Y suffix 367 in octal corresponds to the value 247. Use the correct model manual when continuing with FX1S/FX1N/FX2N/FX2NC.


## Phase 5.3 legacy Mitsubishi FX – S16

- Phase 5.3 is complete. The FX1S, FX1N, and FX2N/FX2NC comparison table is in 20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md. The three adjacent JSON files record the M/S/T/C/D ranges and latch mechanisms.
- FX1S has T32–T62 with increments selected by M8028. FX1N separates the EEPROM area and uses capacitor backup. Read the source notes when checking retentive timers and fixed latch behavior on FX2NC.

## New sequence (finalized 2026-12-08) – see GOAL_MAP section 3A
- **Phase 8.0 completed in S17.** The `plc-library` MCP server (`tools/mcp_server.py`, registered in `.mcp.json`) has 4 read-only tools: `list_sources`, `get_instruction`, `map_address`, `search_manual`. Try it without Claude: `python tools/mcp_server.py call <tool> '<json>'`. The workflow skill is in `.claude/skills/plc-programming/SKILL.md`. When a new data group is added to `20_structured/`, the server reads it automatically. Update the `not_covered_yet` statement in `list_sources`.
- **Phase 7.0 completed in S18.** The `50_eval/eval_v0.json` test set (44 questions) is scored with `python tools/evaluate_eval.py`. The baseline score is in `tracking/eval_baseline.json`. Rerun the evaluation and compare against the baseline after every search change. Do not modify answers to improve the score. Conclusion: **Phase 3.1 is needed** (`search_manual` cannot find results in Vietnamese. Instruction records lack English aliases/synonyms). The next package is Phase 3.1.
- **Phase 3.1 completed in S19.** Policy: users speak Vietnamese, while the agent searches using English terminology/mnemonics. `tools/build_aliases.py` generates `20_structured/instructions/aliases_en.json` (English aliases taken from source manuals, with doc_id + page). **Rerun this script after every Phase 5 package that adds instruction records**, then run `evaluate_eval.py`. Eval assisted 100% (`tracking/eval_s19.json`).

## Phase 5.4 Siemens – S20 package 1
- 56 S7-1200 instructions in `20_structured/instructions/siemens_s7_1200/` (read the group README). Cross-reference IEC ↔ FX5 ↔ S7-1200 in `20_structured/crossref/instruction_equivalents.json`. Add rows to this file in subsequent packages, using only IDs that actually exist.
- Codex workflow to reduce token usage: Claude writes the prompt (page scope, schema, permitted files) → `codex.exe exec -C <repo> -s workspace-write -o <out> - < prompt` (the version in the VS Code `openai.chatgpt` extension) → Claude reruns the validator on the actual repository, cross-checks ≥10% of records against the PDF, then runs `build_aliases.py` and `evaluate_eval.py`. The Codex sandbox cannot read `library.db`.
- `validate_knowledge.py` accepts symbolic mnemonics (=, <>, >=…). S21 package 2: add 46 instructions from chapters 8.6–8.10, bringing the group to 102 records. Next package: S7-1200 memory areas (I/Q/M/DB, retentive) → `20_structured/memory_maps/`.
- Original order: **Phase 7.0**: run an early evaluation with 30–50 questions, including Vietnamese questions. Next, **Phase 3.1** Hybrid search, only if the evaluation requires it. Return to Phase 5.4 Siemens last.
- Do not build GraphRAG/graph DB or a separate agentic framework. Do not let AI write knowledge before validation and user approval.

## Phase 5.4 Siemens – S22 package 3 (memory areas)
- The `20_structured/memory_maps/siemens_s7_1200_memory.json` table (`addressing: byte_bit`, start/end are **byte addresses**). Read `S22_SIEMENS_S7_1200_MEMORY_AREAS.md` for system/clock memory, retentive areas, and comparison with FX3U/FX5U.
- `map_address` accepts I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1 (with or without `%`). There is no DB/L region because the manual does not specify a range. Validate all memory-area tables with `python tools/validate_memory_map.py`.

## Phase 5.4 Siemens – S23 package 3b
- `siemens_s7_200_smart_memory.json`: regions use `addressing: element` for T/C/HC/AC (start/end are element numbers). `map_address` filters by model (e.g. family "SR30"). Read `S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md`: SR30 has VB12287 (E.5) and VB12281 (Retentive Ranges). S7-1500 has qualitative differences only.
- Secondary agent: use Codex only (user decision finalized 2026-12-08).

## Phase 5.4 Siemens – S24 package 4 (PID)
- Instructions in `20_structured/instructions/siemens_pid/` (PID_Compact V2/V3, PID_3Step V2, PID_Temp). Error codes are in the new directory `20_structured/error_codes/siemens_pid/` (57 ErrorBits, one file per code, following error_code.schema). Validate with `python tools/validate_knowledge.py --group siemens_pid --kind error_code`.
- MCP has a fifth tool, `get_error_code`. The server automatically reads new error-code groups placed in `error_codes/<group>/`.

## Phase 5.5 Veichi VC – S25 package 1
- 60 instructions in `20_structured/instructions/veichi_vc/` from 8d9225e42bea pp.70–107 (chapter 5 and 6.1–6.2.8, through XCH). Read the group README. The manual contains IL/LD only, no ST. The soft-element table has merged cells. Read the operand constraints.
- Next package: add the VC soft-element table (chapter 3) to `memory_maps/`, then continue with instructions from DXCH (p.107).

## Phase 5.5 Veichi VC – S26 package 2
- The `20_structured/memory_maps/veichi_vc_devices.json` table contains VC1S/VC1 only. Pass the model to the `map_address` family (e.g. "VC1S"). X/Y are octal. Read `S26_VEICHI_VC_SOFT_ELEMENTS.md` for T time bases, C types, Saving Range, and manual discrepancies. There are no R/VC2/3/5 regions.

## Phase 5.5 Veichi VC – S27 package 3
- veichi_vc has 106 instructions (through 6.4.20 DEG, p.130). 32-bit instructions (D…) and real-number instructions (R…) are separate records. The manual has misprints in the SQT/DIV error conditions and the DMUL example. Read the constraints before use. Next package: 6.5 Value conversion (p.130).

## Phase 5.5 Veichi VC – S28 package 4
- veichi_vc has 153 instructions (through 6.8.8 EROMWR, p.158). FROM/TO/DFROM/DTO are only for VC2/VC3/VC5. Shared flag numbers: Zero SM80, Carry SM81, Borrow SM82 (pp.69, 344). SM85 selects ASCII mode.
- A second Codex stream can run in parallel with `-s read-only` for cross-checking (no repository writes). Run only one repository-writing stream.

## Phase 5.5 Veichi VC – S29 package 5
- veichi_vc has 264 instructions, covering all of chapters 5–6 (through 6.23, p.263). The 6.16 comparison contacts are veichi_vc_ld_cmp/and_cmp/or_cmp (with ldd/ldr…). veichi_vc_ld/and/or are basic contacts. Many instructions are only for VC2/VC3/VC5.
- For parallel Codex write streams, divide the scope so it does not overlap. Each stream creates its own files and writes shared contributions to tracking/_parallel/. Claude merges them, renames duplicate files, validates, and then deletes the temporary directory.

## Phase 5.5–5.9 – S30 (5 parallel Codex streams)
- Veichi Phase 5.5 completed: added 65 codes under `error_codes/veichi_vc/`. New instruction groups `omron_cp1e` (56), `panasonic_fp0r` (58), `automationdirect_dl405` (50, source images in `figures/`). The `memory_maps/omron_cp1_memory.json` table covers CP1H/CP1L. map_address accepts Omron addresses (CIO 0.00, W5.03, D200, T0000; family "CP1H"/"CP1L").
- Mnemonics containing symbols (ST/, OR↑, ST=) are separate records. get_instruction prioritizes exact-string matches. No Inovance instruction manual is in the repository yet.
- For 5 parallel streams, assign one vendor/directory to each stream. Run the validator with `--no-report`. Claude merges `tracking/_parallel/` into instructions_done.csv, crossref, and `tracking/sNN_review_sample.json`, then deletes the temporary directory. Check that no source files point to `_parallel` before deleting it.

## Phase 5.7–5.9 – S31 package 2
- omron_cp1e has 164 instructions, panasonic_fp0r has 114 instructions + `memory_maps/panasonic_fp0r_devices.json` (map_address: R10F = word 10 bit F, family "FP0R"/"C32"/"T32"), and automationdirect_dl405 has 100 IBox instructions (manual completed). Record the stopping point in each group README and GOAL_MAP.
- Codex on Windows often turns "–" into "?". After each batch, grep `[0-9A-Za-z]\?[0-9A-Za-z]` in 20_structured and fix the results. When merging crossref, append only the new notes because multiple streams may extend the same row.

## Phase 5.7–5.8 – S32 package 3
- omron_cp1e has 320 instructions (all 72 comparison contacts, time comparison =DT…, conversions/logic through p.264), and panasonic_fp0r has 166 instructions (through the end of chapter 12). FP0R records distinguish signatures by the F number (e.g. panasonic_fp0r_f32_div). get_instruction searches for mnemonic "F32" with family "FP0R".
- W480 is not in the repository, so there is no CP1E memory-area table yet. Consolidated review is in tracking/s32_review_sample.json.

## Phase 6.1 – S33 basic templates
- 6 templates in `30_templates/G01_basic/` (read the group README). Edit only `program.ladder.json`, then run `python tools/ladder_ir.py export <json> --out <folder>`. Do not manually edit generated files.
- Checks: `python tools/evaluate_templates.py --group G01_basic` (test cases in testcases.json run against the ST and IL models) and `powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G01_basic -Expected 6 -ReportPath tracking\template_xml_validation.json`. Checklist is in tracking/templates_done.csv (software_checked).
- Conventions: StopOK/OverloadOK are TRUE when healthy. Stop has priority. Mutually exclusive loads must have hardwired interlocking. The core_scan_v1 profile has no edges, comparisons, or arithmetic. Extend Ladder-IR first if a template needs those features.

## Phase 6.2 – S34 timer/counter templates
- 10 templates in `30_templates/G02_timer_counter/` (read the group README). Checks: `python tools/evaluate_templates.py --group G02_timer_counter` and `evaluate_ladder_xml.ps1 -Folder 30_templates\G02_timer_counter -Expected 10 -ReportPath tracking\template_xml_validation_g02.json`.
- Parallel streams use `evaluate_templates.py --only <id...> --no-report`. Build the rising edge with a memory bit from the previous scan. Build the off-delay with TON. Traffic lights are for training/bench simulation only.
- Codex may refuse topics that sound "sensitive" (traffic lights). State the training context and safety limits clearly in the prompt.

## Phase 6.3 – S35 sequential templates
- 8 templates in `30_templates/G03_sequence/` (read the group README). Checks: `python tools/evaluate_templates.py --group G03_sequence` and `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence -Expected 8 -ReportPath tracking\template_xml_validation_g03.json`.
- Build steps with one-hot bits using SET for the next step and RST for the current step. Include Idle and a step timeout → latched Alarm. Phase 6.4 Analog requires extending Ladder-IR (comparisons/arithmetic) first.
- The Omron CP1E Software User's Manual is newly in NEW status. Extract → classify → index it before creating the CP1E memory-area table.

## Ladder-IR analog_v1 – S36 (infrastructure for Phase 6.4)
- Schema 1.1, `"profile":"analog_v1"`: INT/DINT/REAL, compare, move, math, convert, LIMIT. Read `20_structured/schemas/ANALOG_V1_NOTES.md` before writing analog templates. The three examples `30_templates/00_conformance/analog_*` are infrastructure checks and do not count as Phase 6.4 templates.
- FX3U: temporary areas D7000–D7999 and M7000–M7679 are reserved for the exporter. Maximum 226 REAL comparisons per rung. REAL→INT/DINT truncates toward 0 (the manual contradicts itself on pp.519–520, so this needs PLC verification). Do not use REAL EQ/NE. Every DIV must have EN protection against a zero divisor.
- Checks: `evaluate_ladder.py` (151), `evaluate_templates.py --group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`. Review is in tracking/s36_review_sample.json.
- Codex through the codex-chatgpt-web bridge in Automation mode: `-m chatgpt-web/gpt-6-sol -c model_reasoning_effort=xhigh`. Maximum 5 concurrent browser sessions. Long streams may fail during context compaction, so split the scope into small parts and record results incrementally.

## Phase 6.4 – S37 analog templates
- 9 templates in `30_templates/G04_analog/` (read the group README). Checks: `python tools/evaluate_templates.py --group G04_analog` and `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G04_analog -Expected 9 -ReportPath tracking\template_xml_validation_g04.json`.
- Raw-value ranges are assumptions specific to each template (e.g. FX5 analog board 4–20 mA → 0..3200). Sampling intervals are built with self-resetting TON timers. Effective Ts is recorded in each template README. PI is an educational example. Real equipment uses FNC88/PID_Compact.
- `60_index/library.db` was rebuilt in S37 (it is not in Git). The Codex sandbox cannot read the DB. Provide doc_id + page in the prompt, or have Codex read `10_processed/text/<group>/<doc_id>.md` (with `<!-- page: N -->` markers).


## Phase 6.5 – S38 Modbus templates
- 8 templates in `30_templates/G05_comm/` (read the group README). Ladder-IR has no communication instructions. The templates are application layers around an abstract driver (Drv* inputs/outputs). The manually written `vendor_comm.md` (not generated by the exporter) maps these to ADPRW/MB_MASTER/MB_CLIENT/MB_SERVER… with doc_id + page. Req level/pulse contracts differ by template.
- Checks: `python tools/evaluate_templates.py --group G05_comm` and `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G05_comm -Expected 8 -ReportPath tracking\template_xml_validation_g05.json`. There is no CODESYS Modbus source in the repository yet.
- When merging Codex templates_done_rows, verify that the codesys column is program.plcopen.xml.

## Phase 6.6 – S39 VFD templates
- 8 templates in `30_templates/G06_drive/` (read the group README). Abstract VFD adapter (DrvRun/DrvRev/FreqRef 0.01 Hz/FaultReset ↔ DrvRunning/DrvFault/FreqOut/CommOK). The manually written `vendor_drive.md` maps to FR IVDR/IVCK, USS_Drive_Control/USS_CTRL, VC MODRW, and MD800.
- Veichi, Inovance, and G120 bits/registers/scaling do not yet have VFD manuals in the repository. Control/status word weights in the templates are simulations only. Checks: `python tools/evaluate_templates.py --group G06_drive` and `evaluate_ladder_xml.ps1 -Folder 30_templates\G06_drive -Expected 8 -ReportPath tracking\template_xml_validation_g06.json`.
- Template READMEs must not point to `tracking/_parallel/` (deleted after merging). Point to `tracking/sNN_review_sample.json` instead.

## Phase 6.7 – S40 Motion templates
- 8 templates in `30_templates/G07_motion/` (read the group README). Abstract PLCopen-style axes (Ax*Exec remains active until Done/Error/Aborted, then drops for ≥1 scan). The manually written `vendor_motion.md` maps to MC_*/SoftMotion, FX DSZR/ZRN/PLSV/DRVI/DRVA, S7-1200 PTO, and Veichi VC/VC5. There is no Inovance Motion manual yet.
- Checks: `python tools/evaluate_templates.py --group G07_motion`, XSD `-Folder 30_templates\G07_motion -Expected 8 -ReportPath tracking\template_xml_validation_g07.json`, and **`python tools/mutate_templates.py --group G07_motion`** (remove each contact on a command coil in turn. Every surviving mutation must have an equivalent rationale in the review).
- Do not trust mutation counts reported by Codex. A stream may select easy mutations, or a harness crash may be counted as "caught". Always measure independently with mutate_templates.py.

## Phase 6.8 – S41 system templates
- 9 templates in `30_templates/G08_system/` (read the group README): alarm, first-out, Off/Manual/Auto, simplified state machine, recipe load/edit, run hours, startup counter, pump alternation. The profile is not retentive. Values that must be retained pass through Restore* ports + the latch/retentive area described in `vendor_system.md`.
- Checks: `python tools/evaluate_templates.py --group G08_system`, XSD `-Folder 30_templates\G08_system -Expected 9 -ReportPath tracking\template_xml_validation_g08.json`, and **`python tools/mutate_templates.py --group G08_system --all --targets ".*"`** (`--all` mutates set/reset coils, move, math, and removes comparisons). Equivalent rationales are in tracking/s41_review_sample.json.
- The ChatGPT bridge often interrupts streams ("no activity 600 s", "model at capacity"). Products already saved to disk remain usable. Require each stream to write notes at startup and after every small batch.

## Phase 8.1 – S42 (MCP has 8 tools)
- New tools: `get_template` (search Vietnamese/English templates and retrieve ST/IR/IL/XML/Siemens/testcases), `validate_code` (schema + path-aware semantics, lint `tools/plc_lint.py` L001–L012, run testcases on the ST + FX3U IL models; MCP hides lint info by default), and `convert_ladder` (IR → 4 formats, with format_note/warnings). Modules: `tools/plc_io.py` (shared), `plc_templates.py`, `plc_lint.py`, `plc_validate.py`, `plc_convert.py`. Each module has `--self-test`.
- Regression: `python tools/evaluate_mcp_tools.py` (274 checks, about 2.5 minutes) → tracking/mcp_tools_eval.json. Rerun after changing a tool, template, or exporter. Sample files on disk use CRLF (autocrlf), while the repository stores LF. Compare contents after normalizing line endings.
- Current template lint reports 62 warnings, all explained in tracking/s42_review_sample.json. Run `python tools/plc_lint.py --all-templates` when adding templates. Handwritten ST has not yet been checked (Phase 7.3). washing_machine takes about 36 s per validation.
- `60_index/` was lost again and rebuilt in S42. If search_manual reports a missing DB, run `python tools/index_library.py --session Sxx --rebuild`.
- Through the Codex bridge, gpt-6.2-sol accepts only effort `high`. Do not kill streams midway. Browser tabs remain occupied (maximum 5). Start streams concurrently (user decision finalized 2026-12-09, no stagger required).

## Phase 6.9 – S43 integrated project templates
- 5 bench-scale projects in `30_templates/G09_projects/` (read the group README), redesigned from Project_01–05 in `00_raw/21_PROJECTS/`: conveyor, tank level, DOL motor + HMI, 14-step pneumatic pick-and-place, PI + VFD pump station. Each template has a manually written `vendor_project.md` and a "Differences from original" section.
- Checks: `python tools/evaluate_templates.py --group G09_projects`, XSD `-Folder 30_templates\G09_projects -Expected 5 -ReportPath tracking\template_xml_validation_g09.json`, `python tools/mutate_templates.py --group G09_projects --all --targets ".*"` (pick_place takes about 25 minutes). Equivalent rationales are in tracking/s43_review_sample.json.
- When adding templates, update the template counts in `tools/plc_templates.py --self-test` and `tools/evaluate_mcp_tools.py` (currently 71, or 77 including conformance), then rerun the harness (289).
- Codex streams often leave the mutation step unfinished for large templates. Claude must measure it independently. Repeating the measurement this time exposed 2 test gaps.

## Phase 6.10 – S44 textbook-based project templates
- 5 projects in `30_templates/G10_textbook_projects/` (read the group README): permissive reversing motor, ultrasonic hopper, trash-rack cleaning, temperature-flow cascade, ratio control. Sources are concepts from PLC Handbook (6a68d631c972) and Lessons (22256a8f4e25), with no ready-made Ladder programs. The README has a "Additional design beyond the book" section. **Phase 6 is complete.**
- Checks: `python tools/evaluate_templates.py --group G10_textbook_projects`, XSD `-Folder 30_templates\G10_textbook_projects -Expected 5 -ReportPath tracking\template_xml_validation_g10.json`, `python tools/mutate_templates.py --group G10_textbook_projects --all --targets ".*"`. Equivalent rationales are in tracking/s44_review_sample.json.
- Template counts in `plc_templates.py --self-test` and `evaluate_mcp_tools.py` are currently 76 (82 including conformance). Harness 304.
- Codex sometimes exits immediately with only a "plan" or "not executed". Rerun with the opening line "EXECUTE NOW using the tools". Keep the prompt outside `tracking/_parallel` if it may need to be reused.

## Phase 7.1–7.3 – S45 (5 Codex streams)
- `40_rules/` (SAFETY, NAMING, PROGRAM_STRUCTURE, CODE_OUTPUT_CHECKLIST, `rules.json` with 60 rules): validate with `python tools/validate_rules.py`. Rules without PDF sources are marked `repo_convention`.
- Eval: `50_eval/eval_v1.json` (84 questions; new baseline in tracking/eval_baseline.json, v0 baseline retained in eval_baseline_v0.json; `evaluate_eval.py --eval 50_eval/eval_v1.json`, limit expanded to 150 questions). Code tasks: `50_eval/code/ce01–ce30` (task.json + testcases.json + reference.ladder.json), scored with `python tools/evaluate_code_eval.py [--answers <folder>] [--mutate-check]` (reference 30/30, mutations caught 88/103). Question B37 (search_manual, Input_PER) is a genuine retrieval bug and remains unfixed.
- Handwritten ST: `tools/st_parser.py` + `tools/st_interp.py` (CODESYS Standard subset; `--check-templates` 82/82 templates, 941 cases match the previous model). `validate_code` (MCP) accepts `st_code` + `interface`. User-defined FBs, arrays, and RETAIN are not yet defined.
- Added lint rules L013–L024 (97 warnings/0 errors across 82 templates; 32 L018 warnings are unused interface outputs, reviewed in tracking/s45_review_sample.json) and `tools/plc_property.py` (exhaustive/fuzz testing: mutex, stop, oscillation, jam, determinism). Harness `evaluate_mcp_tools.py` 304/304.
- Stream prompts are kept in `tracking/_prompts_s45/`. Remaining work: 7.4 (knowledge_issues.csv + review cycle), Phase 8.2.

## Phase 8.2 – S45b (end-to-end measurement)
- The agent (Codex acting as the agent and receiving questions only) answered 84 eval_v1 questions: average score 0.972 (instruction 0.992; address 0.96; cross 0.943; manual 1.0; code 0.964), with doc_id citations in 81/84 answers. Results are in tracking/eval_e2e_s45.json. Low-scoring questions (A05, A10, C01, K05) were mostly due to strict automatic grading (K05 used SM412 instead of TON, A05/C01 cited a different manual from the gold answer). 30 code tasks: Ladder 232/232 cases, ST 30/30. The tasks are still easy (variants of existing templates), so this is only a weak indicator.
- Improvements from agent notes: `mcp_server.py call <tool> @file.json|-`; `search_manual` returns `fallback` when the DB cannot be opened; ST `validate_code` accepts `interface` as a list of {name,type,role}; the ST grader checks only names/types against variables declared in ordinary VAR blocks; plc_validate self-test updated to 76 templates.
- Codex run pattern: maximum 5 ChatGPT Web tabs, launched concurrently. If a stream exits midway with "model at capacity", rerun the missing part in a separate file (T1b…). Remaining: 7.4 and a more difficult code task set.

## Phase 7.4 – S46 (controlled knowledge-update cycle)
- Issue log `tracking/knowledge_issues.csv` (`python tools/knowledge_issues.py ingest-eval|ingest-agent-notes|ingest-findings|list|show|set-status|report|check`; causes: missing_data/wrong_data/retrieval; 61 issues, 57 OPEN). Audited 170 records against PDFs (D 80, E 90): 32 findings (including source citations that had been checked), saved in `tracking/audit_s46/`. B37 (retrieval) remains OPEN.
- Knowledge corrections: propose JSON according to `20_structured/schemas/knowledge_proposal.schema.json` → `python tools/apply_proposal.py validate|plan|apply|revert` (apply only when `tracking/approvals.csv` contains a HUMAN approval row; revert if validation fails; log to `knowledge_changes.csv`). AI must not write approvals.
- Verification levels: `python tools/verification_levels.py check|report|promote`. Promote to `target_tested` only when evidence exists in `tracking/evidence/` (schema evidence.schema.json) and has been checked by a person. Current counts: 1373 source_checked instructions, 79 software_checked templates, 0 target_tested.
- All 32 audit findings were approved by the user and applied (S46), VERIFIED. B37 WONTFIX (the check was written incorrectly). The Lessons file was split in `00_raw/20_TEXTBOOKS/_split_lessons/` (`tools/split_pdf.py join`). Citations still use doc_id 22256a8f4e25 + original-file page numbers. Limitations: approvals do not yet include proposal hashes. Transactions have not been tested separately for memory maps/ladder/error codes/rules.

## S20 – 2026-12-08 – Phase 5.4 Siemens S7-1200, package 1

- Codex extracted 56 records into 20_structured/instructions/siemens_s7_1200/ from S7-1200 System Manual V4.6 (2858fe1bb0a9, PDF pp.193–224): bit logic 18, timer 12, counter 3, comparison 10, math 13. Added a group README, cross-reference table 20_structured/crossref/instruction_equivalents.json (56 IEC ↔ FX5 ↔ S7-1200 rows, all IDs exist), and 56 rows in instructions_done.csv (S20, source_checked).
- Updated validate_knowledge.py: mnemonics beginning with symbols (=, <>, >=…) do not need a preceding \b, only protection against matching a different operator. Tested that ">" does not match ">=". Five existing groups still PASS. This enabled adding 6 comparisons on p.214.
- Review: validator passed 56/56 PASS on the actual repo. Independently checked 6/56 (11%) against PDF text (TONR, CTD, LIMIT, IN_RANGE, MOD, TOF). Data types, pins, and semantics matched. NO/NC contacts and normal/inverted coils remain omitted because they are graphical LAD symbols.
- English aliases 428/474. Eval remains assisted 100%. Weakness: "retentive on-delay timer" does not return TONR in the top 3 because the manual calls it a "time accumulator". Updated Siemens coverage in mcp_server list_sources.
- Next: Phase 5.4 package 2 – S7-1200 chapters 8.6–8.10 (move, conversion, program control, word logic, shift/rotate) starting on p.227.


## S21 – 2026-12-08 – Phase 5.4 Siemens S7-1200, package 2

- Codex extracted 46 records from 2858fe1bb0a9 pp.227–302 (chapters 8.6–8.10): data_transfer 6, conversion 7, program_control 11, SCL instructions 9, word_logic 9, shift 4. The siemens_s7_1200 group now has 102 records. README adds Package 2 and the list of items not extracted (Serialize, SCATTER/GATHER, PEEK/POKE, Variant, Array, legacy, SCL conversion table 8.7.2, ENDIS_PW). Added 25 cross-reference rows (81 total) and 46 S21 checklist rows.
- Review: validator passed 102/102 PASS on the actual repo. All cross-reference IDs exist, the checklist has no duplicates and covers every record. Independently checked 6/46 (13%) against the PDF: SCALE_X, NORM_X, ROUND (10.5→10), UMOVE_BLK, SHR (N: USInt, UDInt), and DECO all matched.
- Aliases 474/520. Eval remains assisted 100%. Search weaknesses: "block move uninterruptible" does not return UMOVE_BLK in the top 3; "jump to label" returns GOTO before JMP.
- Next: Phase 5.4 package 3 – S7-1200 memory areas (I/Q/M/DB, addressing, retentive).


## S22 – 2026-12-08 – Phase 5.4 Siemens S7-1200, package 3 (memory areas)

- Codex created memory-area table 20_structured/memory_maps/siemens_s7_1200_memory.json from 2858fe1bb0a9 pp.25–28, 62–64, 81–95, and 528. The table has 6 regions: I and Q each cover 0–1023 bytes; I:P is read-only; Q:P is write-only; M is 0–4095 for 1211C/1212C and 0–8191 for 1214C/1215C/1217C. System/clock memory, retentive budgets (14336 B from V4.5, 10240 B with V4.x), and HSC ID1000–ID1020 are recorded in constraints. Vietnamese summary with FX3U/FX5U comparison is in S22_SIEMENS_S7_1200_MEMORY_AREAS.md.
- memory_map schema adds optional `addressing` field (suffix|byte_bit). mcp_server.map_address handles I0.0, %Q1.7, IW64, MD20, I0.3:P, and DB5.DBX2.1, validates bit range 0–7 and W/D boundary overflow, and returns `parsed`. Claude adds a suggestion when `M100` is entered for S7 (M100.0/MB100 is required). New tool tools/validate_memory_map.py.
- Review: validate_memory_map PASS 5/5 maps. The two warnings at 4095/8191 are bounds inferred from capacities of 4096/8192 bytes. Independently checked 8 groups of figures against PDF text (I/Q/M capacities, retentive, system-memory bits, clock frequencies, timer/counter sizes p.28, :P permissions pp.89–90, HSC p.528), and all matched. Retested 14 map_address cases, including Mitsubishi X17/D200/M100 regressions. Eval assisted 100%, validate_knowledge siemens PASS 102/102. Results in tracking/s22_memory_map_validation.json.
- Did not create DB region (manual does not specify DB number ranges) or L (symbolic access only: 16 KB for cycle, 6 KB per interrupt thread). The manual also does not specify default onboard addresses by CPU or Word/DWord byte order. Not tested in TIA Portal or on a PLC. Registry status unchanged, document remains INDEXED.
- Next: package 3b, S7-1500/S7-200 SMART memory-area differences, or optional package 4 (PID_Compact/Motion), according to GOAL_MAP.


## S23 – 2026-12-08 – Phase 5.4 Siemens, package 3b (S7-200 SMART memory areas, S7-1500 differences)

- Codex created 20_structured/memory_maps/siemens_s7_200_smart_memory.json with 37 regions, sourced from e01b21f7169d pp.20–21, 67–76, 137–138, 248, 358–360, 757–791, 865–893, 904–907. Contents: I/Q 0–31, PROFINET 128–1151 and I-Device 1152–1279 for SR/ST; V by model (8191/12287/16383/20479); M, S 0–31; L 0–63; AIW/AQW 0–110 at even bytes, SR/ST only; SM ranges with read-only and read/write access; T by type and resolution; C0–255; HC0–3 (CR) or HC0–5 (SR/ST); AC0–3. Schema adds `addressing: element` at region level. map_address accepts V/SM/S/L/AIW/AQW and T/C/HC/AC, filtered by model.
- Only the S7-1500 Programming Guideline (fed04eaddbee) is available, so no JSON was created. S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md records qualitative differences: BOOL by byte, Little-Endian in optimized blocks, global DB instead of M, access-speed order, retain (table 3-7). Claude added retentive capacities of 1511/1513 88 kByte, 1515/1516 472 kByte, 1518 768 kByte (p.64). This file includes a comparison table for SMART ↔ S7-1200 ↔ FX3U ↔ IEC.
- Review: validate_memory_map PASS 6/6. Ran 19 map_address cases, including S7-1200/Mitsubishi regressions. Compared against the PDF: VB12281 in the Retentive Ranges table p.138 differs from VB12287 in E.5 (discrepancy within the manual, recorded); PROFINET I128.0–I1151.7 (p.906); I is writable because the OUT pin accepts IB/IW (p.227); 3 S7-1500 points (pp.14, 15, 64). Eval assisted 100%.
- Tested two additional independent extraction agents. OpenCode/AgentRouter matched Codex on all ranges but got I access rights wrong (marked `read`). freellmapi returned 503/502/429 errors, while gpt-oss-120b output was truncated and contained an incorrect claim. The user decided to use Codex only.
- Next: optional package 4 (PID_Compact 8a53125452ab or S7-1500 Motion), or move to Phase 5.5 according to GOAL_MAP. S7-1500 needs the System Manual added to create an address table.


## S24 – 2026-12-08 – Phase 5.4 Siemens, package 4 (PID_Compact / PID_3Step / PID_Temp)

- Codex extracted from 8a53125452ab (PID Control Function Manual, pp.245–430) into the new group 20_structured/instructions/siemens_pid/: 3 instruction records with 75 operands (PID_Compact V2/V3 21, PID_3Step V2 28, PID_Temp 26), including State/Mode tables, ErrorAck/Reset/ActivateRecoverMode, and SCL + LD examples. Skipped V1, detailed static tags, tuning through the TIA UI, PID basic functions, and functions 11.5–11.12. Added 3 S24 rows to instructions_done.csv.
- New knowledge directory 20_structured/error_codes/siemens_pid/ contains 57 ErrorBits codes: PID_Compact 16 (pp.277–279), PID_3Step 18 (pp.336–338), PID_Temp 23 (pp.422–424), including code 0000_0000 (info). validate_knowledge.py adds `--kind error_code`. MCP adds a fifth tool, `get_error_code`, which accepts 16#/0x/space-separated formats and splits combined codes into component bits.
- Review: validation PASS for 7 groups (5 existing instruction groups, siemens_pid instructions and error codes). Compared the code list with source tables: 57/57, none missing or extra; these pages do not mix in Warning tables. Compared 6/54 nonzero codes (11%) and 9 PID_Compact Input pins against p.261, all matched. Tested get_error_code: one code, combination 0003, common code 0001 returns 3 blocks, code 2000 applies only to PID_3Step, nonexistent code returns suggestions. Aliases 477/523; eval assisted 100%.
- No PID cross-reference rows added because IEC/FX5 groups have no PID records yet. SCL/LD examples have not been compiled in TIA Portal.
- Next: optional remaining Phase 5.4 packages (PID basic functions, functions 11.5–11.12, S7-1500 Motion), or move to Phase 5.5 according to GOAL_MAP.


## S25 – 2026-12-08 – Phase 5.5 Veichi VC, package 1

- Codex extracted 60 instructions from 8d9225e42bea (VC Series Micro-PLC Programming Manual) pp.70–107 into the new group 20_structured/instructions/veichi_vc/. By section: contact logic 26, main control 2, SFC 5, timer 4, counter 3, program flow 12, data transmission 8 (through XCH, section 6.2.8). The manual contains only IL and LD, so examples use verbatim IL and LD. Added 60 S25 rows to instructions_done.csv. Updated instruction_equivalents.json with 23 revised rows and 24 new rows, 105 total.
- Review: validation PASS for 7 groups. Codex did not modify tools/. Independently checked 6/60 records against the PDF: TON (stops at 32.767, main program only), TONR (retains value when OFF), CTU (C0–C199), FOR, CJ (labels 0–127), BMOV. All matched. All 261 cross-reference IDs exist. Aliases 537/583. Eval assisted 100%.
- Limitations: merged cells in the "Applicable soft element" table mean the soft-element list for some operands may be incomplete. This is noted in the records. T time base will be covered in package 2 (soft-element table). Search weakness: filtering by VC for "retentive timer" does not return TONR in the top 3. Claude updated the not_covered_yet entry in mcp_server.
- Next: Phase 5.5 package 2, VC soft-element table (chapter 3 pp.47–58), then package 3 with instructions from DXCH (p.107) and 6.3 arithmetic.


## S26 – 2026-12-08 – Phase 5.5 Veichi VC, package 2 (soft-element table)

- Codex created 20_structured/memory_maps/veichi_vc_devices.json (addressing suffix, 33 regions) from 8d9225e42bea pp.25, 31, 48–58, 341–342, 357–358. Octal X/Y: VC1S X0–X47/Y0–Y27, VC1 X0–X177/Y0–Y177. M0–2047, LM0–63, SM0–511 (split into groups), S0–19/S20–1023, T0–209 100 ms/T210–251 10 ms/T252–255 1 ms, C0–199 16-bit/C200–235 32-bit/C236–255 (VC1S) or C236–263 (VC1) high-speed, D0–7999, V0–63, Z0–15, SD0–511 (split into groups). M/S/C/D retention is configurable (System block), while T is nonretentive on VC1S/VC1. Did not create R (VC1S shows "/") or VC2/3/5 (Planning). Added S26_VEICHI_VC_SOFT_ELEMENTS.md, including a comparison table for Veichi ↔ FX3U ↔ S7-200 SMART ↔ S7-1200. mcp_server: map_address filters suffix maps by VC1S/VC1 model; updated not_covered_yet. Test results are in tracking/s26_memory_map_validation.json (39 cases).
- Review: validate_memory_map PASS 7/7. Ran 14 map_address cases: X47/X50 VC1S, X8 (radix error), T209/T210/T252, C236/C263 VC1, C263 VC1S (empty), R0 (empty), and X17/I0.0/VD100/T37 regressions. Compared PDF pp.48–49, 51–52: X/Y ranges, T/C groups, and T note "power outage for VC2/3/5 only". All matched.
- Manual discrepancies recorded: VC1S states 36 inputs, but X0–X47 provides 40 addresses. VC1 lists C0–C255 on p.25 but C0–C263 on p.49, and the map uses C263. VC3 SD0–SD1024 appears in the Planning column.
- Next: Phase 5.5 package 3, instructions from DXCH (6.2.9, p.107) and 6.3 arithmetic (pp.111–120).


## S27 – 2026-12-08 – Phase 5.5 Veichi VC, package 3 (DXCH → DEG)

- Codex extracted 46 instructions from 8d9225e42bea pp.107–130 into 20_structured/instructions/veichi_vc/, covering 6.2.9–6.2.14 (DXCH, PUSH, FIFO, LIFO, WSFR, WSFL: 6 instructions), 6.3 integer ADD→DSUM (20), and 6.4 real RADD→DEG (20). The group has 106 records. Added 46 S27 rows to instructions_done.csv. instruction_equivalents.json increased to 143 rows. Results are in tracking/s27_review_sample.json.
- Review: validation PASS for 7 instruction groups, all cross-reference IDs exist. Independently checked 6/46 records against the PDF: ADD (SM81/80/82, p.111), DIV (D contains quotient and remainder, p.113), SQT, FIFO (SM80 when D1=0, pp.108–109), SIN (radians, p.124), DMUL (p.116). All matched. Aliases 583/629, eval assisted 100%.
- Printing errors in the manual are recorded in constraints and were not corrected: SQT says "S ≥ 0 báo lỗi" and labels SM82 as Carry; DIV says "S2 ≠ 0 báo lỗi"; DMUL example 83000×2000=1660000000 (should be 166000000). According to Codex, SUM, TAN, POWER, and RMUL also have inconsistent flags or examples; LN/LOG lack defined domains. DIV remainder at D+1 is inferred from the statement "D includes two units".
- Codex ran the validator without --no-report and overwrote tracking/knowledge_validation_*.json. These are auto-generated validator reports and Claude would generate them again when rerun; no data was affected.
- Next: Phase 5.5 package 4, starting with 6.5 Value conversion (p.130), then 6.6 word logic and 6.7 bit shift/rotate.


## S28 – 2026-12-08 – Phase 5.5 Veichi VC, package 4 (DTI → EROMWR)

- Codex extracted 47 instructions from 8d9225e42bea pp.130–158: 6.5.1–6.5.17 type conversions (DTI → ITA, 17), 6.6 word logic (8), 6.7 bit shifts/rotates (14), 6.8.1–6.8.8 peripheral instructions (FROM, DFROM, TO, DTO, VRRD, REFF, REF, EROMWR). The group has 153 records. Added 47 S28 rows to instructions_done.csv. instruction_equivalents.json has 182 rows. Results are in tracking/s28_review_sample.json. The manual also contains ATI/LCNV/RLCNV (6.5.18–20), while PR/TKY are outside the assigned table-of-contents scope and deferred to a later package.
- Codex completed all files and checks but lost connection while writing the final report ("ChatGPT response DOM disappeared"), leaving s28_codex_out.md empty. Claude rechecked the repository output and confirmed it was complete.
- Review: validation PASS for 7 groups (--no-report), all cross-reference IDs exist. Independently checked 9/47 records against the PDF: DTI (operand error outside ±32768), INT/DINT (rounding → borrow, overflow → SM81, typo "long integer" and missing minus sign noted), BCD (>9999), DBCD (>99999999), SEG (>15), ASC (SM85), SHL, FROM (VC2/3/5 only, p.154). All matched. Eval assisted 100%.
- Ran a second Codex stream in parallel in read-only mode to cross-check 10 S27 records. It ran successfully without modifying files. Results: 0 errors, 5 records missing flag numbers (WSFR, DSUM, RSQT, POWER, DEG); also identified manual contradictions in DSUM (0≤S2≤255 reports an error), POWER (Zero and Carry both use SM81), and WSFR (X0/M0). Additions were recorded in GOAL_MAP.
- Next: Phase 5.5 package 5 (ATI/LCNV/RLCNV, PR/TKY, RTC from 6.9 onward) and minor corrections to 5 S27 records.


## S29 – 2026-12-08 – Phase 5.5 Veichi VC, package 5 (3 parallel Codex streams)

- At the user's request, ran 3 parallel Codex write streams with non-overlapping scopes. Each stream created only its own JSON, while the checklist, crossref, README, and review were written to tracking/_parallel/. Claude merged them afterward and deleted the temporary directory. A: ATI/LCNV/RLCNV, PR/TKY, 6.9 RTC, 6.10 high-speed I/O, 6.11 control calculation (34 instructions, pp.137–197). B: 6.12–6.16, including communication, check, enhanced bit, word contact, and comparison contact (35 instructions, pp.197–223). C: 6.17–6.23, including bulk data, datasheet, string, file register, positioning, data processing, RND/DUTY (42 instructions, pp.223–263). Total 111 instructions, with 264 records in the group, covering all of chapters 5–6.
- Merge: added 111 S29 rows to instructions_done.csv. Crossref gained 101 rows (283 total); 7 existing rows (eq/ne/gt/lt/ge/le/limit) were given Veichi IDs, with secondary IDs placed in the veichi_vc_related field. The three files with duplicate LD/AND/OR names from 6.16 were renamed veichi_vc_ld_cmp/and_cmp/or_cmp. The merged review is in tracking/s29_review_sample.json.
- Review: validation PASS for 7 groups, and all crossref IDs exist. Independently checked 12/111 records against the PDF: TRD (SD60–66), PID, ATI, CRC16 (16#FFFF), LD comparison, RND (SM270), DUTY (SM/SD430–434), LIMIT (VC3/VC5), HOUR, BKADD, PLSY (VC1S VC1 VC2 VC3), STRLEN. All matched. Alias 741/787, eval assisted 100%.
- Manual printing errors are recorded in constraints. Examples include LIMIT "S1<=S3<=S2, D=S2" contradicting its example, RND flag SM270 instead of SM80, DRVA's absolute/relative inconsistency, and a missing operand in the IL for LD>. There are 13+5 instructions with no IL example readable from the extracted text (PR, DHSPI, ABSD, DABSD, ALT…). Many instructions apply only to VC2/VC3/VC5. Read Applicable model before using them with VC1S/VC1.
- Next: make minor corrections to 5 S27 records (flag numbers). Then choose between VC error codes (appendix) and moving to the next vendor/phase according to GOAL_MAP.


## S30 – 2026-12-08 – Phase 5.5 complete + 5.7/5.8/5.9 package 1 (5 parallel Codex streams)

- At the user's request, ran 5 parallel Codex write streams. Each stream wrote only to its own directory, with shared files placed in tracking/_parallel/. Claude reviewed and merged the results, then deleted the temporary directory. The prompt is in scratchpad (not saved in the repo).
  - A Veichi: corrected 5 S27 records (WSFR, DSUM, RSQT, POWER, DEG) and created 65 VC error codes in error_codes/veichi_vc/. Completed 5.5.
  - B Omron: CP1H/CP1L memory-area table memory_maps/omron_cp1_memory.json (54e35e85ab3a, 14 region) and S30_OMRON_CP1_MEMORY_AREAS.md. Updated mcp_server map_address for Omron addresses and validate_memory_map.py. 49 test cases PASS.
  - C: 56 Omron CP1E instructions (a06e9257be1d pp.41–68).
  - D: 58 Panasonic FP0R instructions (cf83f16babc5 pp.38–185).
  - E: 50 AutomationDirect DL405 IBoxes (a2e86730511d pp.10–119), source images in automationdirect_dl405/figures/.
- Inovance (5.6) could not be completed because the repository contains only 2 hardware manuals, 77 pages. Stream 2 switched to Omron memory areas.
- Claude's post-merge changes:
  - validate_knowledge.py now accepts mnemonics ending in symbols (ST/, OR↑). Then added 11 Panasonic draft records to the group (the device table on p.45 matches the PDF text layer).
  - get_instruction prioritizes exact symbol matching (ST↑ ≠ ST, LD>= returns only LD>=).
  - AD: added a 0.01 s unit for ONDTMR/OFFDTMR and removed page footer text that had been mixed into the descriptions of 5 records.
  - Updated not_covered_yet and crossref in list_sources.
- Merge: added 164 S30 rows to instructions_done.csv (951 total). Updated 24 Crossref rows (still 283 rows), added the omron_cp1e/panasonic_fp0r/automationdirect_dl405 columns, and confirmed all IDs exist. The merged review is in tracking/s30_review_sample.json.
- Review:
  - Validator PASS for 10 instruction groups and 2 error-code groups. Memory map 8/8 PASS (2 pre-existing S7-1200 warnings).
  - Source cross-check: all 37 + 19 Veichi error codes are present, with 64 code descriptions. CP1E !LD/@LD/%LD (p.43), KEEP, DIFU. Omron DM by model (p.122). FP0R TML/TMR/TMX/TMY (p.72) and ST↑ (p.45). AD ONDTMR (p.24). MCP tests: map_address CIO 0.00/W5.03/D32767/A500.12/T0000 and FX3U/S7/VC regressions; get_error_code 69 VC.
  - Alias 905/951. Eval assisted 100%, literal 86% (baseline 82%).
- Manual inconsistencies are recorded in constraints:
  - CP1E: the DIFU example on p.62 has the edge direction reversed; KEEP TR pp.56/57.
  - CP1L L: direct DM D32000 but indirect @D30000 (p.122).
  - Veichi: POWER Zero/Carry both use SM81.
  - AD: ECEMAIL/NETCFG/SQUAREB…
- Next: Omron package 2 (SETB/RSTB from p.69 onward + CP1E memory areas), Panasonic package 2 (9.3+, chapters 5–8, 10), AD package 2 (CTRIO p.120), or Phase 6 code samples. Inovance requires downloading an additional manual.


## S31 – 2026-12-08 – Phase 5.7/5.8/5.9 package 2 (5 parallel Codex streams)

- Work allocation:
  - A: Omron CP1E pp.69–126, 51 instructions (SETB/RSTB, sequence control, timer/counter, equality comparison). Stopped at the operator-family boundary.
  - B: Omron CP1E pp.144–188, 57 instructions (data movement, data shift, ++/--).
  - C: Panasonic FP0R, 56 instructions (chapters 5–8, comparisons 9.3–9.9).
  - D: FP0R memory-area table (37 regions) and S31_PANASONIC_FP0R_MEMORY_AREAS.md. Updated mcp_server map_address for hexadecimal bits (R10F) and filtered by C10/C14/C16/C32/T32/F32 model.
  - E: AutomationDirect DL405, 50 IBoxes pp.120–240 (end of manual), 153 images in figures/.
  - Total +214 instructions, checklist 1165 rows. Current groups: omron_cp1e 164, panasonic_fp0r 114, automationdirect_dl405 100.
- Claude's merge-time changes:
  - validate_knowledge.py now accepts comparison contacts written as "LD =S" or the combined form "LD/AND/OR =SL" (W483 does not contain the exact string AND=SL).
  - Codex encoding error replaced the "–" character with "?". Fixed 74 files (CP1E and FP0R map). Examples 0000?FFFF → 0000–FFFF, OFF?ON?OFF → OFF→ON→OFF, SV?0 → SV→0.
  - Crossref: merged only newly added notes to avoid duplicates; moved MOVER to automationdirect_dl405_related.
  - Merged the README addendum (after fixing "?") and updated not_covered_yet.
- Review:
  - Validator PASS for 10 instruction groups and 2 error-code groups. Memory map 9/9 PASS.
  - Source cross-check:
    - CP1E: XFER N 0000–FFFF (p.144+); TIM/TIMX SV #0000–#9999 / &0–&65535, 100 ms unit, N 0–255.
    - FP0R: STD= device table matches the ● marker coordinates in the PDF on p.188; DT0–12314 / DT0–32764 / DT90000–90439 and default hold 1008/WR248 (pp.890–891).
    - DL405: SCALEB (DS6 only, p.190).
  - map_address: R10F, DT90000 C32, DT12314 and DT12315 (out of range) C10; FX3U/CP1H/VC1S/S7 regressions remain correct.
  - Alias 1102/1165. Eval assisted 100%, literal 86%.
- Manual inconsistencies are recorded in constraints: CP1E timer during power loss (table vs p.103) and jump/interlock; FP0R ICTL (INT0–13 vs 0–7), T32 hold when the battery is depleted, DT90439/90443; DL405 CTRIO/CTRVELO…
- Next:
  - Omron package 3: comparisons pp.127–143, pp.189–220, conversion. Panasonic package 3: chapters 10–11.
  - CP1E memory-area table. AD needs the DL405 User Manual for basic instructions/V-memory. Or Phase 6.


## S32 – 2026-12-09 – Phase 5.7/5.8 package 3 (5 parallel Codex streams)

- Work allocation:
  - A: Omron CP1E, 60 comparison-contact variants <>, <, <=, >, >= (pp.124–126, codes 305–328). Together with the 12 "=" variants from S31, this makes 72 variants.
  - B: Omron CP1E, 58 instructions: time comparisons =DT…>=DT (18), CMP/CPS/TCMP/ZCP… (12) pp.127–143; ++B/++BL/--B/--BL (8) pp.189–193; addition (16) and binary subtraction without carry (4) pp.194–205. Stopped at -C/-CL on p.206.
  - C: Omron CP1E, 38 conversion/logic/special math instructions pp.221–264 (19 base instructions + 19 @ variants).
  - D: Panasonic FP0R chapter 10 Transfer, 18 instructions (entire chapter) pp.201–244.
  - E: Panasonic FP0R chapters 11–12, 34 instructions pp.245–318, with 34 LD images in figures/.
  - Total +208 instructions, checklist 1373 rows. omron_cp1e 320, panasonic_fp0r 166.
- CP1E memory areas were not covered because W480 (CP1E Software User's Manual) is not in the repository.
- Claude's merge-time changes:
  - validate_knowledge.py now accepts comparison contacts in the heading form "LD, AND,<br>OR+=DT" and bare operator names ("=DT, <>DT…") when the suffix has at least 2 letters (DT, SL). Regression tests for all 10 groups still PASS.
  - Fixed remaining "?" encoding errors from S31 in crossref (pp.89–90). Codex introduced no new "?" errors this time.
  - Crossref: 286 rows (+3 new, 30 rows with added IDs/notes), all IDs exist with no conflicts. Merged the README addendum and updated not_covered_yet. Merged review is in tracking/s32_review_sample.json.
- Review:
  - Validator PASS for 10 instruction groups and 2 error-code groups.
  - Compared 21/208 random records with the PDF text layer. Function codes/F numbers are present on the source pages and in the appendix table. Examples <> 305–308, < 310–313, >= 325–328; =DT 341, >=DT 346; CPSL 115, TCMP 085, DMPX 077, BINL 058, NEG 160, ASC 086, APR 069, --B 596; FP0R F22/F25/F32. @ records reference both p.38 and the original instruction page.
  - Alias 1233/1373. Eval assisted 100%, literal 86%, paraphrase 57%.
- Manual inconsistencies are recorded in constraints:
  - CP1E: A351/A352 in the time-comparison example, !CPSL, ZCP signed/unsigned, MLPX/DMPX control word, APR. TST/TSTN are absent from W483.
  - FP0R: F6 DGT H130, F7 MV2 destination, P13 PICWT has a different name in the figure, F16 steps, F32/F33 and F52/F53 store excess data in DT90015/90016.
- Next: Omron pp.206–220 (subtraction with carry/BCD, multiplication, division) and floating point pp.265+; Panasonic chapter 13 p.319+. Or Phase 6.



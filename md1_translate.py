from pathlib import Path


ROOT = Path(__file__).resolve().parent
TRANSLATIONS = {
    "20_structured/error_codes/siemens_pid/README.md": r"""# Siemens PID ErrorBits

Source `8a53125452ab`. Each value row in the ErrorBits table has a separate record for each block. The `0000_0000` row means no error and has severity `info`.

| Block | Value count | Error code count | ErrorBits table pages |
|---|---:|---:|---|
| PID_Compact | 16 | 15 | 277–279 |
| PID_3Step | 18 | 17 | 336–338 |
| PID_Temp | 23 | 22 | 422–424 |

ErrorBits can combine multiple bits. Warning is a separate tag and is summarized in the instruction records.

For PID_Temp `0002_0000`, the ErrorBits table (p. 424) lists both `Config.Output.Heat.PidLowerLimit` and `Config.Output.Cool.PidUpperLimit`. The ActivateRecoverMode table (p. 426) lists only `Config.Output.Heat.PidLowerLimit`. The record retains both citations.
""",
    "20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md": r"""# S08 · Phase 5.1, package 2

40 new records. These comprise 24 IEC Common Elements functions, signatures and blocks, 9 ST constructs, and 7 PLCopen Motion Part 1 v2.0 read blocks. Together with S07, the library has 91 source-verified records. ADD/SUB/MUL/DIV/CONCAT variants are identified by input signature, enabling lookup by the exact data type.

| Source in repository | Scope |
|---|---|
| `63b123cc9026` | PDF pp. 25, 29–30, 39–41. NE, BCD, 14 time-table rows, CTU/CTD/CTUD, TON/TOF/TP, RTC |
| `746a3f0dfafc` | PDF pp. 3–6. Assignment, FB call, RETURN, IF, CASE, FOR, WHILE, REPEAT, EXIT |
| `adac5d8d5f77` | PDF pp. 73–79. Axis position, velocity, torque, status, motion, information and errors |

### CODESYS cross-check

| Item | IEC 1996 excerpt | CODESYS Standard 3.5.22.0 |
|---|---|---|
| CTU | R, PV/CV of type INT. Counts up to the implementation's PVmax limit. Q is based on CV ≥ PV. | RESET, PV/CV of type WORD. The documentation describes PV as the upper counting limit. [CTU](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTU.html) |
| CTD | LD loads PV. PV/CV of type INT. Q when CV ≤ 0. | LOAD loads PV. PV/CV of type WORD. Q when CV = 0. [CTD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTD.html) |
| CTUD | R has priority over LD. PV/CV of type INT. QD when CV ≤ 0. | RESET/LOAD, PV/CV of type WORD, QD when CV = 0. The vendor documentation does not state the priority when both requests occur simultaneously. Verify on the runtime. [CTUD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTUD.html) |
| TON/TOF/TP | IN/PT, Q/ET. Use the IEC timing diagrams to check edges and delays. | Same primary pin names and BOOL/TIME types. [TON](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TON.html), [TOF](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TOF.html), [TP](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TP.html) |
| RTC | The diagram uses IN, while the description says EN. CDT is valid within the permitted time. | The signature uses EN. The documentation states that CDT returns to the original time at the falling edge. [RTC](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Miscellaneous/RTC.html) |
| Time addition/subtraction | Table 30 lists the TIME, DATE, TOD and DT signatures. | Cross-check the +/− pairs in the vendor table. CODESYS describes negative TIME/LTIME values as undefined. [ADD](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_add.html), [SUB](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_sub.html) |
| Extract DATE/TOD from DT | DATE_AND_TIME_TO_DATE and DATE_AND_TIME_TO_TIME_OF_DAY. | DT_TO_DATE and DT_TO_TOD. [Date/time conversions](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_date_to.html) |

Do not replace IEC CTU with the CTU profile that saturates at PV from Phase 4. For Motion blocks, check the Valid flag and the E extension pin in the installed version. PLCopen documentation names and types are not automatically the CODESYS SoftMotion interface.

The LD example is pin-connection notation. ST instructions have ST examples in their own syntax. The schema and sources have been checked. The examples have not been compiled in the IDE or run on a PLC.

The next package focuses on PLCopen Motion blocks for axis control and a version-specific SoftMotion cross-check. The three source documents remain INDEXED because only the scopes listed above have been extracted.
""",
    "20_structured/instructions/iec_61131_3_1996/README.md": r"""# Package S07 — IEC 61131-3 basic functions and blocks

51 `source_checked` records extracted from the Common Elements document (1996 excerpt), doc_id `63b123cc9026`. This is the first package in Phase 5.1, not completion of IEC/CODESYS/PLCopen.

| Group | Record count |
|---|---:|
| Single-variable numeric functions | 11 |
| Arithmetic and MOVE assignment | 7 |
| Shift/rotate and bit logic | 8 |
| Selection and comparison | 10 |
| Character strings | 9 |
| Type conversions | 2 |
| SR/RS/R_TRIG/F_TRIG | 4 |

Each JSON contains input/output types, semantics, usage conditions, limits, source pages, an ST example, and a symbolic LD box diagram. ANY_* labels are type groups and do not guarantee that every overload is available on every vendor platform. Mathematical domain conditions and recommendations to avoid out-of-range values are additional technical constraints. They are not descriptions of every runtime's error policy.

LD in this package is illustrative and is not exportable Ladder-IR 1.0. Ladder-IR currently supports a smaller subset. Do not add the new boxes to the exporter before extending the schema and tests. The ST examples have not been compiled. The records are not marked `target_tested`.

Validation: 51 JSON files conform to the schema; IDs/signatures are unique; doc_id and page numbers are valid; PDF hashes match the registry. A random sample of 6/51 items with seed 20261207 (DIV, CONCAT, SIN, XOR, SUB, SEL) was cross-checked against PDF page images 26–29. TRUNC, SR, RS, R_TRIG and F_TRIG were also checked on pp. 25, 38–39. Details are in tracking/s07_review_sample.json and knowledge_validation_iec_61131_3_1996.json.

The following differences must remain explicit:

- The source specifies an ANY_INT output for TRUNC. [Current CODESYS](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_trunc.html) describes a DINT output. Do not change the IEC signature to the CODESYS signature without recording the profile.
- F_TRIG in the source has a stored M state. Q on the first call depends on M and CLK and is not assumed to be always FALSE.
- The CTU table on p. 39 uses PVmax. This is work for the next package. Do not equate it with the CTU profile that saturates at the preset in the illustrative Phase 4 profile.
- Samples use only valid string indexes, ASCII, shift counts within the width, and arithmetic within the defined domain. Do not infer overflow, division-by-zero or out-of-range behavior.

Next package: NE, the remaining type conversions/time overloads, CTU/CTD/CTUD/TP/TON/TOF, followed by PLCopen Motion blocks and a CODESYS cross-check. The Common Elements document remains INDEXED because only part of it has been extracted.
""",
    "20_structured/instructions/siemens_pid/README.md": r"""# Siemens PID on S7-1200/S7-1500

Source: SIMATIC S7-1200/S7-1500 PID Control Function Manual (`8a53125452ab`). Pages below are physical PDF page numbers, starting at 1.

| Block | Section scope | Extracted pages | Parameter table | Compatibility |
|---|---|---|---|---|
| PID_Compact V2/V3 | 11.1, pp. 245–304 | 245–289 | 261–263 | 249 |
| PID_3Step V2 | 11.2, pp. 305–368 | 305–340 | 319–322 | 307 |
| PID_Temp | 11.3, pp. 369–430 | 369–430 | 383–386 | 370 |

- Excluded PID_Compact V1 (11.1.5, pp. 290–304).
- Excluded PID_3Step V1 (11.2.5, pp. 341–368).
- Only static tags that affect configuration and behavior are summarized. PID_Temp V2 DisableHeating is in the static-tag table (p. 390).
- Commissioning and tuning procedures through the TIA Portal UI are excluded. The records still summarize the Pretuning and Fine tuning modes.
- PID basic functions and functions 11.5–11.12 belong to a later package.
- PID_Temp describes Gain = 0 differently in the static-tag table and the Warning table (pp. 410, 413, 427).
- PID_Compact separately describes handling of an invalid ManualValue on p. 278, while the ActivateRecoverMode section on p. 280 states that this tag has no effect in Manual mode.
- Examples have been cross-checked against the manual but have not been compiled in TIA Portal or run on a PLC. The PID_Compact SCL example restates Network 1 using connections confirmed in the text.
""",
    "20_structured/instructions/veichi_vc/README.md": r"""# Veichi VC — Phase 5.5, packages 1–5 (S25–S29)

153 records from *VEICHI VC Series Micro-PLC (Basic) Programming Manual*, doc_id `8d9225e42bea`. Pages below are physical PDF pages, counted from 1 using the `<!-- page: N -->` markers. Section 4.5 p.69 explains operands, flag bits and instruction-use restrictions. Chapter 3 pp.47–58 provides context on soft elements, timer resolution and Indexing. Section 4.1 pp.60–61 specifies LAD, IL and SFC. The records use the schema's LD language code for LAD and IL for instruction code.

| Section | Content | PDF pages | Record count |
| --- | --- | --- | ---: |
| 5.1 | Contact logic | 72–83 | 26 |
| 5.2 | Main control | 83–84 | 2 |
| 5.3 | SFC | 84–86 | 5 |
| 5.4 | Timer | 86–89 | 4 |
| 5.5 | Counter | 89–91 | 3 |
| 6.1 | Program flow control | 98–103 | 12 |
| 6.2.1–6.2.8 | Data transmission, MOV through XCH | 104–107 | 8 |
| 6.2.9–6.2.14 | Data transmission, DXCH through WSFL | 107–111 | 6 |
| 6.3.1–6.3.20 | Integer arithmetic, ADD through DSUM | 111–121 | 20 |
| 6.4.1–6.4.20 | Floating-point arithmetic, RADD through DEG | 121–130 | 20 |
| 6.5.1–6.5.17 | Value conversion, DTI through ITA | 130–137 | 17 |
| 6.6.1–6.6.8 | Word logic, WAND through DWINV | 140–145 | 8 |
| 6.7.1–6.7.14 | Rotate/shift, ROR through SFTL | 145–153 | 14 |
| 6.8.1–6.8.8 | Peripheral, FROM through EROMWR | 154–158 | 8 |
| **Total** | | | **153** |

## Remaining scope

- Pp.70–71 and 92–97 are chapter tables of contents. P.100 belongs to an incorrect LBL example. The excerpt retains only the chapter heading and page number.
- Package 4 (S28) completed the 47 assigned items. The manual also contains ATI, LCNV, RLCNV (6.5.18–6.5.20, pp.137–140), and PR, TKY (after EROMWR, pp.158–160), which are outside the 47-item list. These, together with section 6.9 Real-time clock instructions onward, were left for later work.
- MOV/DMOV and FMOV/DFMOV are in separate sections and tables. SET Sxx, OUT Sxx and RST Sxx are sections with destination operand D and a separate Step length in SFC. Chapter 3 is referenced only to interpret symbols and units in examples. No memory-area table was extracted from it.

## Reading operand tables

- The Applicable soft element column in the Markdown excerpt contains merged cells and blank cells. Records list only symbols that can be read on the operand row. The multi-choice tables in 5.1, presets in 5.4–5.5, FOR, and tables 6.2.1–6.2.8 include notes about potentially missing elements at the relevant operands. OUT, PLP and PLF retain the symbols visible on the source row. Examples confirm Y as the destination coil, while write permissions for each other soft element must be checked against the original table.
- A √ in the Indexing column confirms support at the operand-row level. Blank cells remain unconfirmed. Chapter 3 p.56 has separate restrictions for SM and SD when using Z addressing.
- CALL takes parameter types, directions and counts from the local variable table. The S row for TONR and CTR is split across pages and was read in sequence on pp.87 and 90. The Influence flag bit tables in the extracted groups leave the values blank. For DCNT, SM in the Function description selects the counting direction.

## Examples and limitations

- IL lines retain the wording and line breaks of the excerpt, including cases where an instruction wraps onto another line or an example symbol is misaligned. LD describes a rung based on the source example where available. If the excerpt lacks a valid example, LD is marked as illustrative based on the Function description.
- The excerpt lacks complete IL for LDP, ANDP, FOR and NEXT. INV, NOP, SFC instructions, WDT, EI, DI, CIRET, STOP, CALL and CSRET lack valid IL examples in the sections read. CALL has only invalid examples on p.103. LBL uses the valid example in section CJ on p.101.
- P.74 shows NO in the ORI heading, while the Function description and example describe NC. P.77 has a reversed arrow in the ED description. Note on p.78 confirms ON → OFF. The IL sample tables for edge contacts and edge outputs on pp.78–81 show LD (S), while the section names and descriptions identify the corresponding instructions. The DFMOV Note and the S2 type table are inconsistent about using C for S2 (p.106).
- The records are at `source_checked` level. They have not been compiled or run on a PLC.

## Package 3 (S27) limitations

- The condition signs for DIV/DDIV/RDIV, SQT/DSQT/RSQT and SUM/DSUM/RSUM conflict with the examples. They were not corrected. DINC/DDEC and VABS/NEG have questionable bounds or signs. TAN, POWER, SQT/DSQT have inconsistent flag codes/names. DMUL and RMUL examples have inconsistent values/signs. WSFR has different X0/M0 values, and WSFL has an S3 direction description that differs from the Function description. LN/LOG do not specify the input domain in their respective sections. LOG/RAD/DEG support only VC2/VC3/VC5. Notes are recorded in each record.
- Package 3 continues the rule for reading merged table cells: list only confirmed soft elements, retain Indexing marks, and note missing data at the operand. IL examples retain the excerpt as printed; LD describes the rung. No IDE or PLC verification has been performed.

## Package 4 (S28) limitations

- INT/DINT: handling of the fractional part and lower bound sign is inconsistent. SEG confirms only 0x0F → 0x71 and lacks the complete code table. The Markdown excerpt omits the S2 row for DROR, while PDF p.148 confirms INT and Indexing. SHR adds IL from PDF p.150. RCL/DROL/DRCL and SFTL have conflicting direction descriptions. DWAND has an operand-symbol error. DFROM has conflicting units.
- REFF: the example does not match the rung and VC1 quantization table. VRRD says Reserve. EROMWR has conflicting element-count bounds and example, and does not specify EEPROM lifetime. FROM/TO apply only to VC2/VC3/VC5. No compilation or PLC execution has been performed.

## Package 5 (S29) — three parallel Codex lanes

### Lane A

### S29-A — Phase 5.5, package 5 (Veichi VC)

Source: doc_id `8d9225e42bea`, VC Series Micro-PLC Programming Manual. All page numbers below are physical PDF pages. A total of 34 new records were added, with no duplicate names.

| Section | Group | Record count | PDF pages | Mnemonic |
|---|---|---:|---|---|
| 6.5.18–6.5.20 | Value conversion | 3 | 137–140 | ATI, LCNV, RLCNV |
| 6.8.9–6.8.10 | Peripheral | 2 | 158–160 | PR, TKY |
| 6.9 | Real-time clock | 9 | 161–168 | TRD, TWR, TADD, TSUB, HOUR, DCMP, TCMP, HTOS, STOH |
| 6.10 | High-speed I/O | 13 | 169–186 | HCNT, DHSCS, DHSCI, DHSPI, DHSCR, DHSZ, DHST, DHSP, SPD, PLSY, PLSR, PLS, PWM |
| 6.11 | Control calculation | 7 | 187–197 | PID, RAMP, HACKLE, TRIANGLE, ABSD, DABSD, ALT |

**Limitations and points requiring cross-check:**

- The Applicable soft element table contains merged cells. The list includes only elements that can be read with certainty, with notes at the operand where needed.
- Examples are taken from the source. No ST was written. PR, DHSPI, ABSD, DABSD and ALT have LD diagram examples but no confirmed verbatim IL Application instance. PLS uses the PLS_SET template in the Function description.
- `source_checked` means cross-checked against the manual. The records have not been compiled or run on a PLC. Do not infer behavior from other vendors.
- Crossref: 34 new concepts have actual Veichi IDs. No existing equivalent record had sufficient evidence to add an ID. Other vendors remain null.

**Printing errors and contradictions in the manual:**

- **ATI** (pp.137-138): The manual says D stores ASCII although the description says the result is hex. The example says ITA while the IL is ATI. (pp.137–138).
- **LCNV** (pp.138-139): The printed formula does not match the example result. Retained as printed. (pp.138–139). The IL includes an extra D100 compared with the 4-operand syntax. The description calls it LGNV. (pp.138–139).
- **RLCNV** (pp.139-140): The printed formula does not match the example result. Retained as printed. (pp.139–140). The Note specifies the INT domain although the operand is REAL. (pp.139–140).
- **PR** (pp.158-159): The text says 'fixing the enabling signal to Y0', while the diagram says D+8 Gating. The mapping has not been confirmed. (pp.158–159).
- **TKY** (pp.159-160): The manual lists the order 1,2,3,4 for 2130. The actual example uses X2, X1, X3, X0. (pp.159–160).
- **TADD** (p.163): The IL example prints TADD D0 D20 D30, while the data is loaded into D10. (p.163).
- **TSUB** (p.164): The IL table prints TADD. The D description says addition and SM81. The Function description and example use TSUB, and the example uses SM82. (p.164).
- **DCMP** (p.166): The heading prints '-' instead of '>' in the operator list. The IL table and example use >. (p.166).
- **TCMP** (p.167): The heading prints '-' instead of '>' in the operator list. The IL table and example use >. (p.167).
- **HTOS** (p.168): No value domain or overflow handling is specified. (p.168).
- **STOH** (p.168): No value domain or overflow handling is specified. (p.168).
- **DHSCS** (pp.169-170): The example describes M1 as the drive counter and M0 as drive SM236, while the IL has the reverse. The reset-contact threshold 1001→1000 differs from HCNT on p.169. (pp.169–170).
- **DHSCI** (pp.170-171): The Function description calls DHSCS. S3 is listed as 33–40 but the example uses 20. The main IL omits HCNT and uses M0 instead of M2 in the description. (pp.170–171).
- **DHSPI** (p.172): The text omits the minus sign on the lower bound. The PDF shows −2147483648. The SD range is not specified. (p.172).
- **DHSCR** (p.173): The example says Y1 is 'outputted immediately' but does not specify the reset state. The reset-contact threshold 1001→1000 differs from HCNT. (p.173).
- **DHSZ** (pp.174-175): The example on p.175 again uses one-hot D below the threshold, D+1 in the range, and D+2 above the threshold, which conflicts with the Function description. The S2 lower bound is printed as 2147483648 in the text, and the sign has not been confirmed. IL OUT Y12 from SM249 overlaps the result bit. (pp.174–175).
- **DHST** (pp.175-176): The table says D113=300, while the IL uses DMOV 100 D112. (pp.175–176).
- **DHSP** (pp.177-178): Note 2 prints 'SD86 and SD 181'. Other sections use SD86/87. (pp.177–178).
- **PLSY** (pp.180-181): The Note says SD160–SD180 but also lists SD181. The example enables M1, while the description uses M0 for the flag. (pp.180–181).
- **PLSR** (pp.181-183): The operand table says D1, while the IL syntax says D. Example S1=10, S3=1000 does not satisfy S1*S3≥100000. The Note says SD160–SD180 while also listing SD181. (pp.181–183).
- **PLS** (pp.184-185): The deceleration formula is printed as FN−F(N−1) even though FN<F(N−1). The sign was not changed. There is no separate Application instance. The PLS_SET section is a parameter template in the Function description. (pp.184–185).
- **PWM** (pp.185-186): S1/S2 units are inconsistent. Both SM272 and SM84 are described as selecting the S1 unit. (pp.185–186).
- **PID** (pp.187-190): The manual prints 'on limit on the loop number', which does not clearly specify the loop limit. P.188 describes the alarm as calling upper/lower limit valid even when bit5 is OFF. The PID formula in the text has broken layout and has not been fully confirmed. The PDF restores the lower bound −32768 for S3+18. (pp.187–190).
- **HACKLE** (pp.192-193): The Function description says D1 resets to S1 when S2 is reached. The example holds S2 until the next scan. (pp.192–193).
- **TRIANGLE** (pp.193-194): The example says the falling edge initializes D1=S1, conflicting with the Function description that retains D1. The cycle (S3−1)*2 and the example's increase of 2 per scan with S3=1000 are not consistent. (pp.193–194).
- **ABSD** (pp.194-195): The manual uses n=4 and n rows. The last row of the table specifies S1+2n and S1+2n+1 for D+n−1. It was not corrected. (pp.194–195).
- **DABSD** (p.196): The Operand description says C200–255 and C256–263. The Note says only C200–255. The area formula `[S1+1,S1]–[S1+(n×2)+3,S1+(n×2)+2]` differs from 4 words/record. The last table row uses +4n and +4n+2 for D+n−1. (p.196).

**Validation:** 34/34 records in lane A PASS schema/provenance. The entire group PASSed with 264 records at the time of the run. MCP get_instruction query ATI, family VC returns `veichi_vc_ati`.

### Lane B

### Phase 5.5 — S29-B, package 5 (35 records)

Source: `8d9225e42bea`, physical PDF pp.197–223. Each subsection is one record.

| Section | Scope | Count | PDF pages | Mnemonic |
|---|---|---:|---|---|
| 6.12 | Communication instructions | 4 | 197–203 | MODBUS, XMT, RCV, MODRW |
| 6.13 | Check instructions | 3 | 204–205 | CCITT, CRC16, LRC |
| 6.14 | Enhanced bit processing instructions | 7 | 206–208 | ZRST, ZSET, DECO, ENCO, BITS, DBITS, BON |
| 6.15 | Word contact instructions | 9 | 208–212 | BLD, BLDI, BAND, BANI, BOR, BORI, BOUT, BSET, BRST |
| 6.16 | Comparison contact instructions | 12 | 212–223 | LD, AND, OR, LDD, ANDD, ORD, LDR, ANDR, ORR, CMP, LCMP, RCMP |

- LD/AND/OR in section 6.16 use the names veichi_vc_ld_cmp, veichi_vc_and_cmp and veichi_vc_or_cmp because veichi_vc_ld/and/or were already used for basic contact instructions (Claude renamed them during consolidation). Each comparison group retains six mnemonics (=, <, >, <>, >=, <=) in one record, following the one-subsection-per-file rule.
- The Influenced flag bit table is blank. The effects on SM80/81/82 cannot be determined. Applicable soft element has merged cells. Blank Indexing cells are stated explicitly and no behavior is inferred.
- MODRW has only a LAD polling example. No IL was constructed. LRC uses IL from the PDF text layer. IL examples retain content errors from the manual. Whitespace and line breaks may be normalized.
- No compilation or testing on a physical PLC has been performed.

#### Printing errors and uncertain points

- veichi_vc_rcv: Operand description: VC1S channel 1, 2. Note: S1 0, 1, 2 (p.200). It is undetermined whether channel 0 applies to VC1S.
- veichi_vc_modrw: p.201: Operand description says D1, while the IL table says D. The Note says “The number of elements cannot exceed 16” and “one byte stores 16 bits”, conflicting with the RTU table limit and the one-word description. Retained as printed. The limit by model is undetermined. p.202: code 28 says “Parameter S3 error, namely parameter error of the element address”, and code 29 says “Parameter S4 error, namely parameter error of the function codes”, which is the reverse of the operand description on p.201. p.203: the example gives T5=2.6 ms and T7=114. ms, but T3 uses 6.2 and 11.4. The result T10=336. ms and the scan formula are inconsistent. Do not use these results as limits.
- veichi_vc_ccitt: The Note says the data area starts from S2, conflicting with the Function description, which specifies S1 (p.204).
- veichi_vc_crc16: The Note says the data area starts from S2, conflicting with the Function description, which specifies S1 (p.205).
- veichi_vc_lrc: The Note says the data area starts from S2, conflicting with the Function description, which specifies S1 (p.205). p.205: the IL in the PDF uses LD M0, while the explanation says X0=ON.
- veichi_vc_zset: The manual heading says “Instruction for resetting bits in batch”, while the Function description says setting to 1 (p.206).
- veichi_vc_enco: The case where all bits are OFF is not described (p.207).
- veichi_vc_dbits: p.208: the example explanation says “BITS instruction” in the DBITS section.
- veichi_vc_bon: Operand description says S, D, while the IL/table says S1, D, S2. The example uses S2=5 although the S2 table lists only D,V,R. The explanation says “a constant D0” (p.208). The manual does not specify the S2 value domain.
- veichi_vc_bout: p.211: Operand description says S1/S2, while the table and IL say D/S.
- veichi_vc_bset: p.212: Operand description says D/S2, while the table and IL say D/S. p.212: the example says D0=33768 (2#1000001111101000) although the table declares INT. Retained verbatim.
- veichi_vc_brst: p.212: Operand description says D/S2, while the table and IL say D/S.
- veichi_vc_ld_cmp: p.213: IL says “LD> D0 D1” followed by “OUT 2” (Y is missing). Retained as printed.
- veichi_vc_and_cmp: p.213: the operand table repeats S1 twice, while IL and Operand description use S1/S2.
- veichi_vc_or_cmp: p.214: the operand table repeats S1 twice, while IL and Operand description use S1/S2. p.215: IL omits OR>, repeats OR>=, and at X3 says OR>= D0 D2 while the description says D0 and D1.
- veichi_vc_ldd: p.215: the IL example uses LD instead of LDD, omits >, repeats >=, and writes “OUTY0” without a space.
- veichi_vc_andd: p.216: the IL example uses LDD instead of ANDD, omits > and repeats <>.
- veichi_vc_ord: p.217: IL omits ORD> and repeats ORD>=.
- veichi_vc_ldr: p.218: the table specifies S2 type “RAEL”. S1 is REAL and the section is floating-point, so REAL is recorded with the printing error noted.
- veichi_vc_andr: p.219: IL omits ANDR>. The line “ANDR<>   Y3” lacks operands and OUT. Retained as printed.
- veichi_vc_cmp: The manual does not specify the state of the other two bits or the state when energy flow is OFF (p.222).
- veichi_vc_lcmp: The manual does not specify the state of the other two bits or the state when energy flow is OFF (p.222).
- veichi_vc_rcmp: The manual does not specify the state of the other two bits or the state when energy flow is OFF (p.223).

### Lane C

### S29-C — Scope 6.17–6.23

Source: `8d9225e42bea`, physical PDF pp.223–263. 42 records, status `source_checked`.

- 6.17 bulk_data_processing: 3 records, pp.223–225.
- 6.18 datasheet: 5 records, pp.225–229.
- 6.19 character_string: 8 records, pp.229–234.
- 6.20 extension_file_register: 5 records, pp.234–239.
- 6.21 positioning: 12 records, pp.240–256.
- 6.22 data_processing: 7 records, pp.257–262.
- 6.23 other: 2 records, pp.262–263.

**Limitations:** PLC execution/compilation has not been performed. The soft-element table has merged cells. Applicable model is blank for 6.20, MOVELINK and GEARBOX. Some LD diagrams, IL and the Fmin_acc formula are absent from the text and were not reconstructed. Zero/Carry/Borrow flags follow pp.69,344, with a separate contradiction for RND.

**Contradictions and printing errors:**

- BKSUB: Operand description S2 says "Constant for performing the addition operation", conflicting with the subtraction in the Function description (p.224).
- LIMIT: The source says "when S1 <=S3<=S2, D=S2." but the example has D1000=30. IL prints "LIMITD0" and LD M1 follows it. Retained as printed (pp.225–226).
- DBAND: The IL order in the source text is DBAND before LD M1 (p.226).
- SCL: The IL table says "SCL (S1) (S2) (S3) (D)", while the operand table and example have only S1, S2, D. S3 has not been confirmed (pp.227–228).
- SER: IL signature "SER (S1) (S2) (S3) (D)" differs from the operand-table order. The example has 5 operands, "SER D0 D10 D100 D1000 8". Syntax has not been confirmed (pp.228–229).
- STRMIDR: The Note says verbatim "n is greater than 2." This conflicts with the n=0 and n=-1 cases. The n domain has not been confirmed (p.232).
- STRMIDW: The Note says verbatim "n is greater than 2." This conflicts with the n=0 and n=-1 cases. The n domain has not been confirmed (pp.232–233).
- STRMIDW: The example says "after the D0 (D0=2) characters", but the result table starts replacing at position 2 (pp.232–233).
- STRMOV: The Note calls the literal operand "S1", while the signature and operand table say S (p.234).
- SAVER: The Function description says "if 20148 is not divisible by S2", conflicting with 2048 words (pp.235–236).
- LOGR: The source table places the management-area start at "S3+1926×S4-1", overlapping the last word of the data-write area if all 1926×S4 words are counted. The boundary has not been confirmed (pp.237–238).
- ZRN: The source repeats "elements specified by the SM281 clearing signal are invalid" for both Y10 and Y(N) specified by SD175. The gate-selection condition has not been confirmed (p.240).
- DRVI: The Y7 current-position table has only SD302 (MSB) and omits the LSB. No value was added (p.242).
- DRVI: The Fmin_acc formula cannot be read in the text (p.242).
- DRVA: The Function description says "as a relative position", conflicting with the Operand description "Target position (absolutelyspecified)". The direction based on the sign of S1 also requires confirmation (p.243).
- DRVA: The Y7 current-position table has only SD302 (MSB) and omits the LSB. No value was added (p.243).
- DRVA: The Fmin_acc formula cannot be read in the text (p.243).
- DSZR: The Operand description says "When an input soft element is designated, the position offset of the zero point increases", which differs from the wording for ZRN. The source meaning was retained (pp.244–245).
- DSZR: The Fmin_acc formula is missing (pp.244–245).
- DVIT: The operand table lists S1 twice, while the signature and Operand description use S1, S2 (pp.245–246).
- DVIT: The interrupt-selection table contains the unclear string "8×1" (pp.245–246).
- DVIT: The Fmin_acc formula is missing (pp.245–246).
- STOPDV: The Fmin_acc formula is missing (pp.246–247).
- LIN: The source says verbatim "The range of acceleration and deceleration time is 55000ms." The range separator is unclear and has not been confirmed (pp.247–249).
- CW: The source says verbatim "The range of acceleration and deceleration time is 55000ms." The range separator is unclear and has not been confirmed (pp.250–251).
- CCW: The source says verbatim "The range of acceleration and deceleration time is 55000ms." The range separator is unclear and has not been confirmed (pp.251–253).
- GEARBOX: The Operand description says "1/10000–10000", while the Function description says "When the electronic gear ratio is less than 0". The negative range has not been confirmed (p.256).
- WTOB: The Applicable soft element table lists Constant for D but not for S2. However, the Operand description says D is the result address and the example uses an S2 Constant. The table has not been confirmed (pp.257–258).
- WTOB: The example Note for n=5 says "the data of the low bytes of S - S+2 are stored in D - D+4." This conflicts with the final high-byte rule (pp.257–258).
- BTOW: The Applicable soft element table lists Constant for D but not for S2. However, the Operand description says D is the result address and the example uses an S2 Constant. The table has not been confirmed (pp.258–259).
- UNI: The Applicable soft element table lists Constant for D but not for S2. However, the Operand description says D is the result address and the example uses an S2 Constant. The table has not been confirmed (pp.259–260).
- UNI: The Function description says "Storing S2 16-bit data starting from S1 in S2 soft elements starting from D." This conflicts with the example (pp.259–260).
- DIS: The Applicable soft element table lists Constant for D but not for S2. However, the Operand description says D is the result address and the example uses an S2 Constant. The table has not been confirmed (pp.260–261).
- DIS: The Function description says "Storing S2 16-bit data starting from S1 in S2 soft elements starting from D." This conflicts with the example (pp.260–261).
- ANR: The source says "when the energy flow is valid again" and does not confirm whether this means the rising edge or a scan (p.262).
- RND: The source says "the zero flag bit (SM270) is set." This conflicts with Zero SM80 in the general table. The flag has not been confirmed (p.262).
- DUTY: The example says "D430", while the table pairs SM430 with SD430. This has not been confirmed (p.263).
""",
}


for relative_path, translated_text in TRANSLATIONS.items():
    path = ROOT / relative_path
    with path.open("r", encoding="utf-8", newline="") as source:
        original = source.read()
    newline = "\r\n" if "\r\n" in original else "\n"
    had_final_newline = original.endswith(("\n", "\r"))
    normalized = translated_text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
    if had_final_newline:
        normalized += "\n"
    with path.open("w", encoding="utf-8", newline="") as destination:
        destination.write(normalized.replace("\n", newline))
    print(f"translated {relative_path}")

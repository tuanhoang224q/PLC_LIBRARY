# Ladder-IR 1.0 Conversion Rules

## ST — CODESYS Standard Profile

BOOL variables are symbolic locals in the example. Map I/O for the actual project. `series` → AND and `parallel` → OR, always with parentheses. A negated contact → NOT. A normal coil → assignment. Set/reset → IF condition THEN assign TRUE/FALSE. Call FBs in rung order.

TON uses IN/PT of types BOOL/TIME. Write preset_ms as `T#2000ms`. CODESYS Standard CTU uses CU/RESET/PV, with PV of type WORD: `Count(CU := Pulse, RESET := Reset, PV := WORD#3)`. Do not change RESET to R until the correct library profile has been selected. Read Q in the statement after the call.

Official sources: [CODESYS TON](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TON.html), [CODESYS CTU](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTU.html). The example has been checked against this contract but has not been compiled with CODESYS on the machine.

## Mitsubishi FX3U — IL Mnemonics

| IR | Rung/branch start | Series | Parallel |
|---|---|---|---|
| NO contact | LD device | AND device | OR device |
| NC contact | LDI device | ANI device | ORI device |
| Subexpression | LD/LDI opens a block | ANB closes a block | ORB closes a block |

The FX3 profile has no `ANDI` instruction. A series NC contact uses `ANI`. Complete each subexpression before combining it with ANB/ORB. The exporter limits nesting depth to the supported subset and rejects cases that exceed the limit. One action per rung avoids the need for MPS/MRD/MPP to split multiple outputs.

- Normal/set/reset coil → OUT/SET/RST. End the program with END.
- TON maps only to FX3U T0–T191 with a 100 ms base. OUT Tn K(preset_ms/100). Do not round or substitute a retentive timer. Example: 2 seconds → OUT T0 K20.
- CTU maps only to non-retentive 16-bit C0–C99 under the assumed configuration. Count with OUT Cn Kpreset, then evaluate reset and RST Cn. Read contact Cn after both so reset takes precedence in the same scan. Preset range is 1 to 32767 and is fixed in the example.
- X/Y addresses are octal. M/T/C addresses are decimal. The schema does not prove that the corresponding I/O modules are installed on the CPU. Do not transfer this mapping unchanged to FX5/Q.
- The `.fx3u.il` file is a mnemonic list without step numbers. Open a project for the correct FX3U CPU in GX Works and use the list/mnemonic input mode supported by that IDE version. Enter the opcodes/operands, then convert/rebuild and check the Ladder. The `.il` extension is not asserted to be a direct-import format for every GX Works version. An IDE-specific CSV/project converter is a later integration task.

Internal source `42ccf0ec3a21`, physical pages 96–109, 185–193, 201–204; [official Mitsubishi manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf).

## PLCopen XML LD — TC6 2.01

Namespace `http://www.plcopen.org/xml/tc6_0201`. Each POU has interface/localVars, body/LD, and declarations for derived-type TON/CTU instances. Each graph element has a unique localId, position, and connectionPoints. `connection.refLocalId` points to the signal-producing element, not forward to the receiving input.

- contact → variable. negated specifies NO/NC.
- series connects the previous element's output to the next element's input.
- parallel shares an input. The branch outputs are listed at the next connection point (OR combination).
- coil uses storage none/set/reset and connects to rightPowerRail.
- TON/CTU → a block with typeName and instanceName. IN/CU/RESET pins receive Boolean networks, while PT/PV receive inVariable with typed literals. Reference Q through instanceName.Q in the next rung. Omitting EN can suppress the call when the input is FALSE.
- Preserve the executionOrderId of each coil/block according to rung order. Coordinates provide basic layout only. The graphical diagram has not been optimized.

XSD used: `00_raw/17_PLCOPEN/_unzipped/document_6c0ac59e0542/tc6_xml_v201.xsd`. All three XML examples must pass the XSD and localId/refLocalId checks. Schema validity does not guarantee successful IDE import/compilation. Select the Standard library, assign the task, map I/O in CODESYS, and build. The library does not automate these steps.

Format reference: [PLCopen XML Exchange](https://www.plcopen.org/standards/xml-echange/).

## Siemens LAD — Network Description

Convert each rung into a network in the same order. NO/NC contacts and series/parallel branches preserve the Boolean logic. A normal coil is an assignment, while set/reset priority must be explicit. Use I/Q/M tags or DB variables configured for the target CPU. Do not use FX addresses.

TON and CTU require separate instances. Use PT of type TIME. The CTU reset pin is usually R, but verify the actual declaration for the CPU/library. If the target counter continues increasing CV after PV, gate CU with CV<PV to preserve the IR saturation rule. Check edge behavior during reset and preset changes. The `siemens_lad.md` files are network-construction instructions, not TIA Portal XML imports.

## Verification Scope

The schema, XML graph relationships, deterministic file generation, start-stop truth table, and scan sequence have been checked in the ST/IL subset models. These models do not replace the vendor compiler, simulator, or an actual PLC. The timer was tested with an ideal 100 ms step. Reset while CU remains TRUE after reset is released still requires testing on the target FX CPU. The three examples require Pulse to return to FALSE before the next count edge after reset.

## analog_v1 — Additional S36 Mapping Table

All FX pages below are 1-based PDF page numbers from the `<!-- page: N -->` markers in `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`, not printed page numbers (usually offset by 2). Statements/diagrams missing from the Markdown versions of pages 489 and 520 were cross-checked against the original PDF text.

| IR / function | ST CODESYS | FX3U continuous mnemonics | PDF page 42ccf0ec3a21 |
|---|---|---|---|
| move INT / DINT | dst := src | MOV / DMOV | 251–253 |
| move REAL | dst := src | DEMOV | 492 |
| ADD / SUB INT | promote operands to LINT, calculate +/−, LINT_TO_INT | ADD / SUB | 273–276 |
| ADD / SUB DINT | promote operands to LINT, calculate +/−, LINT_TO_DINT | DADD / DSUB | 273–276 |
| MUL INT / DINT | promote to LINT, multiply, narrow to the target type | MUL / DMUL into 2/4 temporary words, then MOV/DMOV the low word(s) | 277–279; MOV 251–253 |
| DIV INT / DINT | promote to LINT, divide with truncation toward zero, narrow | DIV / DDIV into 2/4 temporary words, then MOV/DMOV the quotient | 280–282; MOV 251–253 |
| math REAL | +, −, *, / with REAL | DEADD / DESUB / DEMUL / DEDIV | 507 / 508 / 509 / 510 |
| INT_TO_REAL / DINT_TO_REAL | same function name | FLT / DFLT | 338–339 |
| REAL_TO_INT | DINT_TO_INT(TRUNC(src)) | INT | 519–520 |
| REAL_TO_DINT | TRUNC(src) | DINT | 519–520 |
| INT_TO_DINT | INT_TO_DINT(src) | MUL src K1 tmp; DMOV tmp dst (exact sign extension) | 277; 251–253 |
| compare INT / DINT | >, >=, <, <=, =, <> | LD>/LD>=/LD</LD<=/LD=/LD<>; corresponding LDD forms | 656–657 |
| compare REAL | >, >=, <, <= | DECMP src1 src2 Mtmp, then read the result bits | 489 |
| limit INT / DINT | LIMIT(MN, IN, MX) | LIMIT/DLIMIT **MN MX IN OUT** | 663–665 |
| literal REAL | REAL#1.0 | DEMOV E1.0 into a temporary D pair | 160; 492 |
| RUN and cold initialization | initialValue trong VAR | M8000 / M8002 | 827; 867 |
| condition/EN composition | IF cond THEN ...; END_IF | LD/LDI, AND/ANI, OR/ORI, ANB/ORB, OUT temporary bit | 185–193; 201–204 |

### Arithmetic and Addressing Decisions

16-bit MUL returns 32 bits. DMUL returns 64 bits. 16-bit DIV returns the quotient in Dn and remainder in Dn+1. DDIV returns the quotient in Dn/Dn+1 and remainder in Dn+2/Dn+3. Do not emit these instructions directly to the IR output. Use a temporary area of 2/4 words, then copy exactly 1/2 words to the output. This preserves the wrap contract without corrupting adjacent variables. The IL model checks both the wider write area and the remainder sign. MIN/-1 is lowered to a MOV MIN branch because the manual on p.281 specifies native DIV overflow as an error.

EN is evaluated and stored in M7679 **before** the action, then reused for each lowering step. Do not reevaluate the condition after part of the destination has been written. Scratch space is reallocated for each rung in D7000–D7999 and M7000–M7677. M7678 is reserved for the DIV overflow branch, and M7679 for EN. Reading both sources before writing preserves correctness when src=dst. There is no pulse P instruction.

Do not use LDD to compare a REAL bit pattern as an integer. Execute DECMP under M8000 immediately before the consuming rung to avoid retaining a result from the previous scan. Base Mtmp indicates S1>S2, Mtmp+1 indicates equality, and Mtmp+2 indicates S1<S2 (p.489). GE/LE OR in the equality bit. Each comparison has three separate bits in the rung and supports both series and parallel logic. Load REAL literals with DEMOV E... into temporary D registers. Do not assume ECMP or that every floating-point instruction accepts E directly. Integer literals for FLT/DFLT are also loaded into D first because their operands are registers.

ST integer operations promote source values to LINT and then narrow explicitly, avoiding dependence on native CPU intermediate sizes when wrapping 16/32-bit values. REAL results are quantized to float32 after each operation in the model. Division by zero, REAL values outside the finite normal range, out-of-range conversions, and LIMIT with reversed bounds stop the model with an error. The model does not silently generate a false result. The example must guard against these cases. The validator checks types but does not prove EN correctness.

### REAL to Integer: Truncate, Do Not Round

The INT and DINT diagrams on p.519 state “The decimal part is cut.” A bullet on p.520 inconsistently uses the word “rounded”. The M8021 flag table on the same page states that the decimal part is cut, while M8022 describes an out-of-range result as not reflected. Select **truncate toward zero** and verify -3.75 → -3 and +3.75 → 3. Do not use wrapping to conceal conversion overflow. The conservative input ranges INT −32768..32767 and DINT −2147483583..2147483583 are taken from the table on p.520. Recheck the limits on the CPU before using values near the boundaries.

[CODESYS TRUNC](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_trunc.html) returns DINT, truncates the fractional part toward zero; therefore, REAL_TO_INT in the IR is emitted as `DINT_TO_INT(TRUNC(x))`, REAL_TO_DINT emits `TRUNC(x)`. Do not select [CODESYS REAL_TO_INT](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_real_to.html), because that operation rounds. The two official pages were read on 2026-12-09. This is the CODESYS V3 profile. V2.3 TRUNC returns INT and is outside this profile.

### PLCopen XML and Siemens

XML declares INT/DINT/REAL using base types, with initialValue in the declaration. MOVE, ADD/SUB/MUL/DIV, INT_TO_REAL/DINT_TO_REAL/INT_TO_DINT, and LIMIT blocks have EN input, ENO/OUT outputs, inVariable operands, and an outVariable destination. REAL→integer uses a TRUNC block followed by DINT_TO_INT when required, following the same ST rule. executionOrderId increases in execution order for both comparisons and actions. Core XML does not change bytes. The TC6 XSD checks structure but does not confirm overloads, intermediate sizes, whether EN preserves the destination, or a runtime's MIN/-1 exception. When importing into an IDE, verify the contract and add equivalent ST logic if native block semantics differ.

GT/GE/LT/LE/EQ/NE comparisons run without EN and are combined with an AND block and the incoming Boolean path. This prevents a stale TRUE value when a branch is interrupted. Integer math uses INT_TO_LINT/DINT_TO_LINT blocks before the operation and LINT_TO_INT/LINT_TO_DINT afterward, as in ST.

Siemens exports a network description using CMP, MOVE, ADD/SUB/MUL/DIV, LIMIT, CONVERT/TRUNC, EN, and rung order. S7-1200 uses NORM_X/SCALE_X as the standard method for analog processing. Source `2858fe1bb0a9`, PDF pp.92, 268–269. Do not copy FX module ranges or addresses into Siemens. All exports remain `software_checked` only.

The FX3U device areas were cross-checked on pp.90–95 and 133–134. M normally ends at M7679. Do not use M7680–M7999. D7000–D7999 must remain ordinary data registers and must not be allocated as file registers. Analog initialization resets writable BOOL values with RST and writable numeric values with MOV/DMOV/DEMOV under M8002, so latched areas do not carry old state into a cold start. Warm restart is outside this profile.

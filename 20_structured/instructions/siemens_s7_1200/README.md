# Siemens S7-1200 — Basic Instructions, Phase 5.4, Package 1

The 56-record set is based on *SIMATIC S7-1200 Programmable Controller System Manual V4.6*, document code `2858fe1bb0a9`, physical PDF pp.193–224. The scope covers sections 8.1–8.5.8 through LIMIT. LAD is represented as LD, and SCL as ST. LD examples describe rungs, while ST examples use SCL syntax with illustrative tags.

| Group | PDF pages | Record count |
|---|---:|---:|
| Bit logic | 193–200 | 18 |
| Timer | 201–208 | 12 |
| Counter | 209–214 | 3 |
| Comparison | 214–218 | 10 |
| Mathematics | 218–224 | 13 |
| **Total** | **193–224** | **56** |

## Omitted Items

- Normally open and normally closed contacts (p.193) have graphical LAD symbols and descriptive names, but no element mnemonic in the text layer. `NOT` on p.194 is a separate power-flow inversion element.
- Normal and inverted coils (p.195) are omitted. The page illustrates two LAD coils graphically and shows the corresponding FBD boxes with the `=` and `/=` symbols.
- Section 8.4.4 on Variant and arrays (pp.216–218) is outside the scope. Its instructions are `EQ_Type`, `NE_Type`, `EQ_ElemType`, `NE_ElemType`, `IS_NULL`, `NOT_NULL`, and `IS_ARRAY`.

## S7-1200-Specific Details

- Each IEC timer requires `IEC_Timer` instance data in a DB. The SCL example calls it through an instance DB. The timer structure can be placed in a global DB or multi-instance DB to configure Retain. `TIME` is stored in milliseconds as DInt. The timer treats a negative PT as 0.
- TONR retains the elapsed time when IN turns OFF and resumes when IN turns ON again. On the TONR box, R = 1 resets the elapsed time and Q to 0. The TP, TON, TOF, and TONR coils are placed at the end of the LAD network. The RT coil resets ELAPSED, and the PT coil loads PRESET.
- Counter PV and CV support `SInt`, `Int`, `DInt`, `USInt`, `UInt`, and `UDInt`. For CTD, the record uses the Q condition from the separate description in Table 8-26 (CV ≤ 0), because Table 8-24 groups Q with QU under the CV ≥ PV condition.
- For value and range comparisons, select the data type on the LAD/FBD instruction element. Compared values must have matching types according to the corresponding table. OK and NOT_OK check Real or LReal according to the validity conditions on p.216.
- The records have been cross-checked against the source, but have not been compiled in TIA Portal or run on a PLC.

## Package 2 (S21)

The 46-record set is based on the same document `2858fe1bb0a9`, covering physical PDF pp.227–302, sections 8.6–8.10. LAD is represented as LD, SCL as ST, and FBD as FBD. LD examples describe rungs, and ST examples use SCL syntax. The records have been cross-checked against the source, but have not been compiled in TIA Portal or run on a PLC.

| Group | PDF pages | Record count |
|---|---:|---:|
| Copy and fill data (`data_transfer`) | 227–229, 235–236, 250–251 | 6 |
| Conversion (`conversion`) | 261–262, 266–269 | 7 |
| Program control (`program_control`) | 273–277, 280–287 | 11 |
| SCL statements (`st_statement`) | 288–294 | 9 |
| Word logic and value selection (`word_logic`) | 294–299 | 9 |
| Bit shift and rotate (`shift`) | 300–301 | 4 |
| **Total** | **227–302** | **46** |

### Not Extracted — Optional Package

- 8.6.2–8.6.3 Deserialize and Serialize.
- 8.6.5–8.6.8 SCATTER, GATHER, and variants.
- 8.6.10 Read and write memory areas, including PEEK and POKE.
- 8.6.11 Variant instructions, 8.6.12 array instructions, and 8.6.13 legacy instructions.
- 8.7.2 SCL conversion function table and 8.7.6 Variant conversion.
- 8.8.5 ENDIS_PW.

MOVE_BLK_VARIANT in 8.6.1 is outside this package's instruction list.

### S7-1200-Specific Details

- MOVE_BLK is interruptible and can process an interrupt during copying. The last element transferred is complete and consistent at the destination. Copying resumes after the interrupt OB finishes. UMOVE_BLK queues interrupts and processes them after copying is complete.
- SCALE_X calculates `OUT = VALUE × (MAX − MIN) + MIN`, where VALUE is Real or LReal and should be in the range 0.0 to 1.0. NORM_X calculates `OUT = (VALUE − MIN) / (MAX − MIN)`, producing a Real or LReal OUT in the range 0.0 to 1.0 when VALUE is between MIN and MAX and MAX > MIN. Inputs outside this range may produce results outside the intended range.
- ROUND selects the nearest integer and selects the even integer when the value is exactly halfway between two integers. TRUNC removes the fractional part toward zero.
- JMP and JMPN jump to the first instruction after LABEL. Labels are unique within the block, and the target and jump point must be in the same block. Jumps may be forward or backward, and multiple jump points may share a label. GOTO in SCL may jump from inside a loop, but cannot jump into a loop body.
- RE_TRIGR restarts the watchdog for the current scan. From firmware 2.2, the instruction can be used in any OB, and the extension limit is 10 times the configured maximum cycle time. If the limit expires and OB 80 exists, the CPU executes that OB. If OB 80 is absent, a second expiration in the same scan puts the CPU in STOP.
- GET_ERROR returns the detailed error structure, and GET_ERROR_ID returns the error code. When either instruction is placed in a block, the error is handled locally and the CPU does not write it to the diagnostic buffer. The first call reads the first error since the block started. Subsequent calls read the first error since the previous call. Each call allows the system to capture the next error.

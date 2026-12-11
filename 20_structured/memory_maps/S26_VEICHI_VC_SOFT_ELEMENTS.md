# S26 · Veichi VC soft elements

The Veichi source is *VEICHI VC Series Micro-PLC Programming Manual*, doc_id `8d9225e42bea`. Page numbers refer to the PDF pages indicated in the extract. VC2, VC3, and VC5 carry the label “Pianning” in Figure 3-1. A “blank” cell below is blank in the extract.

## Model Resource Table

| Prefix | VC1S | VC1 | VC2 — Planning per manual | VC3 — Planning per manual | VC5 — Planning per manual | Source |
|---|---|---|---|---|---|---|
| X / Y | 36 inputs, 24 outputs (X0–X47, Y0–Y27) | 128 inputs, 128 outputs (X0–X177, Y0–Y177) | 256 inputs, 256 outputs (X0–X377, Y0–Y377) | 512 inputs, 512 outputs (X0–X777, Y0–Y777) | 512 inputs, 512 outputs (X0–X777, Y0–Y777) | `8d9225e42bea` pp.48–50 |
| M | 2048 (M0–M2047) | 2048 (M0–M2047) | 2048 (M0–M2047) | 10240 (M0–M10239) | blank | `8d9225e42bea` pp.25, 49–51 |
| LM | 64 (LM0–LM63) | LM0–LM63, confirmed on p.25 | blank | blank | blank | `8d9225e42bea` pp.25, 49, 54 |
| SM | 512 (SM0–SM511) | 512 (SM0–SM511) | 1024 (SM0–SM1023) | blank | blank | `8d9225e42bea` pp.49, 53 |
| S | 1024 (S0–S1023) | 1024 (S0–S1023) | blank | 4096 (S0–S4095) | blank | `8d9225e42bea` pp.49, 51 |
| T | 256 (T0–T255) | 256 (T0–T255) | 256 (T0–T255) | 512 (T0–T511) | 512 (T0–T511) | `8d9225e42bea` pp.49, 51–52 |
| C | 256 (C0–C255) | 264 (C0–C263) | 256 (C0–C255) | 307 (C0–C307) | blank | `8d9225e42bea` pp.25, 49, 52, 58 |
| D | 8000 (D0–D7999) | 8000 (D0–D7999) | blank | 8000 (D0–D7999) | blank | `8d9225e42bea` pp.49, 52–53 |
| R | / | blank, R is also omitted from the separate table on p.25 | blank | 32768 (R0–R32767) | blank | `8d9225e42bea` pp.25, 49, 52–53 |
| V | 64 (V0–V63) | V0–V63, confirmed on p.25 | blank | blank | blank | `8d9225e42bea` pp.25, 49, 54, 57 |
| Z | 16 (Z0–Z15) | Z0–Z15, confirmed on p.25 | blank | blank | blank | `8d9225e42bea` pp.25, 49, 54–56 |
| SD | 512 (SD0–SD511) | 512 (SD0–SD511) | 1024 (SD0–SD1023) | 1024 (SD0–SD1024) | blank | `8d9225e42bea` pp.49, 53–54 |

## Function Groups and Saving Range

| Range | Model | Function | Power-down retention | Source |
|---|---|---|---|---|
| T0–T209 | VC1S, VC1 | 100 ms | Not retained through power loss | `8d9225e42bea` pp.31, 49, 51–52 |
| T210–T251 | VC1S, VC1 | 10 ms | Not retained through power loss | `8d9225e42bea` pp.31, 49, 51–52 |
| T252–T255 | VC1S, VC1 | 1 ms, interrupt trigger | Not retained through power loss | `8d9225e42bea` pp.31, 49, 51–52 |
| C0–C199 | VC1S, VC1 | Increment/cyclic counter 16 bit | Configurable | `8d9225e42bea` pp.28–31, 49, 52, 58 |
| C200–C235 | VC1S, VC1 | Increment and decrement counter 32 bit | Configurable | `8d9225e42bea` pp.28–31, 49, 52, 58 |
| C236–C255 | VC1S | 32-bit high-speed counter, according to the VC1S overall boundary | Configurable | `8d9225e42bea` pp.28–31, 49, 52 |
| C236–C263 | VC1 | 32-bit high-speed counter, according to the overall Chapter 3 boundary | Configurable | `8d9225e42bea` pp.28–31, 49, 52, 58 |
| S0–S19 / S20–S1023 | VC1S, VC1 | Initial / general step flag | Configurable | `8d9225e42bea` pp.28–31, 49, 51 |
| M0–M2047 / D0–D7999 | VC1S, VC1 | Auxiliary relay / data register | Configurable | `8d9225e42bea` pp.28–31, 49–53 |

- T and C have both a coil/counter bit and a current value. The 10 ms/100 ms timers are related to the scan cycle. TONR retains the timing coil and timing value when energy flow is OFF. The manual describes accumulation by instruction but does not specify a dedicated T range for TONR. The table of T retention through power loss applies only to VC2/3/5. `8d9225e42bea` pp.31, 51–52, 86–87.
- Saving Range in the System Block allows a group to be configured on VC1S/VC1. Data in the range is saved to EEPROM on power loss. The text states that a default setting exists but does not specify its exact boundaries. Retention for X/Y, LM, SM, V, Z, and SD is set to `unknown` because Chapter 3 provides no power-down retention rule for these areas. R is described as not being saved on power loss. `8d9225e42bea` pp.28–31, 50–54.
- Note 1 specifies octal addressing for X/Y. The address capacity in the table depends on the configuration used during hardware implementation. Note 4 requires avoiding reserved internal elements. Appendix C lists M1400–M1911 and D7700–D7763 for N:N, and D7500–D7755 for N:N enhanced mode. Note 5 specifies that LM/V are local to the program body and are cleared or have their values restored through interface parameter transfer on call/return. `8d9225e42bea` pp.49–50, 54, 373.
- `KnX`, `KnY`, `KnM`, `KnS`, `KnLM`, and `KnSM` combine n×4 bits from the base address. `K1X0` combines X0–X3. INT uses n=1–4, and DINT uses n=5–8. `D0Z0` with Z0=3 points to D3. Z contains a signed offset. SM and SD do not support Z addressing. Also check the operand's Indexing permission in instruction record S25. `8d9225e42bea` pp.54–58.
- For constants, Table 3-4 lists signed decimal, hex `16#`, octal `8#`, binary `2#`, and REAL scientific notation such as `-3.1415E-16`. K appears in the `Kn` bit-combination syntax. The constant table does not confirm the K/H/E prefix set used in Mitsubishi terminology. Two consecutive D/R words form 32 bits, with the high word at the first address, according to p.53. `8d9225e42bea` pp.53, 55, 57–58.

## Common SM and SD References

The R/W column applies to each address. The examples below preserve the identifiers and permissions from Appendix A/B. Blank model cells in the extract still require verification when using a special address on the target PLC. Where permissions are not separated by address, `read_write` in JSON represents an area with mixed permissions. Appendix A/B specifies R/W as the default for reserved SM elements and R for reserved SD elements.

| Address | Access | Meaning | Source |
|---|---|---|---|
| SM0 / SM1 / SM2 / SM3 | R | RUN / first-scan pulse after STOP → RUN / power-on pulse / system error | `8d9225e42bea` pp.53, 341 |
| SM10 / SM11 / SM12 | R | 10 ms / 100 ms / 1 s clock. Toggles every half-cycle. | `8d9225e42bea` pp.53, 341 |
| SM15 | R | Toggles every scan | `8d9225e42bea` p.341 |
| SM20–SM22 | R | Execution error flag, element index, parameter | `8d9225e42bea` p.342 |
| SM25 | R/W | Enables the X0 rising-edge interrupt | `8d9225e42bea` p.342 |
| SD03 / SD20 | R | System error code / latest execution error code | `8d9225e42bea` p.357 |
| SD30–SD32 | R | Current, minimum, and maximum scan time, in 0.1 ms units | `8d9225e42bea` p.358 |
| SD35–SD39 | R/W | Input filtering constant. The manual specifies configuration through the System Block. | `8d9225e42bea` p.358 |

## Source Discrepancies and Blank Cells

- VC1S X is listed as “36 inputs (X0–X47)”. The octal boundary covers 40 addresses. Y is listed as “24 outputs (Y0–Y27)”, corresponding to 24 addresses. JSON uses X47 and Y27, storing numeric values 39 and 23, respectively. `8d9225e42bea` pp.48–50.
- The VC1 counter is listed as “264 (C0–C263)” in Figure 3-1 and “256 (C0–C255)” in the separate VC1 table. JSON uses the Chapter 3 boundary C263, consistent with the overall high-speed group on p.52 and the DINT type on p.58. VC1S ends at C255 according to its model cell. `8d9225e42bea` pp.25, 49, 52, 58.
- VC3 Planning lists “307 (C0–C307)” and “1024 (SD0–SD1024)”. These boundaries include 308 and 1025 addresses, respectively. p.49 specifies three time-base groups through T255, while the VC3/VC5 Planning cells extend to T511. The T256–T511 range has no time base in the Chapter 3 classification table. `8d9225e42bea` pp.49, 51.
- Figure 3-1 lists M as Decimal, while Section 3.1.4 lists Octal. JSON uses Decimal according to the resource table. The table lists Z0–Z15, while the example uses Z20. JSON retains Z15 from the model table. The V section lists Boolean under Data type and word under Available forms. JSON uses word according to the INT/DINT operand table. `8d9225e42bea` pp.25, 49–50, 54, 56–57.
- p.50 lists digital filtering for X0–X17, while the VC1 table and Section 2.1.8 specify X0–X7 on the main module. p.52 lists the timer preset as “-32768 to -32767”, while the TONR example uses 5. The map stores only address boundaries and time bases and does not assign filter or preset limits from these statements. `8d9225e42bea` pp.26, 29, 50, 52, 87.
- LM/V/Z have separate VC1 data on p.25. R for VC1S is shown as “/”. R for VC1 is blank on p.49 and absent from the table on p.25. No R region has been created. Verification status is `source_checked`. It has not been tested in Auto Studio or on a PLC. `8d9225e42bea` pp.25, 49.

## Comparison with Existing Maps

| Function | Veichi VC1S / VC1 | Mitsubishi FX3U | Siemens S7-200 SMART | Siemens S7-1200 |
|---|---|---|---|---|
| Input | X octal, X0–X47 / X0–X177. `8d9225e42bea` pp.48–50 | X0–X367 octal. `42ccf0ec3a21` pp.90–93 | I0.0–I31.7 base process image, PROFINET depends on model. `e01b21f7169d` pp.67–68, 904–908 | I0.0–I1023.7, with immediate input `:P`. `2858fe1bb0a9` pp.25–27, 62–64, 87–91 |
| Output | Y octal, Y0–Y27 / Y0–Y177. `8d9225e42bea` pp.48–50 | Y0–Y367 octal. `42ccf0ec3a21` pp.90–93 | Q0.0–Q31.7 base process image, PROFINET depends on model. `e01b21f7169d` pp.67–68, 904–908 | Q0.0–Q1023.7, with immediate output `:P`. `2858fe1bb0a9` pp.25–27, 62–64, 87–91 |
| Internal relay | M and LM are local. `8d9225e42bea` pp.49–51, 54 | M0–M7679. `42ccf0ec3a21` pp.90–93, 95–105 | M0.0–M31.7 flag memory. `e01b21f7169d` pp.69, 905 | M bit memory, capacity depends on CPU. `2858fe1bb0a9` pp.25–26, 87–91 |
| Status relay | S0–S1023, step flags for SFC. `8d9225e42bea` pp.49, 51 | S0–S4095, state relay. `42ccf0ec3a21` pp.90–93, 95–105 | S0.0–S31.7, sequence control relay for SCR. `e01b21f7169d` pp.74, 905 | S22 has no separate S area. `2858fe1bb0a9` pp.87–91 |
| Timer | T, grouped by 100/10/1 ms. TONR accumulates by instruction. `8d9225e42bea` pp.49, 51–52, 86–87 | T grouped by 100/10/1 ms, with an accumulating range. `42ccf0ec3a21` pp.90–93, 100–105 | T has a time base by number and by TONR or TON/TOF group. `e01b21f7169d` pp.69, 358–360, 905 | IEC_Timer instance, 16 bytes. `2858fe1bb0a9` pp.28, 87, 90–91, 95 |
| Counter | C 16/32 bit, C236 onward is high-speed. `8d9225e42bea` pp.49, 52, 58 | Internal C 16/32 bit, C235–C255 high-speed. `42ccf0ec3a21` pp.90–93, 100–105, 119–121 | C0–C255, 16-bit INT current value. HC reads the high-speed value. `e01b21f7169d` pp.70, 248, 905 | IEC_Counter instance. HSC reads through a DWord in I. `2858fe1bb0a9` pp.28, 87, 90–91, 95, 528 |
| Data register | D word, V local word. `8d9225e42bea` pp.49, 52–54, 57 | D word, extended R. `42ccf0ec3a21` pp.90–93, 133–134, 141 | V is variable memory by model. `e01b21f7169d` pp.69, 905 | Global DB or MW. `2858fe1bb0a9` pp.82, 87–91, 94–95 |
| Index register | Z0–Z15, signed offset. `8d9225e42bea` pp.49, 54–56 | V0–V7, Z0–Z7. `42ccf0ec3a21` pp.90–93, 151 | Indirect access uses pointers in V, L, or AC1–AC3. `e01b21f7169d` pp.76–77 | S22 describes DB byte offsets and symbolic access but does not define an index-register area. `2858fe1bb0a9` pp.82, 88, 90–91 |
| SM / SD | SM0–SM511 and SD0–SD511, permissions by address. `8d9225e42bea` pp.49, 53–54, 341–342, 357–358 | Special relay M8000–M8511 and special register D8000–D8511. `42ccf0ec3a21` pp.90–93, 827 | Special memory SM, permissions by byte group. `e01b21f7169d` pp.865–868, 905 | System/clock memory allocated within M. `2858fe1bb0a9` pp.83–84 |
| Retention area | Saving Range for M/S/C/D, EEPROM. `8d9225e42bea` pp.28–31, 51–53 | Default, configurable, and fixed latch ranges by device. `42ccf0ec3a21` pp.44–46, 90–93 | Retentive Ranges for V/M and TONR/C current values. `e01b21f7169d` pp.137–138, 360 | Retain for the M range starting at MB0 and DB/instance DB according to configuration. `2858fe1bb0a9` pp.26, 62–64, 82 |

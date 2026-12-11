# Panasonic FP0R — Memory Areas (S31, Lane D)

Primary source: Command Manual WUME-FP0RPGR-01, `cf83f16babc5`, §31.1–31.4, physical PDF pages 890–893, 899–923. Cross-checked against User's Manual `ca75ee5fff0d`, pp.246–252, 266, and version `06eadfae76d4`, p.246. All page numbers in this document are 1-based PDF pages.

## Memory Area Table

| Device | Address range | Unit and function |
|---|---|---|
| X / WX | X0–X109F / WX0–WX109 | Input bit / 16-bit word, read |
| Y / WY | Y0–Y109F / WY0–WY109 | Bit ngõ ra / word 16 bit |
| R / WR | R0–R255F / WR0–WR255 | Internal relay / word |
| L / WL | L0–L127F / WL0–WL127 | Relay PLC link / word |
| T / C | T0–T1007 / C1008–C1023 | Timer/counter flags, 1024 points total; SR5 default allocation |
| SV / EV | SV0–SV1023 / EV0–EV1023 | Preset value / elapsed value words; use the corresponding T/C number |
| DT (C10/C14/C16) | DT0–DT12314 | 12315 words |
| DT (C32/T32/F32) | DT0–DT32764 | 32765 words |
| LD | LD0–LD255 | 256 word PLC link |
| Special R / special WR | R9000–R913F / WR900–WR913 | 224 bits, 14 words; function and access depend on the address |
| Special DT | DT90000–DT90439 | 440 words; read/write access is specified in each register table |
| I | I0–ID | 14 index registers, hexadecimal suffix, 16 bits |
| FL | No confirmed range | No region is defined. Tables §31.1 and §13.3 do not list FL |

Table sources: `cf83f16babc5` pp.890–891, 899–923; `ca75ee5fff0d` p.252. FL: User's Manual p.328 and `06eadfae76d4` p.320 describe file-register bank-switching instructions but do not confirm an FL area for FP0R.

## Address Syntax and Capacity

- X/Y/R/L use a decimal word portion, with the final digit representing hexadecimal bit 0–F. For example, R10F = word 10, bit 15 (linear index 175); WR10 contains the 16 bits R100–R10F. X109F = word 109, bit 15, point 1759. Sources `cf83f16babc5` pp.103, 890; `ca75ee5fff0d` p.252.
- WX/WY/WR/WL, DT/LD, SV/EV, and T/C use decimal suffixes. I0–ID use hexadecimal suffixes. A word is 16 bits. Sources `cf83f16babc5` p.890; `ca75ee5fff0d` p.252.
- Operation-memory capacity is not the same as the number of physical terminals. CPU C10 has X0–X5, Y0–Y3; C14 has X0–X7, Y0–Y5; C16 has X0–X7, Y0–Y7; C32/T32/F32 have X0–XF, Y0–YF. Expansion units have separate allocations. Source `ca75ee5fff0d` pp.250–251.
- PLC link 0/1 ranges and send/receive areas are defined by system registers 40–55. Check write permissions against the configuration. Source `cf83f16babc5` p.893.
- T/C are status bits. SV and EV are separate words. The LD example in the manual works as follows: when X0 is ON, F0 MV sets SV5 = K30. When X1 is ON, the timer is activated, the value in SV5 is transferred to EV5, and EV5 counts down to 0, turning T5 ON. If SV changes while counting, the new value is used at the next activation. Source `cf83f16babc5` pp.75–76. There is no ST example in this section.

## Hold / Non-Hold

Hold retains the state when power is turned off or the PLC switches from RUN → PROG. Non-hold areas are reset. C10/C14/C16/C32 have fixed allocations, while T32/F32 allocations are configured through system registers. Sources `cf83f16babc5` pp.891–892; `ca75ee5fff0d` pp.247, 252.

| Model | Hold/backup areas and limits |
|---|---|
| C10/C14/C16 | C1008–C1023 (contact and EV), R2480–R255F (WR248–WR255), DT12000–DT12314; automatic backup table for power loss |
| C32 | C1008–C1023 (contact and EV), R2480–R255F, DT32450–DT32764; automatic backup table for power loss |
| T32 | The automatic backup table lists the same ranges as C32. RAM is battery-backed, with hold behavior depending on SR |
| F32 | Backup RAM for T/C, R, L, LD, and DT areas. Hold behavior depends on SR. The automatic flash backup table shows “-” |

Source `ca75ee5fff0d` p.247. For fixed-allocation models, JSON uses the listed automatic-backup area as the hold boundary. SV is generally non-hold according to Command Manual pp.75–76, but the backup table does not confirm a separate allocation for every SV, so JSON uses unknown for SV on fixed-allocation models. The F12/P13 backup mechanism is described on p.247 and must be distinguished from automatic backup.

| SR (T32/F32, except shared SR5) | Default | Range |
|---|---:|---|
| 5 — Counter starting address | 1008 | 0–1024 |
| 6 — Hold T/C | 1008 | 0–1024 |
| 7 — Hold R/WR (word) | 248 | 0–256 |
| 8 — Hold DT | 0 | 0–32765 |
| 10/11 — Hold L/WL (word) link 0/1 | 0 / 64 | 0–64 / 64–128 |
| 12/13 — Hold LD link 0/1 | 0 / 128 | 0–128 / 128–256 |
| 14 — Step ladder | Non-hold | Hold/Non-hold |

Sources `cf83f16babc5` p.892 and `ca75ee5fff0d` p.266. The parser uses the default T/C allocation and does not read the configuration from the PLC.

## Special Registers and Constants

R9010 is always ON, R9011 is always OFF, and R9012 toggles every scan. DT90000 contains the self-diagnostic error code (read). DT90022–DT90024 contain the current/minimum/maximum scan time in 0.1 ms units (read). Special areas include both reserved addresses and instruction-dependent addresses. JSON uses access=reserved for the unclassified common range and gives precedence to read subregions with explicit sources. Consult the complete table before using each bit/word. Source `cf83f16babc5` pp.899–923.

| Constant | Range printed in the manual |
|---|---|
| K 16 bit | K-32768 to K32767 |
| K 32 bit | K-2147483648 to K2147483647 |
| H 16 bit | H0 to HFFFF |
| H 32 bit | H0 to HFFFFFFFF |
| f/F | The source prints the negative range as F-1.175494 × 10^-38 to F-3.402823 × 10^38. The positive exponent differs between manuals (see below). |

Sources `cf83f16babc5` p.890, `ca75ee5fff0d` p.252, and `06eadfae76d4` p.246. K/H/f are literals. Schema memory_map 1.0 does not represent signed or real bounds and does not treat constants as address areas, so the table is retained here.

## Source Discrepancies Requiring PDF Review

1. T32 battery depletion: Command Manual p.891 and User's Manual `ca75ee5fff0d` p.247 state that the value is cleared to 0 at the next power-up if the hold area becomes indeterminate. User's Manual p.252 and version `06eadfae76d4` p.246 state “may be indefinite (Not cleared to 0)”. The state after battery depletion is not guaranteed.
2. `ca75ee5fff0d` p.246 prints 440 words DT90000–DT90443. p.252 and Command Manual p.890 print DT90000–DT90439, and table §31.4 ends at DT90439 on p.923. JSON uses the §31.1 boundary.
3. Command Manual p.890 prints the positive limit as F3.402823 × 10^-38, while the two User's Manuals on pp.252/246 print 10^38. Preserve the discrepancy. Do not correct the value.
4. Command Manual p.907 has the heading WR910 followed by entries R911x–R913x. Check the PDF layout. The R9000–R913F range is confirmed by the 224-point table on p.890 and the final address on p.907.
5. The extracted special-DT table contains merged or blank R/W cells. For example, on p.908, the description for DT90014–DT90016 permits read/write through specific instructions, but the W column is blank. No general permissions have been assigned to these entries.

## Functional Comparison

| Vai trò | Panasonic FP0R | Mitsubishi FX3U | Omron CP1H/CP1L | Siemens S7-1200 | Veichi VC1/VC1S |
|---|---|---|---|---|---|
| Input/output bit | X/Y, decimal word + hex bit | X/Y octal | CIO word.bit | I/Q byte.bit | X/Y octal |
| Internal relay | R/WR | M | W/H/CIO by allocation | M | M |
| 16-bit data | DT | D | D | MW/DBW with suitable absolute addressing | D |
| Timer/counter | T/C flags; SV/EV words share the same number | T/C by element | T/C PV and completion flag | IEC timer/counter instance | T/C element |
| Hold | R/DT/EV fixed or SR-dependent by model | M/D by latch area | H/DM and hold settings | M/DB by configuration | M/D by Saving Range |
| System | R9000+, DT90000+ | Special M/D | A, P_ flags | Configured system/clock memory | SM/SD |
| Index | I0–ID | V/Z | IR/DR | Indirect addressing depends on language/block | Z |
| PLC link | L/WL/LD | Network-dependent | CIO/data area, network-dependent | Connection-configuration-dependent | Network-dependent |

Compare functional roles only. Do not infer 1:1 address migration. The Panasonic sources are listed above. Existing maps include FX3U `42ccf0ec3a21` pp.44–46, 90–105, 133–134, 151; Omron CP1 `54e35e85ab3a` pp.25, 40–43, 93–95, 120–125, 146–151, 304–306; S7-1200 `2858fe1bb0a9` pp.25–28, 81–95; and Veichi VC `8d9225e42bea` pp.28–31, 47–58.

## JSON / MCP Representation

Schema 1.0 retains addressing=suffix. X/Y/R/L use start/end as linear bit indices, while radix=10 describes the stored integer. A separate parser calculates word ×16 + bit. I uses radix=16, while words and T/C use radix=10. The model is recorded in the region name. The FP0R family returns the regions applicable to each model, while the C10/C14/C16/C32/T32/F32 family filters to the correct group. Read subregions in system ranges take precedence over the common reserved region. Names with the same prefix across vendors are distinguished by family. The result is `source_checked` and has not been run on a PLC.

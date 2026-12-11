# Omron CP1H / CP1L – I/O memory (S30)

Main source: W451, doc_id `54e35e85ab3a`. The page numbers below are physical PDF pages (1-based). The ranges are operand ranges in the manual; actual I/O layout and per-bit write permissions depend on the CPU, configuration, and instruction.

| Area | Address range | Access / retention | W451 page |
|---|---|---|---|
| CIO | 0–6143, bit .00–.15 | Read/write by function; I/O state may be retained by IOM Hold | 40–41, 120–122, 146, 151, 980 |
| W | W0–W511, .00–.15 | Read/write; retention on power loss not confirmed | 41, 120–122, 146, 980 |
| H | H0–H511, .00–.15 | Read/write, battery-backed | 25, 40, 120–122, 151 |
| A | A0–A447, .00–.15 | Read-only according to the operand table | 120, 122, 146, 148, 304 |
| A | A448–A959, .00–.15 | Allowed as destination operands; check the function of each bit | 120, 122, 146, 148, 205–206 |
| T | T0000–T4095 | PV word and completion flag; retained when IOM Hold and PLC Setup are configured accordingly | 41, 94, 122, 205–206, 304–305 |
| C | C0000–C4095 | PV word and completion flag; battery-backed | 25, 41, 122, 229, 304–305 |
| D (CP1H X/XA/Y, CP1L M 30/40 I/O) | D0–D32767 | Word; battery-backed | 25, 41, 121–123 |
| D (CP1L L 14/20 I/O) | D0–D9999; D32000–D32767 | Word; battery-backed | 25, 121–123 |
| TR | TR0–TR15 | Temporary bits for LD/OUT in mnemonics | 122, 140, 146 |
| IR | IR0–IR15 | Address registers; 32-bit operand | 42–43, 93–94, 277–278, 283–284, 304–306 |
| DR | DR0–DR15 | Thanh ghi offset; operand 16 bit | 42–43, 93–94, 275, 300–302 |
| TK | TK00–TK31 | Read task READY flag; INI/WAIT OFF | 95, 122 |

## Syntax and limits

- CIO can omit the prefix (`0.00`, `10`); word.bit uses bit 00–15. W/H/A follow the same rule. D is a word. Do not use D.bit as a direct LD/OUT operand (W451 pp. 40–43, 122–123, 146). Some bit-test instructions have a separate bit-number operand.
- T/C share the same number for PV and Completion Flag. MOVR(560) obtains the flag address, and MOVRW(561) obtains the PV address (pp. 41, 304–305).
- `@D` uses binary contents 0–32767, while `*D` uses BCD 0–9999. IR can use a constant offset −2048..2047 or a signed-binary offset in DR. CP1L does not auto-increment/decrement when P_ER/P_AER is used in the instruction (pp. 41–43). The parser currently supports direct-address lookup only.
- IR/DR can be independent per task or shared, depending on CX-Programmer configuration. In an interrupt task, initialize them before use; the value from before the interrupt is restored (pp. 93–94). IR/DR width in JSON is based on the MOVL/ZCPL and DIST/ZCP operands (pp. 275–284, 300–302).
- Condition Flags are global symbols: P_ER, P_AER, P_CY, P_GT, P_EQ, P_LT, P_N, P_OF, P_UF, P_GE, P_NE, P_LE, P_On, P_Off (p. 121). The manual uses A1/A0 in the operand table on p. 122 and ON/OFF on p. 125. Preserve this notation difference. The flags are cleared before each task; CCS(282)/CCL(283) are used to switch state between program sections (p. 94).
- No differences in the common-area ranges for CP1H X/XA/Y are confirmed in the tables used. CIO ranges 0–999 and 2000–2959 are called I/O Bit Area and Special I/O Unit Bit Area in specific instructions (pp. 802–804); this is insufficient to map the I/O terminals for each CPU.

## Retention và flash

W451 p. 25 confirms that the program and parameters are written automatically to flash when downloaded to the CPU. DM, HR, counter PV, and Completion Flag are not written to flash by this operation; the battery retains the data, and A402.04 indicates a battery warning. p. 151 describes CIO bit retention when IOM Hold and the PLC Setup hold setting are configured accordingly. p. 980 states that during a severe system error, IOM Hold OFF clears CIO/W/T/IR/DR; physical outputs are OFF even when IOM Hold is ON.

Timers T0000–0015 continue updating PV while the task is on standby, while T0016–4095 hold PV during standby (p. 94). A500.12 and the protection bit in PLC Setup allow timers to be retained through power loss (pp. 205–206). The table on p. 205 lists PV 0000 after power loss, while the description on p. 206 states PV=SV. Check the PDF and retain both statements. A counter can be reset using First Cycle Flag A200.11 if needed (p. 229).

CP1L L has a high direct DM range starting at D32000, while the indirect operand table on the same p. 122 lists @D30000 and *D30000. Do not use indirect ranges to extend the direct range.

## Functional comparison with existing memory maps

The areas below are equivalent in role at a high level; there is no 1:1 address-conversion rule. Check the corresponding JSON and manual before migrating a program.

| Vai trò | Omron CP1H/CP1L (W451) | Mitsubishi FX3U | Siemens S7-1200 | Veichi VC |
|---|---|---|---|---|
| I/O | CIO word.bit | X/Y, octal, X0–X367/Y0–Y367 | I/Q byte.bit, bytes 0–1023 | VC1S X0–47/Y0–27; VC1 X/Y0–177 (octal) |
| Internal bit | W/H, CIO by allocation | M; retention by area | M byte.bit, configurable retention | M0–2047, configurable retention |
| Holding | H0–511 | M1024–7679, D512–7999 retained; some M/D areas configurable | M/DB by retention configuration | M/D by retention configuration |
| Data | D by model | D0–7999 by area | DB, MW/MD by configuration and CPU | D0–7999 |
| Timer/counter | T/C0–4095, PV and flag | T/C elements, 16/32 bit depending on counter | IEC timers/counters, instance data | T0–255; C by area, 16/32 bit and CPU |
| System | A, P_ flags | Special M/D | System/clock memory by configuration | SM/SD |
| Index/offset | IR/DR | V/Z | Indirect addressing by language and block | Z0–15 |

Comparison sources from existing JSON files: FX3U doc_id `42ccf0ec3a21` pp. 44–46, 90–105, 133–134, 151; S7-1200 doc_id `2858fe1bb0a9` pp. 25–28, 81–95 (M bytes 0–4095 on CPU1211/1212, 0–8191 on other CPUs are mapped; DB has no direct numeric address range in the map); Veichi VC doc_id `8d9225e42bea` pp. 28–31, 47–58. For Omron, see the source table above.

## Schema representation and unmapped scope

Schema 1.0 has only `suffix` and `byte_bit`. JSON uses `suffix` with start/end as decimal word indexes (16 bit), not byte offsets. T/C/TR/TK/IR/DR use `element`. For T/C, unit_bits=16 represents PV; the 1-bit completion flag uses the same number. Condition Flags have no numeric range, so the symbol list is stored here. Access permissions represent operand scope and do not confirm write permission for every hardware bit. Unconfirmed retention is marked unknown. `map_address` distinguishes CP1H, CP1L L, and CP1L M; generic CP1L returns ranges by model.

CP1E W483 doc_id `a06e9257be1d` pp. 38–39 lists operand types but does not sufficiently confirm the numeric ranges of memory areas, so no CP1E map was created. p. 21 describes backing up DM to flash on CP1E; do not apply this rule to CP1H/CP1L.

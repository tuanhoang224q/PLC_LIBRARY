# Vendor-specific project mapping

Use the proposed address table in README. The Base stream is wild; the adapter normalizes both measurement channels to REAL L/min and BOOL quality. The HMI writes RatioRequest, selects Auto/Manual and reads RatioSet, PigmentSP and ActualRatio along with RatioValid.

## Siemens S7-1200

Use I0.0..I0.7, Q0.0..Q0.6 and M0.0..M1.1 as specified in README. Allocate REAL at MD20..MD56 in 4-byte increments; symbolic DB tags may be used during implementation. TON BaseTimer 3 s and RatioTimer 10 s with separate instances; follow the rung order in siemens_lad.md. Use contacts and coil, SET/RESET in priority order, REAL comparisons and MOVE, MUL, DIV, ADD, SUB operations with EN as in IR. Source `2858fe1bb0a9` PDF 81-95, 196-220, 227-229. Non-retentive data, cyclic call every 100 ms.

## Mitsubishi FX3U and FX5U

FX3U uses X000..X007, Y000..Y006, M0..M9, D0..D19 as specified in README. REAL uses D pairs; do not overwrite half of a pair. Automatically exported IL uses temporary areas M7000..M7679 and D7000..D7999; check the CPU memory areas. T0 K30, T1 K100 with a 100 ms time base; M8000 and M8002 follow the exporter initialization logic. LD/LDI, OUT, SET/RST; DECMP, DEMOV, DEADD/DESUB/DEMUL/DEDIV as in the IL file. Source `42ccf0ec3a21` PDF 90-105, 133-134, 185-204, 489-492, 507-510, 827, 867.

FX5U uses corresponding tags/addresses; check the device configuration and timer time base on the target CPU; convert OUT and TON logic according to `31932c6bc71b` PDF 55-56, 138-140. The IL file is for FX3U; convert to corresponding GX Works3 instructions and verify REAL, timer and temporary areas before downloading.

## CODESYS

Use program.st or PLCopen XML, map I/O on the target device using tags. Separate TON instances per IEC `63b123cc9026` PDF 40-41, PT T#3s and T#10s; task 100 ms, non-RETAIN variables. Execute rungs in order, retaining DIV EN and Trip priority. Check syntax, import and test-run using the specific runtime version.

All three platforms require verification of healthy NC signals, de-energized valve closure and measurement quality. Software MCR does not replace a hardwired safety circuit.

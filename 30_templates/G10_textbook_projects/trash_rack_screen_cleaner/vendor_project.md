# PLC project mapping for the trash rack screen cleaner

Preserve tag names and rung order in the IR. The proposed address table is in README. Call each timer/counter once per scan, including when IN/CU is FALSE, and read Q after the call. Counter reset takes priority, and CV saturates at PV according to the profile. The motor command controls the contactor circuit with independent feedback.

## Siemens S7-1200

- Use I0.0-I1.3, Q0.0-Q0.6 and M0.0-M2.4 as specified in README. Check for address overlap, non-retentive M memory and system/clock memory areas. 2858fe1bb0a9, PDF pages 81-91.
- Seven separate IEC TON instances with respective PT values of 5, 20, 30, 3, 10, 5, 30 s. Two CTU instances with PV=2 and PV=4, reset input R. 2858fe1bb0a9, PDF pages 201-211. If CV continues to increase beyond PV, check how to ensure saturation according to the IR and edge behavior during reset. Build networks according to siemens_lad.md and test on the target CPU.
- For actual scheduling, set IntervalTimer PT=T#30m after verifying the scheduling method. PT 30 s is used for the training rig. Configure non-retentive instance DBs.

## Mitsubishi FX3U

- Use X000-X013, Y000-Y006, M0-M20, T0-T6, C0-C1 as specified in README. X/Y use octal addressing; timer and counter use decimal addressing. Check non-retentive memory areas. 42ccf0ec3a21, PDF pages 90-109.
- Timer T0-T6 use a 100 ms time base, OUT T with K50, K200, K300, K30, K100, K50, K300; actual timing of 30 minutes uses K18000. Counter OUT C0 K2 and OUT C1 K4, RST Cn after OUT to give reset priority. 42ccf0ec3a21, PDF pages 96-109.
- LD/LDI, AND/ANI, OR/ORI, ANB/ORB and OUT according to 42ccf0ec3a21, PDF pages 185-204. program.fx3u.il is a reference mnemonic list for GX Works; the import format has not been verified.

## Mitsubishi FX5U

- Port according to tags and rung order in GX Works3, selecting non-retentive memory areas according to the CPU configuration. IEC CTU CU/R/PV/Q and TON IN/PT/Q, source 31932c6bc71b, PDF pages 1382-1383, 1393-1394.
- Select PT/PV according to README, ensure reset and saturation according to the IR, and verify instance types and signatures in the IDE. The FX3U mnemonic list must be adapted to FX5U.

## CODESYS

- Use program.st or program.plcopen.xml as a reference; create I/O tags, a cyclic task, variables and instances without RETAIN/PERSISTENT. 63b123cc9026, PDF pages 39-41, describes IEC CTU/TON.
- CODESYS Standard signatures according to the library conversion rules: TON IN/PT, CTU CU/RESET/PV (WORD), Q. Verify the Standard library, CV saturation, execution order and import/build on the target.

## Training rig acceptance testing

Measure response times and check I/O states, sensor edges, stopping at each step, faults and reset, counting four blockage cycles and Hand lockout. Emergency stop and energy isolation must be independent of PLC logic. Verification level software_checked.

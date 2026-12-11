# Project mapping by PLC

## Adapter analog

Raw is a signed INT with 0..27648 corresponding to 4..20 mA. SignalOK is the diagnostic status and must be FALSE on wire break or out-of-range conditions if the module clamps the value. Raw values below 0 or above 27648 also cause SensorFault. Configure and calibrate according to the actual module. Do not assign unspecified module registers.

## Siemens S7-1200

- Suggested addresses per README: I0.0..I1.0, Q0.0..Q0.7, MW10, MD12..MD48, M0.0..M1.2. Check Device Configuration and ensure memory areas do not overlap. Analog tags are normalized adapter values. Source `2858fe1bb0a9`, pp. 81-95.
- Call LowDelay, HighDelay, ProgressTimer once per scan, IEC TON PT 300 ms, 300 ms, 2 s; read Q after the calls. Source `63b123cc9026`, pp. 40-41. Task 100 ms, non-retentive state on cold start.
- NORM_X/SCALE_X may be used for scale if the PV hold-on-fault behavior is preserved and the range and ENO are checked. Source `2858fe1bb0a9`, pp. 268-269. The generated Network in siemens_lad.md has not been built in TIA.

## Mitsubishi FX3U

- Per bindings, use X000..X010, Y000..Y007 (octal), M0..M10, T0..T2, D0 and REAL register pairs D2..D20. Timer 100 ms with K3, K3, K20. Source `42ccf0ec3a21`, pp. 90-105.
- Automatically generated IL uses LD/LDI, ANB/ORB, OUT, SET/RST, FLT, DECMP and REAL arithmetic DEADD/DESUB/DEMUL/DEDIV. Source `42ccf0ec3a21`, pp. 185-193, 201-204, 489-492, 507-510, 519-520. Reserve temporary areas M7000..M7679 and D7000..D7999; initialize RawSpan to 27648, with no state retention.
- For example, FX3U-4AD mode 4 has a range of 0..4000 corresponding to 4..20 mA, per `0c230f03bb59`, p. 98. The adapter must convert to the assumed range of 0..27648 and preserve diagnostics; do not treat 27648 as the native module range.

## Mitsubishi FX5U

- Port the logic and tag names to GX Works3, configure timer and non-retentive areas. Source `31932c6bc71b`, pp. 55-56, 138-140 (OUT and timer). Confirm time base, REAL instructions and the analog range of the specific module; FX3U IL is reference material.

## CODESYS

- Refer to program.st and program.plcopen.xml, assign I/O according to the device and task 100 ms. IEC TON instance with IN/PT/Q per `63b123cc9026`, pp. 40-41. State variables are non-RETAIN/PERSISTENT, read Q after the call.
- Confirm signed INT, REAL, scale, diagnostic and scan order. Not yet imported/compiled on target.

## Training rig acceptance testing

Check polarity, wire break, thresholds, filtering, high-level trip, timeout, reset, mode change and cold start. Emergency stop and protection circuits are independent hardware circuits; this logic is for educational use.

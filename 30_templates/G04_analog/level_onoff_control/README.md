# Two-threshold level-based pump control

`level_onoff_control` - phase 6.4 - S37 flow D - `analog_v1` - `software_checked`.

## Use cases

Learning and demonstration-rig template and a starting point for design. The control logic is an internal design and must be separately validated for the actual process.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Raw | INT | input | D0 |
| Level | REAL | input | D2 |
| StartLevel | REAL | input | D4 |
| StopLevel | REAL | input | D6 |
| HighLevel | REAL | input | D8 |
| Auto | BOOL | input | X000 |
| ManualRequest | BOOL | input | X001 |
| Enable | BOOL | input | X002 |
| DryRunOK | BOOL | input | X003 |
| OverloadOK | BOOL | input | X004 |
| SensorOK | BOOL | input | X005 |
| RangeOK | BOOL | internal | M0 |
| RawOK | BOOL | internal | M1 |
| AutoDemand | BOOL | internal | M2 |
| Pump | BOOL | output | Y000 |
| HighAlarm | BOOL | output | Y001 |

Assumes **FX3U-4AD, mode 4, 4-20 mA current, RAW 0..4000** according to `0c230f03bb59`, PDF page 98. The REAL value is normalized outside this template according to the actual sensor range. Do not assume the RAW range applies to every module, and do not treat a D input as an automatic hardware I/O image. The module must be configured, its buffer/module data read, wire breaks detected, and scaling performed in a separate I/O layer. REAL uses two consecutive D registers starting at an even address.

## Formula and rung

- `AutoDemand := Permit AND ((Level < StartLevel) OR (AutoDemand AND Level <= StopLevel))`, where `Permit = Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK`.
- `Pump := Permit AND ((Auto AND AutoDemand) OR (NOT Auto AND ManualRequest))`.
- `HighAlarm := (Level > HighLevel) OR (Level > 100)`. `RawOK` checks RAW INT within 0..4000; `RangeOK` checks 0 <= Level <= 100 and 0 <= StartLevel < StopLevel <= 100, with HighLevel in 0..100. Comparisons use REAL, not EQ/NE.

| Rung | Action |
|---|---|
| r1 | Validate engineering-unit inputs |
| r2 | Validate mode-4 raw value |
| r3 | Auto hysteresis: on below Start, off above Stop |
| r4 | Pump output gated in both modes |
| r5 | High-level alarm, including out-of-range high |

## Safety, assumptions and limitations

- `Pump => Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK`. Manual mode must also satisfy the permissive conditions.
- When a permissive condition is lost, `AutoDemand` is cleared; after recovery between the two thresholds, the level must drop below StartLevel before restarting.
- `SensorOK` is provided by external diagnostics because a 4-20 mA wire break may not be detected by checking only the REAL value after scaling. `HighAlarm` is not latched. A separate alarm may be required when the sensor is faulty.
- Independent dry-run, tank-overflow, and hardware E-Stop protection is required. Do not use this template alone to protect personnel or equipment.

- Each scan is 100 ms in the model, with rungs processed from top to bottom. BOOL variables and states are non-retentive on cold start. No timer/PID is used. No division by a variable that could be 0 is performed.
- Output commands are logic commands for simulation. They do not verify electrical conditions, contact faults, contactor status, or prevention of automatic restart on actual equipment.

## Vendor-specific mapping

- FX3U/FX5: use scan-retentive state bits and REAL comparisons for the hysteresis band. Place output interlocks after the latch logic.

- FX3U: use FNC110 DECMP for REAL comparison, DEMOV for REAL move, and DEADD/DESUB/DEDIV for arithmetic operations. Verify the module and buffer numbers in GX Works.
- FX5: use floating-point comparison/math with the corresponding analog module configuration in GX Works3. Confirm the scaling values for the installed module.
- S7-1200: raw values can be processed with NORM_X followed by SCALE_X. Implement hysteresis and interlocks in LAD/FBD. Evaluate analog error codes in the channel configuration.
- CODESYS: use REAL, arithmetic, and scan-memory bits with protective conditions. Verify I/O mapping and the target runtime.

## Files and regeneration

`program.ladder.json` is the source of truth. Run `python tools/ladder_ir.py export 30_templates/G04_analog/level_onoff_control/program.ladder.json --out 30_templates/G04_analog/level_onoff_control` to generate `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md`. `testcases.json` contains the scenarios and invariants.

## Testing

4 multi-scan scenarios and boundary cases. Command: `python tools/evaluate_templates.py --group G04_analog --only level_onoff_control --no-report`. Schema, ST/IL model, XSD, and mutation testing with recorded results are documented in `tracking/s37_review_sample.json`. Status is `software_checked`. It has not been built/imported in a vendor IDE or tested on a physical PLC.

## Sources (PDF pages read, 1-based)

- `0c230f03bb59` trang 98: FX3U-4AD mode 4, 4-20 mA, 0..4000.
- `42ccf0ec3a21` p.489: REAL comparison using ECMP/DECMP.
- `42ccf0ec3a21` pp.507-510: REAL addition, subtraction, multiplication, and division.
- `2858fe1bb0a9` trang 268-269: NORM_X/SCALE_X.

The thresholds, latch calculation, and safety logic in this example are internal design choices and are not formulas validated by the manual.

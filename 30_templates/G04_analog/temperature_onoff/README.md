# Two-threshold ON/OFF heating with overtemperature lockout

`temperature_onoff` - phase 6.4 - S37 flow D - `analog_v1` - `software_checked`.

## Use cases

Learning and demonstration-rig template and a starting point for design. The control logic is an internal design and must be separately validated for the actual process.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Raw | INT | input | D0 |
| Temp | REAL | input | D2 |
| SP | REAL | input | D4 |
| Band | REAL | input | D6 |
| OverTempLimit | REAL | input | D8 |
| SensorFault | BOOL | input | X001 |
| Reset | BOOL | input | X002 |
| SPUsed | REAL | internal | D10 |
| HalfBand | REAL | internal | D12 |
| LowThreshold | REAL | internal | D14 |
| HighThreshold | REAL | internal | D16 |
| BandOK | BOOL | internal | M0 |
| TempOK | BOOL | internal | M1 |
| RawOK | BOOL | internal | M2 |
| HeatDemand | BOOL | internal | M3 |
| OverTempTrip | BOOL | internal | M4 |
| Heater | BOOL | output | Y000 |

Assumes **FX3U-4AD, mode 4, 4-20 mA current, RAW 0..4000** according to `0c230f03bb59`, PDF page 98. The REAL value is normalized outside this template according to the actual sensor range. Do not assume the RAW range applies to every module, and do not treat a D input as an automatic hardware I/O image. The module must be configured, its buffer/module data read, wire breaks detected, and scaling performed in a separate I/O layer. REAL uses two consecutive D registers starting at an even address.

## Formula and rung

- `SPUsed := MIN(150, MAX(0, SP))` is implemented using `move` and two REAL compare+move rungs.
- `HalfBand := Band / 2.0`; `LowThreshold := SPUsed - HalfBand`; `HighThreshold := SPUsed + HalfBand`. The denominator 2.0 is a REAL constant different from 0.
- `HeatDemand := Permit AND ((Temp < LowThreshold) OR (HeatDemand AND Temp <= HighThreshold))`. Heater follows HeatDemand and the interlock.
- `OverTempTrip` is SET when `Temp >= OverTempLimit`, and RESET only when `Reset AND NOT SensorFault AND Temp < OverTempLimit`. SET executes after RESET, so the current fault takes priority. `RawOK` when RAW INT is 0..4000; `BandOK` when 0 < Band <= 100; `TempOK` when -50 <= Temp <= 200.

| Rung | Action |
|---|---|
| r1 | Copy requested SP when enabled |
| r2 | Clamp SP lower edge |
| r3 | Clamp SP upper edge |
| r4 | Require positive bounded band |
| r5 | Validate sensor engineering temperature |
| r6 | Validate mode-4 raw value |
| r7 | Calculate band half |
| r8 | Calculate low threshold |
| r9 | Calculate high threshold |
| r10 | Reset trip if cool and sensor healthy |
| r11 | Latch overtemp at limit |
| r12 | Heat-demand hysteresis |
| r13 | Heater must satisfy all interlocks |

## Safety, assumptions and limitations

- `Heater => Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK`. SP limit 0..150 °C, Band 0..100 °C (Band=0 is not accepted).
- **An overtemperature limiter and an independent hardware contactor cut-off circuit are mandatory**, independent of the PLC or this software. Use a sensor fault response, thermal relay, and failsafe designed/evaluated separately.
- Trip is latched during operation, but cold start clears the state according to the profile. A real system needs trip retention or an appropriate hardware safety lockout.
- When `Enable` is FALSE, retain SPUsed and calculated thresholds; switch Heater off immediately. The actual OverTempLimit setting must be within the process safety range. The example does not validate that setting.

- Each scan is 100 ms in the model, with rungs processed from top to bottom. BOOL variables and states are non-retentive on cold start. No timer/PID is used. No division by a variable that could be 0 is performed.
- Output commands are logic commands for simulation. They do not verify electrical conditions, contact faults, contactor status, or prevention of automatic restart on actual equipment.

## Vendor-specific mapping

- S7-1200/1500 can use NORM_X/SCALE_X for input and two-threshold ON/OFF logic. PID_Compact is an alternative control method after design and tuning, and is not implemented by this profile.

- FX3U: use FNC110 DECMP for REAL comparison, DEMOV for REAL move, and DEADD/DESUB/DEDIV for arithmetic operations. Verify the module and buffer numbers in GX Works.
- FX5: use floating-point comparison/math with the corresponding analog module configuration in GX Works3. Confirm the scaling values for the installed module.
- S7-1200: raw values can be processed with NORM_X followed by SCALE_X. Implement hysteresis and interlocks in LAD/FBD. Evaluate analog error codes in the channel configuration.
- CODESYS: use REAL, arithmetic, and scan-memory bits with protective conditions. Verify I/O mapping and the target runtime.

## Files and regeneration

`program.ladder.json` is the source of truth. Run `python tools/ladder_ir.py export 30_templates/G04_analog/temperature_onoff/program.ladder.json --out 30_templates/G04_analog/temperature_onoff` to generate `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md`. `testcases.json` contains scenarios and invariants.

## Testing

4 multi-scan scenarios and boundary cases. Command: `python tools/evaluate_templates.py --group G04_analog --only temperature_onoff --no-report`. Verification of schema, ST/IL models, XSD, and mutation testing is recorded in `tracking/s37_review_sample.json`. Level `software_checked`, not built/imported in a vendor IDE or tested on a real PLC.

## Sources (PDF pages read, 1-based)

- `0c230f03bb59` trang 98: FX3U-4AD mode 4, 4-20 mA, 0..4000.
- `42ccf0ec3a21` p.489: REAL comparison using ECMP/DECMP.
- `42ccf0ec3a21` pp.507-510: REAL addition, subtraction, multiplication, and division.
- `2858fe1bb0a9` trang 268-269: NORM_X/SCALE_X.

The thresholds, latch calculation, and safety logic in this example are internal design choices and are not formulas validated by the manual.

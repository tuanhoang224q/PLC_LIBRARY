# Convert 4-20 mA current to bar

`scale_4_20ma` - phase 6.4 - S37 flow A - `analog_v1` - `software_checked`.

## Use cases

4-20 mA pressure-sensor training rig, engineering range 0.0..10.0 bar. The application logic is internal design for learning and initial implementation.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Raw | INT | input | D0 |
| SensorFault | BOOL | output | Y000 |
| RawReal | REAL | internal | D2-D3 |
| Normalized | REAL | internal | D4-D5 |
| SpanEU | REAL | internal | D6-D7 |
| LoEU | REAL | internal, initial 0.0 | D8-D9 |
| HiEU | REAL | internal, initial 10.0 | D10-D11 |
| Scaled | REAL | internal | D12-D13 |
| ValueEU | REAL | output | D14-D15 |

**Module assumption**: Mitsubishi FX5 analog board in 4-20 mA current mode, **nominal raw range 0..3200** according to `6ea6d6739f2f` PDF page 787. FX3U in the table is only a memory-area mapping of the exported program. To run on FX3U, use the corresponding FX3U analog module, confirm the measurement range, and write a buffer/module read layer that places the result in `D0`. Do not assume a 0..3200 range for every FX3U module. Bit `Y000` is only an alarm-output example and must be linked to appropriate protection.

## Formula and rung

`Normalized = REAL(Raw) / 3200.0`; `ValueEU = LoEU + Normalized * (HiEU - LoEU)`. Defaults are `LoEU=0.0` and `HiEU=10.0` bar. Rungs 1-2 SET/RESET the fault when `Enable` is active and raw is outside/inside 0..3200. Rungs 3-7 perform type conversion and REAL arithmetic, rung 8 writes the result, and rungs 9-10 clamp the REAL value using comparisons and MOVE at both limits. Each rung has one action. The denominator 3200.0 is a constant different from 0. `Enable=FALSE` retains all results and the fault state. When `SensorFault=TRUE`, retain the last valid `ValueEU`. When raw returns to range and Enable is on, operation recovers automatically.

## Safety, assumptions and limitations

- The FX5 board may **clamp raw values outside the range**, according to page 787. Therefore, raw 0 or 3200 may also be clamped signals. Wire-break/underrange detection cannot be guaranteed from raw values alone. Negative raw values (e.g. -800 on current loss if provided by the module) trigger `SensorFault` according to the internal design's `<0` threshold. Additional module diagnostics/status, signal monitoring, or a failsafe design is required in a real system.
- The engineering range LoEU/HiEU consists of internally initialized variables. It is assumed that `LoEU <= HiEU` and they are not written online from outside the program. Do not use pressure values to directly activate hazardous equipment.
- Ideal 100 ms scan sequence, calculated on each scan when Enable is active. No noise filtering or stuck-value fault detection. Loss of Enable retains the state and fault. Warm restart, ADC error, shunt resistance, channel configuration, and machine safety conditions must be verified on hardware.

## Vendor-specific mapping

- FX3U: read the configured channel of FX3U-4AD/4AD-ADP using the instruction/parameters specified in the manual, then use FLT/EDIV/DEMUL/DEADD and the equivalent DECMP on REAL data. Verify the float type and double-word D-register area.
- FX5: 4-20 mA analog board, 0..3200, in the assumed configuration. GX Works3 can use type conversion, DIV/MUL/ADD, and real-number limits or equivalent scaling blocks.
- S7-1200: configure the actual AI raw range, use `NORM_X` then `SCALE_X` and range limiting, combined with channel diagnostics. Do not copy FX5 raw constants to S7-1200.
- CODESYS: `INT_TO_REAL`, REAL operations, two comparisons, and conditional assignment as in `program.st`. Test the library version and I/O mapping during deployment.

## Files and regeneration

`program.ladder.json` is the source of truth; `testcases.json` contains tests. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated automatically by the tool.

`python tools/ladder_ir.py export 30_templates/G04_analog/scale_4_20ma/program.ladder.json --out 30_templates/G04_analog/scale_4_20ma`

## Testing

Test boundary values 0/3200, mid-range, negative values, over-maximum values, result retention on fault and EN FALSE, and recovery after a fault. REAL uses absolute tolerance. `python tools/evaluate_templates.py --group G04_analog --only scale_4_20ma --no-report`. PLCopen TC6 2.01 XSD and mutation testing are documented in `tracking/s37_review_sample.json`. Confirmed at `software_checked`, not built in the IDE or run on a PLC.

## Sources (doc_id and 1-based PDF pages reviewed)

- `6ea6d6739f2f` page 787: FX5 analog board, 4-20 mA current, nominal raw range 0..3200, and clamping behavior.
- `42ccf0ec3a21` page 280: DIV; page 519: REAL-to-integer conversion (type limits cross-checked).
- `2858fe1bb0a9` trang 268: NORM_X/SCALE_X.

Fault thresholds and value-retention behavior are internal application design.

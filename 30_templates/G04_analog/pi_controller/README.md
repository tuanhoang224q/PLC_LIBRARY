# Discrete PI controller

`pi_controller` - phase 6.4 - S37 flow E - `analog_v1` - `software_checked`.

## Use cases

Educational/demo-rig template for observing P, integral action, anti-windup, and Manual/Auto switching. The control logic is an in-house design, not a vendor-certified PID algorithm. The `Out` output is REAL 0..100% and must pass through an appropriate analog output layer before controlling equipment.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Manual | BOOL | input | X001 |
| SP | REAL | input | D0-D1 |
| PV | REAL | input | D2-D3 |
| Kp | REAL | input | D4-D5 |
| KiTs | REAL | input | D6-D7 |
| ManualOut | REAL | input | D8-D9 |
| E | REAL | internal | D10-D11 |
| P | REAL | internal | D12-D13 |
| DeltaI | REAL | internal | D14-D15 |
| I | REAL | internal | D16-D17 |
| Candidate | REAL | internal | D18-D19 |
| Out | REAL | output | D20-D21 |
| TickTimer | TON | instance | T0 |
| Sample | BOOL | internal | M0 |

`SP` and `PV` use the same engineering unit, such as degrees C, bar, or %; `Kp` has units of % output / error unit, and `KiTs` is the integral coefficient **multiplied by Ts**. REAL tags use even-numbered D register pairs and require configuration for loading/reading 32-bit REAL values according to the actual device.

**Analog module and raw range.** The demo-rig example uses a 4-20 mA transmitter connected to **FX3U-4AD** in current mode, which can provide a configured/converted raw sample to `PV`. The raw range depends on the module mode and configuration. Do not assume 0..4000, 0..3200, or 0..27648 for `PV`. This template accepts `PV` in engineering units, so it does not read the buffer/module directly and has no raw variable. For a real installation, check the FX3U-4AD module manual, channel configuration, wire-break handling, and out-of-range signals, and perform raw scaling separately. When the signal is faulty, inhibit control at the integration layer.

## Formula and rung

The test task cycle assumes **100 ms/scan**. TON `TickTimer` has PT=100 ms and resets itself using `NOT Sample`; the `Sample` pulse turns on for one scan after TON.Q turns on, then the TON resets on the next scan. Therefore, the PI update interval is **effective Ts = 200 ms** under the 100 ms scan test model. Set `KiTs = Ki * 0.2 s` for this configuration. On a real PLC, check the timer and task cycles, jitter, and measure Ts before tuning. Manual is calculated every scan. Auto updates only when `Sample` is TRUE.

| Rung | Formula/action | Condition |
|---|---|---|
| r1-r2 | TON self-resets, and sets `Sample := TickTimer.Q` | Enable and Auto |
| r3-r4 | `E := SP - PV`, `P := Kp * E` | Enable |
| r5 | `I := ManualOut - P` | Enable and Manual |
| r6-r8 | `Out := ManualOut`, clamp to 0..100 | Enable and Manual |
| r9-r10 | `DeltaI := KiTs * E`, `I := I + DeltaI` | xung Auto |
| r11-r12 | Clamp `I` to 0..100 | Auto pulse |
| r13-r16 | `Candidate := P + I`, `Out := Candidate`, clamp to 0..100 | Auto pulse |

Switching from Manual to Auto retains the integral state from the last Manual command. If `KiTs=0` and the Manual output is within limits, the first Auto cycle does not change `Out` when the error remains unchanged. If `KiTs` differs from 0, the first Auto update adds an integral step and may change `Out`. A Manual value outside 0..100 is clamped at `Out`, while `I` remains based on `ManualOut - P`, so a smooth transfer is not guaranteed outside the range. `Enable=FALSE` retains `Out` and `I`, and resets the timer.

## Safety, assumptions and limitations

- The academic PI is suitable only for finite signals without NaN/Inf. Configure `Kp` and `KiTs` according to the process and action direction. There is no division operation, so there is no division-by-0 branch.
- The **0..100 integral clamp** anti-windup prevents I from increasing without limit, but it is not back-calculation or conditional integration. With a large positive or negative `P`, the output may still saturate and recover slowly.
- The `Out` limit is fixed at 0..100%; a cold start sets `I` and `Out` to 0. `Enable=FALSE` retains `Out`, so a real integration must have an independent actuator shutdown layer when enable is lost.
- Do not use this PI in place of overpressure/overtemperature protection, E-Stop, hardware safety limits, sensor quality checks, or actuator fail-safe functions.

## Mapping to actual vendors and native PID

- **FX3U:** Even-numbered `D` register pairs store REAL values. `DEADD/DESUB/DEMUL` and REAL comparisons are mapped equivalently by the exporter. TON `T0` has a 100 ms base. For real systems, prefer **FNC88 PID** with vendor-supported sampling parameters, modes, and limits, together with the module analog manual. See `42ccf0ec3a21`, pp.478-481.
- **FX5:** Use the REAL math instructions, timer, and PID block of the selected CPU/firmware. Check the actual FX5 manual and analog module configuration. Do not directly copy the FX3U D/T mapping.
- **S7-1200:** Build with SUB, MUL, ADD, REAL comparisons, and TON in LAD. For real equipment, prefer **PID_Compact**, which supports tuning, modes, and limits. PID_Compact documentation `8a53125452ab`, pp.245-260. Structure guide `20_structured/instructions/siemens_pid/s7pid_pid_compact.json`.
- **CODESYS:** Standard ST `REAL` and TON. See `program.st` generated from the IR. For real projects, prefer a PID library with tuning, anti-windup, and bumpless transfer support for the PLC type.

## Files and regeneration

`program.ladder.json` is the source of truth. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are all generated by the exporter. Do not edit them manually.

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py validate 30_templates/G04_analog/pi_controller/program.ladder.json
python tools/ladder_ir.py export 30_templates/G04_analog/pi_controller/program.ladder.json --out 30_templates/G04_analog/pi_controller
python tools/evaluate_templates.py --group G04_analog --only pi_controller --no-report
```

## Testing

`testcases.json` tests pure P (`KiTs=0`), error sign changes, integral saturation and recovery, Manual/Auto tracking, Manual limit clamping, retaining `Out` when disabled, and the 200 ms interval. The REAL tolerance is 0.001. The result is `software_checked`, not yet built with GX Works/TIA Portal/CODESYS or run on a real PLC.

## Sources

- `42ccf0ec3a21`, FX3 Programming Manual, PDF pages 1-based **478-481**, FNC88 PID; **507-510**, REAL conversion. The document text and internal conversion rules have been reviewed.
- `8a53125452ab`, SIMATIC S7-1200/S7-1500 PID Control Function Manual, PDF pages 1-based **245** (PID_Compact), **260** (sampling-time monitoring); only these pages were directly cross-checked.
- `20_structured/schemas/ANALOG_V1_NOTES.md`, `LADDER_IR_SPEC.md`, and `CONVERSION_RULES.md` for the IR execution contract. The PI formula and Manual/Enable policies are internal design.

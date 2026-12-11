# phase 6.4 – Analog templates (G04_analog)

Each template is a Ladder-IR program (`program.ladder.json`, schema 1.1, profile `analog_v1`). This file generates ST (CODESYS), FX3U mnemonics, PLCopen XML, and LAD descriptions for Siemens. Each template has scan test cases running on ST and IL models. The numeric type contract, temporary areas, and profile limits are in [ANALOG_V1_NOTES.md](../../20_structured/schemas/ANALOG_V1_NOTES.md).

| Template | Function | Analog/timer | Main invariants |
|---|---|---|---|
| [scale_4_20ma](scale_4_20ma/README.md) | 4–20 mA, raw value 0..3200 (FX5 analog board) → 0..10 bar REAL; out-of-range/wire-break alarm, retain last value | REAL, no timer | ValueEU within 0..10 bar; SensorFault retains the last result; EN FALSE retains state |
| [scale_int_permille](scale_int_permille/README.md) | Same task using integers only: raw INT → DINT in per-mille, 0..1000, prevent division by 0, LIMIT | INT/DINT, no timer | 0..1000; if Span ≤ 0, do not divide and retain result |
| [low_pass_filter](low_pass_filter/README.md) | First-order (order 1) filter Y := Y + Alpha·(X − Y), Reset loads Y := X | REAL; self-resetting TON, effective Ts 300 ms | Y changes only on a pulse; Alpha = 1 tracks X |
| [moving_average_4](moving_average_4/README.md) | 4-sample moving average using 4 shifted REAL variables, Ready after 4 samples | REAL; self-resetting TON, CTU 4 | Shift order S3←S2←S1←S0←X |
| [threshold_alarm_hysteresis](threshold_alarm_hysteresis/README.md) | High/low alarm with 2 s delay, release only within the deadband, Ack, and flashing lamp | REAL; TON 2 × 2 s + 0,5 s | Ack does not clear an active alarm |
| [high_high_trip](high_high_trip/README.md) | High-high or sensor fault → latched Trip, cut output; Reset only when below the threshold minus hysteresis | REAL, no timer | Trip ⇒ NOT PumpRun |
| [level_onoff_control](level_onoff_control/README.md) | Level-based supply pump control in %, with hysteresis, Auto/Manual, DryRunOK/OverloadOK, high-level alarm | REAL, no timer | Pump ⇒ all permissive conditions |
| [temperature_onoff](temperature_onoff/README.md) | Two-threshold heating at SP ± Band/2, clamp SP, latched overtemperature requires Reset | REAL, no timer | Heater off on sensor fault/Trip |
| [pi_controller](pi_controller/README.md) | Discrete PI, integral anti-windup, Manual tracking (bumpless transfer), comparison with FNC88 and PID_Compact | REAL; self-resetting TON, effective Ts 200 ms | Out always 0..100 %; Enable FALSE retains Out |

## Group-specific notes
- **The raw-value range is an assumption specific to each template**, documented in the template README (e.g. FX5 analog board 4–20 mA → 0..3200, 6ea6d6739f2f p.787; S7-1200 current 0..27648, 2858fe1bb0a9 p.92). When changing modules, update constants and tests.
- Wire-break detection based on a raw-value threshold is a software layer only. On a real PLC, also use the module's diagnostic bit.
- **Sampling interval:** the self-resetting TON in the 100 ms scan model produces a period of preset + 1 or 2 scans, depending on implementation (filter: 300 ms, PI: 200 ms; specified in each template README). Alpha and KiTs constants are calculated using this effective Ts; on a real CPU, use a timed interrupt or measure the cycle again.
- REAL values are not compared for equality; every division has a guard against a denominator of 0; REAL → INT/DINT truncates toward 0.
- PI is an algorithm-learning template. On real equipment, prefer the native PID block with auto-tuning and limits: FX3U FNC88 PID (42ccf0ec3a21 p.478–481), S7-1200 PID_Compact (8a53125452ab p.245–430).
- Trip and alarm in the templates are software logic and are cleared on cold start by the profile. Overtemperature, overflow, and dry-run protection must use independent hardware devices. The templates are for learning/training rigs.
- Application logic is internal design. The cited sources in each template confirm instructions, module numeric ranges, and principles.

## Verification
```
python tools/evaluate_templates.py --group G04_analog
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G04_analog -Expected 9 -ReportPath tracking\template_xml_validation_g04.json
```
Verification level `software_checked`: schema, Ladder-IR semantics, deterministic export, PLCopen XSD, test cases on ST and IL models, mutation testing (55/55 detected; temporary copy deleted). Not imported/compiled in a vendor IDE and not run on a real PLC. Review: `tracking/s37_review_sample.json`.

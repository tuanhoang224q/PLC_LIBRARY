# Phase 6.3 – Sequential templates (G03_sequence)

Each template is a Ladder-IR program (`program.ladder.json`, profile `core_scan_v1`). This file generates ST (CODESYS), FX3U mnemonics, PLCopen XML, and LAD descriptions for Siemens. Each template has scan-based test cases. General conventions match [G01_basic](../G01_basic/README.md) and [G02_timer_counter](../G02_timer_counter/README.md).

| Template | Function | Timer/counter | Main invariant |
|---|---|---|---|
| [step_sequence](step_sequence/README.md) | Idle → S1 (Done1) → S2 (3 s) → S3 (Done3) → S4 (2 s). CycleMode TRUE returns to S1; FALSE returns to Idle. S1/S3 have separate 10 s timeouts that set a latched Alarm. | TON 3/2 s; timeout 2 × 10 s | One step at end of scan; outputs match the active step; stop/fault returns to Idle |
| [selective_branch](selective_branch/README.md) | Idle → StartStep 1 s → select A1 2 s → A2 2 s or B1 4 s → Finish 1 s → Idle. RecipeA TRUE selects A, FALSE selects B. Changing Recipe before the StartStep transition takes effect; the branch cannot be changed afterward. | TON 1/2/2/4/1 s | One step at end of scan; outputs match the active step; stop/fault returns to Idle |
| [tank_mixing](tank_mixing/README.md) | Load A → B → mix → additional discharge, with looping and Alarm | TON A/B filling 30 s, mixing 10 s, discharge wait 30 s, additional discharge 2 s | One-hot at end of scan; A/B mutually exclusive; filling and discharging cannot occur simultaneously; mixing requires Low |
| [tank_heat_mix](tank_heat_mix/README.md) | Load → heat/mix → temperature hold → discharge | TON filling 30 s, heating 60 s, holding 15 s, discharging 30 s | One-hot at end of scan; Heater ⇒ Mid AND Mixer; filling and discharging cannot occur simultaneously |
| [washing_machine](washing_machine/README.md) | Fill, wash forward/reverse for 3 cycles, drain, spin, and hold Done | 7 TONs: 30/5/1/5/1/30/10 s; CTU K3 | One-hot; forward/reverse and fill/drain are mutually exclusive; opening the door de-energizes the loads |
| [car_wash](car_wash/README.md) | Four travel stages for soap application, rinsing, drying, and return to Home | 4 TON timeouts of 20 s; 3 TON idle delays of 1 s | One-hot; direction interlock; limit switches block motion in their respective directions; vehicle loss stops operation and latches Alarm |
| [pneumatic_sequence](pneumatic_sequence/README.md) | Two cylinders with 2-coil valves, sequence A+ B+ B− A−, single or continuous cycle, immediate Stop | 4 TON timeouts, 5 s per step | One-hot; Ext/Ret for each cylinder cannot be ON simultaneously; Start is accepted only from home a0·b0 |
| [drilling_station](drilling_station/README.md) | Clamp → drill down → dwell 1 s → raise → release → count; if clamping is lost, raise the drill bit for recovery | 5 TON timeouts of 8 s, dwell 1 s; CTU K3 | One-hot; DrillDown/Up are mutually exclusive; DrillDown ⇒ Clamped AND DrillMotor |

## Group-specific notes
- Steps are implemented with one-hot internal bits. A transition is SET the next step + RST the current step. This is a conventional Ladder implementation of SFC that runs on all vendors. On a real CPU, consider the native SFC language. FX3U STL/RET (state relay S), FX5 SFC, S7-1500 GRAPH (S7-1200 does not support GRAPH), and CODESYS SFC. Each sample README includes a mapping section.
- One-hot is guaranteed at the end of the scan. Between the SET rung for the next step and the RST rung for the previous step, two bits may be TRUE. Do not allow other tasks/interrupts to read step bits during a scan.
- Every sequence has an Idle step. Stop (StopOK = FALSE) returns to Idle and turns outputs OFF. Sensor-wait steps have time monitoring. On timeout, Alarm is latched and requires Reset. Stop causes an immediate stop and does not automatically complete the cycle or return to home. A separate homing procedure is required.
- Start already TRUE at power-up is treated as a new edge (as in G02). If required by the application, add an interlock to prevent automatic startup on power-up.
- The profile has no comparison or arithmetic operations. Level, temperature, and travel sensors are BOOL contacts. Timer/counter presets are fixed. Analog values are covered in phase 6.4.
- E-Stop and personnel protection must use a hardwired safety circuit and must not be replaced by these templates. The washing machine, car wash, and drilling station are educational/bench-top examples only.
- Application logic is an internal design. References cited in each template confirm the instructions, state relay/STL, and timer/counter behavior.

## Verification
```
python tools/evaluate_templates.py --group G03_sequence
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence -Expected 8 -ReportPath tracking\template_xml_validation_g03.json
```
Verification level `software_checked`: schema, Ladder-IR semantics, stable exports, PLCopen XSD, test cases on ST and IL models (ideal 100 ms scan), mutation testing (31/31 detected, temporary mutated copies deleted after merging). Not yet imported/compiled in vendor IDEs or run on a real PLC. Review each flow in `tracking/s35_review_sample.json`.

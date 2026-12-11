# Base and Pigment blending ratio control

`ratio_blending_control` · phase 6.10 · `analog_v1` (schema 1.1) · software_checked

## Use cases

Two-stream paint blending training rig. Base is the wild flow adjusted by the operator outside the PLC. The PLC measures Base to set the Pigment flow rate and controls the normally closed valve using on/off control with hysteresis. Based on G09 templates `pump_station_pid_vfd` and `motor_dol_fault_hmi` for MCR logic, reset and restart prevention. Refer to G04 `pi_controller` for closed-loop control; on/off control is selected to suit the open/close valve.

## Variables and mapping

All addresses are proposed. FX3U uses octal X/Y addressing; REAL occupies two consecutive D registers. The adapter provides two scaled flow rates and measurement quality.

| Variable | Type | FX3U | S7-1200 | Description |
|---|---|---|---|---|
| EStopOK | BOOL | X000 | I0.0 | Emergency stop healthy |
| StopOK | BOOL | X001 | I0.1 | Normal stop healthy |
| Start | BOOL | X002 | I0.2 | Blending request |
| Reset | BOOL | X003 | I0.3 | Clear faults on rising edge |
| Auto | BOOL | X004 | I0.4 | TRUE Auto |
| ManualOpen | BOOL | X005 | I0.5 | Manual valve opening |
| BaseSensorOK | BOOL | X006 | I0.6 | Base measurement quality |
| PigmentSensorOK | BOOL | X007 | I0.7 | Pigment measurement quality |
| PigmentValve | BOOL | Y000 | Q0.0 | Normally closed pigment valve |
| Alarm | BOOL | Y001 | Q0.1 | Common alarm |
| BaseFault | BOOL | Y002 | Q0.2 | Base fault |
| PigmentFault | BOOL | Y003 | Q0.3 | Pigment fault |
| RatioAlarm | BOOL | Y004 | Q0.4 | Ratio deviation alarm |
| BaseReady | BOOL | Y005 | Q0.5 | Base stabilized |
| RatioValid | BOOL | Y006 | Q0.6 | Measured ratio valid |
| Trip | BOOL | M0 | M0.0 | Fault latch |
| MasterEnable | BOOL | M1 | M0.1 | MCR logic |
| RunRequest | BOOL | M2 | M0.2 | Latched run request |
| Armed | BOOL | M3 | M0.3 | Start released |
| PrevReset | BOOL | M4 | M0.4 | Reset in previous scan |
| ResetAllowed | BOOL | M5 | M0.5 | Valid reset edge |
| BaseFlowOK | BOOL | M6 | M0.6 | Base valid and > 5 |
| PigmentPermit | BOOL | M7 | M0.7 | Valve interlock |
| AutoValve | BOOL | M8 | M1.0 | Auto on/off command |
| Deviation | BOOL | M9 | M1.1 | Ratio deviation |
| BaseTimer | TON | T0 | DB instance | 3 s |
| RatioTimer | TON | T1 | DB instance | 10 s |
| BaseFlow | REAL | D0 | MD20 | Measured Base, L/min |
| PigmentFlow | REAL | D2 | MD24 | Measured Pigment, L/min |
| RatioRequest | REAL | D4 | MD28 | Manually set ratio |
| RatioSet | REAL | D6 | MD32 | Clamped ratio |
| PigmentSP | REAL | D8 | MD36 | Pigment SP, L/min |
| ActualRatio | REAL | D10 | MD40 | Actual ratio |
| LowFlow | REAL | D12 | MD44 | Opening threshold |
| HighFlow | REAL | D14 | MD48 | Closing threshold |
| LowRatio | REAL | D16 | MD52 | Lower ratio limit |
| HighRatio | REAL | D18 | MD56 | Upper ratio limit |

## Operation

- Base measurement range is 0..100 L/min; Pigment measurement range is 0..60 L/min. A FALSE quality bit or an out-of-range measurement triggers the corresponding fault.
- When RatioValid, RatioSet = clamp RatioRequest within 0,125..0,5; PigmentSP = clamp (RatioSet × BaseFlow) within 0..30 L/min. When invalid, RatioSet returns to 0,125, and SP and ActualRatio return to 0.
- ActualRatio = PigmentFlow / BaseFlow. EN of DIV is RatioValid AND BaseFlow > 0, TRUE only when Base is valid and > 5 L/min and Pigment is valid. The HMI uses RatioValid to distinguish an actual 0 from a substitute 0.
- Auto opens when PV < SP - 0,5 L/min, remains open while PV < SP + 0,5 L/min and closes at the upper limit. ManualOpen controls the valve in Manual with the same interlocks.
- When PigmentPermit is active, the actual ratio remaining outside RatioSet ± 0,0625 continuously for 10 s triggers RatioAlarm. The alarm clears automatically when the condition clears; it applies in both Auto and Manual. When SP is clamped, the requested ratio may not be achieved and the alarm remains useful.

## Sequence/states

1. Rung 1-9: detect faults, reset on the rising edge when healthy and Start is released; SET Trip takes priority, MCR, latch RunRequest and prevent restart while Start is held.
2. Rung 10-14: when RunRequest is active and Base > 5 continuously for 3 s, BaseReady and PigmentPermit enable the valve. Loss of Base turns the valve off in the same scan; when Base returns, it must be qualified again for a full 3 s.
3. Rung 15-27: calculate the ratio, SP and actual ratio, and select the valve command.
4. Rung 28-33: compare the ratio, alarm TON and common indicator Trip OR RatioAlarm.

## Safety

StopOK or EStopOK FALSE disables MCR; a fault in either sensor also disables MCR and latches Trip. Reset is valid only when EStopOK, StopOK and both sensors are healthy and Start has been released. A new run request is required after reset. Cold start is non-retentive; holding Start beforehand does not initiate operation. Actual emergency stop, protection and energy isolation must use independent hardwired circuits, with the valve closing when de-energized. MCR in the template is for training logic only.

## Design additions beyond the textbook

The thresholds of 5 L/min, 3 s, 10 s, ratio limits of 0,125..0,5, maximum SP of 30, tolerance of ±0,0625, hysteresis of ±0,5 L/min, Auto/Manual, Trip latch, measurement quality, reset, indicators and scan time are training rig design choices. The textbook presents the principle of multiplying wild flow by the ratio, division to measure the ratio and a paint blending example. Section 31.4 describes relation control (a relationship with an addition/subtraction term); section 31.5 covers feedforward for reference.

## Assumptions

Scan time 100 ms, finite REAL values. The adapter converts 4-20 mA to L/min according to the module configuration and detects measurement circuit faults. Do not fix the raw range before selecting the module. There is no Base control, total blend quantity control or valve dynamics model. The model timer starts at t=0 when IN is TRUE, reaches 3 s after 31 scans and 10 s after 101 continuous scans.

## Testing

Tested 33 rungs, 20 cases, 20 invariants on the ST-subset and FX3U IL-subset models.

| Command (at repo root) | Result |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json --out 30_templates/G10_textbook_projects/ratio_blending_control` | EXPORTED; 4 files have identical SHA256 hashes after re-export and LF normalization |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only ratio_blending_control --no-report` | 47 checks passed, 1 template |
| `python tools/plc_validate.py --template ratio_blending_control` | ok true, 20/20 cases passed |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json` | 0 error, 0 warning, 2 info |
| `python tools/mutate_templates.py --group G10_textbook_projects --only ratio_blending_control --all --targets ".*"` | 25/26 mutations detected, 1 equivalent |

L011 in r03 reads PrevReset from the previous scan to detect a rising edge; r07 reads Armed from the previous scan to require Start to be released before running. This behavior is intentional.

First-round mutation results: 24/26. Added a Reset case with Pigment still faulty to detect removal of the /PigmentFault contact at r03. In the final round, only mutation `5:coil MasterEnable -EStopOK` remains (r06, tool index starts at 0). R05 already SET Trip in the same scan when EStopOK is FALSE, before r06, so the /Trip contact at r06 always makes MasterEnable FALSE in this case. If EStopOK is TRUE, removing the EStopOK contact does not change the result. The programs are equivalent given the scan order; retain the contact to make the interlock explicit.

All files use UTF-8 without BOM, LF. Line 145 of siemens_lad.md contains an em dash generated automatically by the exporter in the PDF page numbers. Retain the automatically generated content as required, without editing the exported file.


## Sources

- `22256a8f4e25`, Lessons In Industrial Instrumentation v2.33, PDF 2541-2549 (31.3), 2549-2551 (31.4), 2551-2570 (31.5 reference), CC BY.
- `42ccf0ec3a21`, Mitsubishi FX3U: PDF 90-105, 133-134, 185-204, 489-492, 507-510, 827, 867.
- `2858fe1bb0a9`, S7-1200: PDF 81-95, 196-220, 227-229.
- `31932c6bc71b`, FX5: PDF 55-56, 138-140.
- `63b123cc9026`, IEC: PDF 40-41 (TON).

## Limitations

Software simulation of ST/FX3U IL and PLCopen XML structure validation. Configure the modules, verify wiring, scan time and valve load, and test in the IDE and on the actual training rig before use.

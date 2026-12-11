# Cascade temperature and flow control

`cascade_temp_flow_control` · phase 6.10 · `analog_v1` (schema 1.1) · `software_checked`

## Use cases

Hot-water heat exchange training rig: temperature is the primary PV, hot-water flow is the secondary PV, and the control valve is the actuator. Based on G04 template `pi_controller` (discrete PI and tracking), G09 `pump_station_pid_vfd` (MCR, fault latching and automatic restart prevention). According to the textbook, the secondary loop must have faster dynamics than the primary loop and must be tuned first.

## Variables and mapping

FX3U and S7-1200 addresses are both proposed. X/Y octal; DINT occupies two consecutive D registers. DB is symbolic; avoid overlapping memory assignments. Healthy digital signals are TRUE. Both raw values are normalized adapter images, not the default raw values of a specific module.

| Variable | Type | FX3U | S7-1200 (proposed) | Meaning |
|---|---|---|---|---|
| EStopOK | BOOL | X000 | I0.0 | Emergency stop healthy |
| StopOK | BOOL | X001 | I0.1 | Normal stop healthy |
| Start | BOOL | X002 | I0.2 | Start button |
| Reset | BOOL | X003 | I0.3 | Fault acknowledgement button |
| ManualApply | BOOL | X004 | I0.4 | Manual command apply edge |
| TempRaw | DINT | D0 | DB TempRaw | Temperature current, µA |
| FlowRaw | DINT | D2 | DB FlowRaw | Flow current, µA |
| Mode | DINT | D4 | DB Mode | 0 Manual, 1 Local, 2 Cascade |
| TempSet | DINT | D6 | DB TempSet | Temperature SP, °C |
| LocalSet | DINT | D8 | DB LocalSet | Local flow SP |
| ManualValve | DINT | D10 | DB ManualValve | Manual valve command, % |
| SafeValve | DINT | D12 | DB SafeValve | Backup valve command, % |
| TempFault | BOOL | Y000 | Q0.0 | Temperature raw fault |
| FlowFault | BOOL | Y001 | Q0.1 | Flow raw fault |
| SensorFault | BOOL | Y002 | Q0.2 | Overall sensor fault |
| FaultTrip | BOOL | Y003 | Q0.3 | Sensor fault or latched mode fault |
| HighTrip | BOOL | Y004 | Q0.4 | Latched high-high temperature trip |
| Alarm | BOOL | Y005 | Q0.5 | Overall fault alarm |
| Run | BOOL | Y006 | Q0.6 | Run status |
| FlowWarning | BOOL | Y007 | Q0.7 | Low-flow warning |
| FaultCause | BOOL | M0 | M0.0 | Current fault cause |
| HighCause | BOOL | M1 | M0.1 | High-high cause |
| ResetAllowed | BOOL | M2 | M0.2 | Valid reset edge |
| HighReset | BOOL | M3 | M0.3 | High-high reset condition |
| MasterEnable | BOOL | M4 | M0.4 | MCR logic |
| Armed | BOOL | M5 | M0.5 | Start released while in healthy state |
| PrevReset | BOOL | M6 | M0.6 | Previous scan Reset state |
| ControlEnable | BOOL | M7 | M0.7 | Normal control enabled |
| CascadeActive | BOOL | M8 | M1.0 | Master active |
| AutoActive | BOOL | M9 | M1.1 | Slave in Auto |
| ModeChanged | BOOL | M10 | M1.2 | Mode changed or control newly enabled |
| PrevControl | BOOL | M11 | M1.3 | Previous scan ControlEnable |
| PrevApply | BOOL | M12 | M1.4 | Previous scan Apply |
| MasterSample | BOOL | M13 | M1.5 | Master sampling pulse |
| SlaveSample | BOOL | M14 | M1.6 | Slave sampling pulse |
| MasterIntegrate | BOOL | M15 | M1.7 | Enable master integration |
| MasterTimer | TON | T0 | Separate instance DB | TON master 1000 ms |
| SlaveTimer | TON | T1 | Separate instance DB | TON slave 100 ms |
| FlowTimer | TON | T2 | Separate instance DB | TON monitoring 1000 ms |
| TempPV | DINT | D14 | DB TempPV | Temperature °C |
| FlowPV | DINT | D16 | DB FlowPV | Flow, engineering units |
| SlaveSP | DINT | D18 | DB SlaveSP | SP slave |
| Valve | DINT | D20 | DB Valve | Valve command 0..100% |
| TempOffset | DINT | D22 | DB TempOffset | Temperature raw minus 4000 |
| FlowOffset | DINT | D24 | DB FlowOffset | Flow raw minus 4000 |
| TempSetBound | DINT | D26 | DB TempSetBound | Clamped temperature SP 0..110 |
| LocalBound | DINT | D28 | DB LocalBound | Clamped local SP 0..100 |
| SafeBound | DINT | D30 | DB SafeBound | Clamped backup valve 0..100 |
| MasterE | DINT | D32 | DB MasterE | Temperature error |
| MasterP | DINT | D34 | DB MasterP | Master proportional term |
| MasterI | DINT | D36 | DB MasterI | Master integral term |
| MasterSP | DINT | D38 | DB MasterSP | Master output |
| SlaveE | DINT | D40 | DB SlaveE | Flow error |
| SlaveP | DINT | D42 | DB SlaveP | Slave proportional term |
| SlaveI | DINT | D44 | DB SlaveI | Slave integral term |
| PrevMode | DINT | D46 | DB PrevMode | Previous scan mode |
| TempDiv | DINT | D48 | DB TempDiv | Divisor constant 80 µA/°C |
| FlowDiv | DINT | D50 | DB FlowDiv | Divisor constant 160 µA/unit |
| FlowMax | DINT | D52 | DB FlowMax | Slave SP limit 100 |

## Operation

- Assumed scaling for the 4-20 mA current AI adapter: 4000..20000 µA. Temperature range 0..200 °C, TempPV = (TempRaw - 4000)/80; flow range 0..100 units (e.g. L/min), FlowPV = (FlowRaw - 4000)/160. DINT division truncates toward 0, giving a resolution of 1 unit. Both DIV instructions have EN enabled only when the sensor is valid and the denominator is positive. If the raw value is out of range, retain the last good PV and raise a fault. Configure the physical module and raw value separately in the adapter; if the raw value is clamped, the adapter must convert the diagnostic into an out-of-range value.
- Mode 0 Manual: hold the valve position on mode entry. The HMI displays the current Valve value, and the operator must press Apply again to accept the clamped ManualValve value 0..100. Ignore the Apply edge in the mode-change scan to prevent a sudden change. Mode 1 Local: the slave receives LocalSet clamped to 0..FlowMax. Mode 2 Cascade: the slave receives MasterSP. An invalid mode triggers FaultTrip. Clamp TempSet to 0..110 °C, keep FlowMax fixed at 100, and clamp the SafeValve configuration to 0..100%. The AO adapter converts 0..100% to the actual module signal.
- Master: E = TempSetBound - TempPV; P = 2E. At each sample, add I += E if E is positive and the previous scan Valve < 100, or if E is negative and the previous scan Valve > 0. SP = LIMIT(0, P + I, FlowMax), then set I = SP - P to prevent windup at the SP limit. When the slave is saturated in the same direction as the error, the master does not integrate. MasterSP and MasterI remain unchanged outside Cascade.
- Slave: E = SlaveSP - FlowPV; P = 2E. At each sample, I += E, Valve = LIMIT(0, P + I, 100), then I = Valve - P. Tracking the clamped value prevents integral accumulation while the valve is saturated and allows I to become negative for smooth mode transitions.
- Bumpless transfer: on entry to Cascade, MasterSP takes the previous scan SlaveSP (Local SP or FlowPV if previously in Manual/stopped), and MasterI = MasterSP - MasterP. On entry to Auto or when switching between Local/Cascade, SlaveI = previous scan Valve - SlaveP using the new SP, without running PI immediately. Both timers reset during the mode-change scan. The valve holds its exact position during the transition scan; subsequent samples adjust according to the error. Switching from Auto to Manual holds the valve until the Apply edge. Changing the manual command may intentionally cause a step change. Stop/fault conditions take priority over bumpless transfer.
- Ideal scan time 100 ms; each independent TON resets itself one scan after Q. Master PT 1000 ms: first sample after 11 eligible scans, effective period 1200 ms; slave PT 100 ms: first sample after 2 scans, period 300 ms. KiTs = 1 for each loop, equivalent to Ki master 1/1,2 and slave 1/0,3 in the respective loop units. Gains are for numerical illustration only; tune the flow loop first, then the temperature loop, and verify the actual response time. A faster sampling time does not by itself prove faster secondary-loop dynamics.

## Sequence and states

- r1-r14: check both raw values, scale, latch faults and high-high trip.
- r15-r21: MCR, run session, restart prevention, mode status.
- r22-r37: configuration limits, independent timing, master PI and anti-windup.
- r38-r48: SP selection, slave PI, bumpless transfer and manual command.
- r49-r56: fallback/close valve priority, monitoring and previous scan state retention.

Low-flow monitoring: Auto, Valve >= 90%, SlaveSP >= 30 and FlowPV < 10 continuously for 1000 ms. FlowWarning clears automatically when the condition clears and is for educational warning purposes only. Cold start is non-retentive and requires Start to be released before running. Reset stops the session; only a Reset edge with Start released and both stop signals healthy may clear faults. If the cause persists, fault latching takes priority.

## Safety

- MCR MasterEnable = EStopOK AND StopOK AND NOT HighTrip. When MCR is lost, Run FALSE and Valve = 0 immediately, in Manual, Local, Cascade and fallback. Releasing Stop/EStop does not restart automatically.
- High-high TempPV >= 120 °C with a valid temperature sensor: HighTrip latches; reset only at <= 110 °C and with valid temperature raw. The trip closes the valve even if the flow sensor fails.
- Raw/mode faults latch FaultTrip and Alarm. If running, stop PI and set Valve to SafeBound; if stopped, keep it closed. The fault remains latched when raw/mode recovers, requiring reset followed by a new Start. Select SafeValve = 0 for typical heating applications; other values are only for training rig simulation with separate assessment.
- MCR is training rig logic only. E-stop, independent temperature limit, heating power cutoff and valve fail-close mechanism must use independent hardwired circuits appropriate for the equipment. Do not rely on the sample PLC for actual protection.

## Design additions beyond the textbook

Section 31.2 explains two nested loops, a dryer example, flow cascade and three slave modes. The template combines temperature/flow for a hot-water training rig. The gains, DINT PI calculations, 1200/300 ms cycles, raw µA, SP, trip/reset thresholds, MCR, Start/Reset, Apply, low-flow warning and tracking rules are additional template designs, not a Ladder program from the textbook.

## Assumptions

An ideal 100 ms scan task, with all inputs in the DINT domain; raw values are normalized by an adapter. Constants TempDiv, FlowDiv, FlowMax are fixed in the runtime and cannot be written by HMI. All variables are non-retentive. All addresses are suggestions only. Increasing the simulated valve opening increases flow and temperature.

## Testing

From the repository root:

```powershell
python tools/ladder_ir.py export 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json --out 30_templates/G10_textbook_projects/cascade_temp_flow_control
python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json
python tools/evaluate_templates.py --group G10_textbook_projects --only cascade_temp_flow_control --no-report
python tools/plc_validate.py --template cascade_temp_flow_control
python tools/plc_lint.py 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json
python tools/mutate_templates.py --group G10_textbook_projects --only cascade_temp_flow_control --all --targets ".*"
```

Actual results:

- Validate: VALID. Evaluate: 49 checks passed, 1 template.
- PLC validate: ok=true, 25/25 cases passed on ST-subset and FX3U IL-subset. Lint: 0 error, 0 warning, 9 info L011 due to intentional reads of previous scan states (r10, r16, r21, r25, r27, r31, r33, r43, r48).
- Mutation: initial 23/28; added 3 cases and the ResetAllowed invariant, final 27/28. The remaining equivalent mutation is at r48 (index 47): remove the ControlEnable contact from LIMIT Manual. If ControlEnable FALSE, r49 overwrites with SafeBound when Run and FaultTrip TRUE, or r50 overwrites with 0 when Run FALSE. No rung reads Valve between r48 and r49/r50, so all end-of-scan and next-scan states are identical. Retain the contact to clarify the manual command enabling condition.
- Re-exported 4 files, normalized LF, SHA-256 matched for each file. IDE and actual PLC have not been tested.

## Sources

- `22256a8f4e25`, Lessons In Industrial Instrumentation v2.33, section 31.2, PDF pp. 2533-2540 (CC BY). pp. 2534-2538: two loops and dynamics, flow cascade; p. 2540: tuning sequence, three modes.
- `42ccf0ec3a21`, FX3U, trang 90-105, 185-204, 251-253, 273-282, 656-665, 827, 867.
- `2858fe1bb0a9`, S7-1200, trang 81-95, 201-206, 268-269; `31932c6bc71b`, FX5, trang 55-56, 138-140; `63b123cc9026`, IEC TON, trang 40-41. Xem [vendor_project.md](vendor_project.md).

## Limitations

The template does not simulate thermal or flow dynamics or valve characteristics. ST/IL subset testing does not replace import/build in GX Works, TIA Portal, CODESYS and testing on an actual PLC. Do not use as an actual safety circuit.

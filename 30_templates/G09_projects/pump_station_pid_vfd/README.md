# PI pressure control pump station with VFD

`pump_station_pid_vfd` · phase 6.9 · `analog_v1` (schema 1.1) · `software_checked`

## Use cases

Single booster pump test bench with VFD control in Auto or Manual, MCR logic, interlocks, and latched alarms. The 44-rung design is based on G04 templates `scale_4_20ma`, `pi_controller`, G06 `vfd_setpoint_ramp` and the VFD adapter, G08 `pump_duty_standby` (fault interlocks, reset, feedback monitoring), and G03 `drilling_station` (stop priority and automatic restart prevention). The functional description is taken from Project_05_Pump_Station_with_PID_Pressure_Control_and_VFD (MIT).

## Variables and mapping

Siemens I/Q addresses are inherited from the source I/O table (converted from OpenPLC), and MD20 and IW64/QW64 are source examples. M0.0..M1.1 is the proposed range for internal states. DB/HMI/adapter tags are symbolic; do not allocate overlapping memory areas. FX3U X/Y use octal addressing; REAL occupies two consecutive D registers. Y002..Y005 can be used for test bench indicator lights or monitoring. The adapter must correctly invert the DrvFault signal before it enters the logic, including when X005 is used. Actual addresses and polarity must be verified.

| Variable | Type | FX3U | S7-1200 (proposed) | Meaning |
|---|---|---|---|---|
| `EStopOK` | BOOL | `X000` | I0.0 | NC emergency stop, TRUE when healthy |
| `Reset` | BOOL | `X001` | I0.1 | Fault acknowledgment button, rising edge |
| `Auto` | BOOL | `X002` | I0.2 | TRUE Auto, FALSE Manual |
| `OverloadOK` | BOOL | `X003` | I0.4 | NC pump overload |
| `DrvRunning` | BOOL | `X004` | I1.0 | VFD running feedback |
| `DrvFault` | BOOL | `X005` | NOT I1.1 | VFD fault TRUE; invert NC contact |
| `SumpOK` | BOOL | `X006` | I1.2 | Sufficient water level, NC |
| `Start` | BOOL | `X007` | I1.3 | Start button for both modes |
| `StopOK` | BOOL | `X010` | I1.4 | NC stop button |
| `HighSwitchOK` | BOOL | `X011` | I1.7 | Independent high-pressure switch, NC |
| `CommOK` | BOOL | `X012` | DB adapter | Communication/adapter healthy |
| `DrvRun` | BOOL | `Y000` | Q0.2 | VFD run enable command |
| `Alarm` | BOOL | `Y001` | Q0.6 | General alarm |
| `SensorFault` | BOOL | `Y002` | DB | Raw outside valid range |
| `HighTrip` | BOOL | `Y003` | DB | Latched high-pressure trip |
| `LowTrip` | BOOL | `Y004` | DB | Latched low-pressure trip |
| `FaultTrip` | BOOL | `Y005` | DB | Power supply, VFD, overload, or sensor fault interlock |
| `HealthyBase` | BOOL | `M0` | M0.0 | Aggregate healthy conditions |
| `ResetAllowed` | BOOL | `M1` | M0.1 | Valid Reset edge |
| `PrevReset` | BOOL | `M2` | M0.2 | Previous-scan Reset |
| `HighCause` | BOOL | `M3` | M0.3 | Current high-pressure cause |
| `HighReset` | BOOL | `M4` | M0.4 | High-pressure trip reset condition |
| `FaultCause` | BOOL | `M5` | M0.5 | Current fault cause |
| `MasterEnable` | BOOL | `M6` | M0.6 | MCR logic |
| `Armed` | BOOL | `M7` | M0.7 | Allow the next Start edge |
| `Sample` | BOOL | `M8` | M1.0 | PI sampling pulse |
| `Integrate` | BOOL | `M9` | M1.1 | Allow integral update |
| `FeedbackTimer` | TON | `T0` | DB instance | 1 s feedback monitoring |
| `LowTimer` | TON | `T1` | DB instance | Low pressure for 10 s |
| `TickTimer` | TON | `T2` | DB instance | TON generating the PI sampling pulse |
| `Raw` | INT | `D0` | IW64 | Raw INT 0..27648 after module normalization |
| `ManualRef` | INT | `D1` | DB HMI | Manual setting, 0,01 Hz |
| `FreqRef` | INT | `D2` | DB adapter | Frequency command, 0,01 Hz; adapter outputs to QW64 when using AO |
| `TargetRef` | INT | `D3` | DB | Pre-ramp target, 0,01 Hz |
| `RampDelta` | INT | `D4` | DB | Difference between target and previous-scan command |
| `RawReal` | REAL | `D6` | DB | Raw converted to REAL |
| `RawSpan` | REAL | `D8` | DB | Fixed denominator 27648 |
| `Normalized` | REAL | `D10` | DB | Raw chia RawSpan |
| `Pressure` | REAL | `D12` | MD20 | Pressure in bar |
| `Error` | REAL | `D14` | DB | SP - PV error |
| `P` | REAL | `D16` | DB | Proportional term |
| `I` | REAL | `D18` | DB | Integral term |
| `Sum` | REAL | `D20` | DB | Sum before integration |
| `DeltaI` | REAL | `D22` | DB | Integration step |
| `TargetHz` | REAL | `D24` | DB | REAL target, Hz |
| `ManualReal` | REAL | `D26` | DB | Manual command converted to REAL |
| `Scaled` | REAL | `D28` | DB | Auto target multiplied by 100 |

## Operation

| Parameter | Value |
|---|---|
| Sensor | 4-20 mA = 0..27648 raw = 0..16 bar |
| SP | 6 bar |
| Kp, KiTs | 8 Hz/bar, 1 Hz/bar per sample |
| Operating frequency | 10..50 Hz, FreqRef 1000..5000 |
| Ramp | 200 units (2 Hz) per scan, equivalent to 20 Hz/s at a 100 ms scan |
| High pressure | Trip >= 12 bar, reset allowed <= 11,5 bar |
| Low pressure | < 4 bar continuously for 10 s when a run command is present and running feedback is active |
| Feedback | Running feedback lost continuously for 1 s |
| Scan | 100 ms, TON sampling PT 100 ms, repeating pulse every 300 ms in the model |

Scale: Pressure = (REAL(Raw) / RawSpan) * 16. Raw outside [0, 27648] sets SensorFault TRUE, retains the last PV value for diagnostics and locks out the pump. r3 has EN checking RawSpan > 0 together with valid raw input. RawSpan is an internal configuration constant and is not written at runtime.

Auto: Error = 6 - Pressure; P = 8 * Error. On Sample, calculate Sum = P + I. Update I += Error only when Error > 0 and Sum < 50, or Error < 0 and Sum > 10. Then clamp P + I to 10..50 Hz. This is an illustrative discrete PI controller with conditional integration for anti-windup. TickTimer resets itself one scan after Q. With an ideal 100 ms scan, the first sample occurs on the second running scan, then every three scans.

Manual: clamp ManualRef as an integer to [1000, 5000], convert it to Hz, and track I = TargetHz - P. When switching to Auto, retain the previous target until the next PI tick (maximum quantization error of approximately 0,01 Hz due to REAL -> INT). The ramp follows the target each scan. On startup, the command jumps to at least 10 Hz, then increases/decreases by a maximum of 2 Hz per scan. When the run conditions are lost, DrvRun becomes FALSE and FreqRef = 0 immediately, without waiting for the ramp.

## Sequence and states

- r1-r8: validate raw input, scale it, combine healthy conditions, call timers using the previous-scan command, and detect the Reset edge.
- r9-r16: latch high-pressure, low-pressure, and aggregate faults; calculate Alarm and MasterEnable.
- r17-r21: latch the run command when MasterEnable is active and Reset is inactive. A new Start is permitted only after Start is released in the healthy state. Store Reset and generate the sampling pulse.
- r22-r38: calculate error, PI, Manual tracking, limits, and target conversion.
- r39-r44: calculate the ramp from the previous-scan FreqRef, apply the startup clamp, and clear the command on stop.

Cold start does not retain state. If a healthy signal is missing on the first scan, HighTrip/FaultTrip may latch. After all signals are healthy, release Start and use a Reset edge. Stop or EStop does not generate a trip if all other faults are healthy, but always cancels the run session. Reset during operation stops the pump. Only a Reset edge while stopped and with Start released is accepted. If the cause remains, the trip latch takes priority. When clearing a low-pressure fault, PV may remain low if the pump has stopped and SumpOK is healthy. The next Start must pass the full monitoring sequence.

## Safety

- Loss of MasterEnable, StopOK, or EStopOK: DrvRun FALSE and FreqRef = 0 in the same scan in both modes.
- No automatic restart when stop is released, communication is restored, or reset is performed. Release Start and issue a new run request.
- High pressure or high-high switch activation: HighTrip latches and can only be cleared when pressure <= 11,5 bar and a valid Reset is received. Low pressure/dry running is delayed while the pump is confirmed running. Loss of SumpOK locks out immediately.
- Loss of Feedback, overload, VFD fault, raw input fault, or CommOK locks out the system. When stopped, clear the integral and target frequency. Timers are non-retentive.
- MCR here is the MasterEnable logic gate used for the training rig. E-Stop, overload, dry-run protection, high-pressure protection, and power isolation must have independent hardwired circuits suitable for the equipment. PLC signals are for monitoring only. The adapter must prioritize STOP and provide a fail-safe state on communication loss.

## Differences from the original

The source design is a two-pump station with P1 VFD, backup P2 DOL, flow/valve, and total runtime. This example selects one VFD pump within the S43 scope and omits P2, duty swap, flow, valve, total runtime, and Test Mode bypass. Use the same Start/Stop buttons in Auto/Manual. Do not bypass protection. Redesign the PI controller, with the command frequency in 0,01 Hz instead of AO percentage. Put AO encoding or communication in the adapter. Add raw input validation, restart prevention, edge-triggered reset, latched high/low-pressure trips, limits, and ramp. Do not copy the original Ladder.

## Assumptions

- The adapter normalizes the 4-20 mA raw input to the specified range and does not mask out-of-range faults. If the module clamps raw input, use the module diagnostic bit in the adapter layer to pass the fault to the logic.
- DrvRunning is actual or simulated external feedback; DrvFault is TRUE on a fault. StopOK, EStopOK, OverloadOK, SumpOK, HighSwitchOK, and CommOK are TRUE when healthy.
- RawSpan is a fixed positive value. Variables are non-retentive. Use one cyclic task and preserve rung order.
- Frequency 10..50 Hz, gain, SP, and time are illustrative parameters. Tune them to the actual pump, water system, and startup time.

## Testing

From the repository root:

```powershell
python tools/ladder_ir.py export 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json --out 30_templates/G09_projects/pump_station_pid_vfd
python tools/ladder_ir.py validate 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json
python tools/evaluate_templates.py --group G09_projects --only pump_station_pid_vfd --no-report
python tools/plc_validate.py --template pump_station_pid_vfd
python tools/plc_lint.py 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json
python tools/mutate_templates.py --group G09_projects --only pump_station_pid_vfd --all --targets ".*"
```

- Schema: VALID; evaluate: 51 checks passed; plc_validate: ok true, 19/19 cases, 20 invariants.
- Lint: 0 errors, 0 warnings, 5 info L011 due to intentional use of previous-scan state.
- Mutation: 29/30, one equivalent mutation at the end of the scan (r42 removes DrvRun, r44 always clears FreqRef when stopped). Crashes do not count as passes.

## Sources

- Project_05, doc_id `9d6386c3bf57`, PDF pp. 1, 3, 5, 7; README and MIT license in the source repository.
- FX3U `42ccf0ec3a21`: pp. 90-105, 133-134 (devices, timer, D); 185-193, 201-204 (logic); 273-282 (arithmetic); 338-339, 489-492, 507-510, 519-520 (REAL); 656-657, 663-665 (comparison, LIMIT); 478-481 (FNC88 PID).
- Siemens `2858fe1bb0a9`, pp. 81-95, 268-269 (memory areas, data types, scaling); `8a53125452ab`, pp. 245-261 (PID_Compact).
- IEC TON `63b123cc9026`, pp. 40-41; FX5 `31932c6bc71b`, pp. 55-56, 138-140. See [vendor_project.md](vendor_project.md) for details.

## Limitations

The ST-subset and FX3U IL-subset models in the repository have been verified with an ideal scan. Import/compile in GX Works, TIA Portal, CODESYS or testing on actual PLC/VFD hardware has not been performed. On actual hardware, use PID_Compact (S7-1200) or FNC88 PID (FX3U) as appropriate, with a deterministic sampling task, tuning and independent limits; verify CPU/firmware support. The sample does not model hydraulics, pump inertia, sensor characteristics, actual frequency or mechanical feedback. Do not use as an actual safety circuit.

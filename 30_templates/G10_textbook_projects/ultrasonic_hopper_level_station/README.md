# Ultrasonic hopper level feeding station

`ultrasonic_hopper_level_station` · phase 6.10 · analog_v1 · software_checked

## Use cases

Bulk material hopper training rig with a conveyor or feed valve, a 4-20 mA ultrasonic sensor at the top of the hopper and an independent high-high level presence sensor.

## Variables and proposed mapping

| Tag | FX3U | S7-1200 | Meaning |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Emergency stop chain healthy |
| StopOK | X001 | I0.1 | NC stop pushbutton healthy |
| OverloadOK | X002 | I0.2 | Overload protection healthy |
| SignalOK | X003 | I0.3 | Analog diagnostics healthy |
| HighSwitchOK | X004 | I0.4 | High-high level switch not actuated |
| Auto | X005 | I0.5 | TRUE automatic, FALSE manual |
| Start | X006 | I0.6 | Enable operation |
| Reset | X007 | I0.7 | Clear trip when conditions are met |
| ManualFeed | X010 | I1.0 | Press and hold for manual feeding |
| FeedCmd | Y000 | Q0.0 | Feed command |
| SensorFault | Y001 | Q0.1 | Signal loss/out of range |
| HighTrip | Y002 | Q0.2 | Overfill trip |
| TimeoutFault | Y003 | Q0.3 | No level increase |
| LowAlarm | Y004 | Q0.4 | Low alarm |
| HighAlarm | Y005 | Q0.5 | High alarm |
| AlarmLamp | Y006 | Q0.6 | Common fault indication |
| RunLamp | Y007 | Q0.7 | Feed command indication |
| Raw (INT) | D0 | MW10 | Normalized value |
| RawReal, RawSpan, Fraction | D2, D4, D6 | MD12, MD16, MD20 | Trung gian scale |
| DistanceIn, InstantLevel, Level | D8, D10, D12 | MD24, MD28, MD32 | inch, instantaneous %, filtered % |
| Delta, WeightedDelta | D14, D16 | MD36, MD40 | Intermediate filter values |
| ProgressBase, RiseAmount | D18, D20 | MD44, MD48 | Level increase monitoring |
| Initialized, ModeChanged, PrevAuto, StartReleased, PrevReset, ResetAllowed, Healthy, Progress, MasterEnable, RunEnabled, AutoDemand | M0..M10 | M0.0..M1.2 | States in order |
| LowDelay, HighDelay, ProgressTimer | T0..T2 | Instance TON | 300 ms, 300 ms, 2 s |

## Operation

Adapter provides a signed INT, with raw 0..27648 corresponding to 4..20 mA. Below 4 mA, report negative raw or SignalOK FALSE; above the range, report raw > 27648 or SignalOK FALSE. Do not suppress diagnostics by clamping raw. Assume 4 mA corresponds to 3 inch (full), and 20 mA corresponds to 12 inch (empty).

- Fraction = Raw / 27648; DIV runs only when the signal is valid and RawSpan > 0.
- DistanceIn = 3 + 9 × Fraction; InstantLevel = 100 × (1 - Fraction).
- Level = previous Level + 0,5 × (InstantLevel - previous Level); the first valid sample is assigned directly. On signal loss, retain the last DistanceIn, InstantLevel and Level.
- Auto switches on below 25% and latches until the level exceeds 75%. Manual feeding runs while ManualFeed is held and Level <= 75%, after Start has been pressed.
- LowAlarm activates below 25% continuously for 300 ms and clears at >= 37,5%. HighAlarm activates above 75% continuously for 300 ms and clears at <= 62,5%. A signal fault retains existing alarms and clears the delay timers.
- HighTrip latches when InstantLevel >= 87,5% or HighSwitchOK is FALSE. A rising edge of Reset clears the high trip only when the chain is healthy, Start and ManualFeed have been released, and InstantLevel <= 75%.
- During feeding, if InstantLevel rises by at least 2 percentage points from ProgressBase, update the baseline and restart monitoring. Insufficient increase within 2 s latches TimeoutFault. A rising edge of Reset clears the fault only when healthy and the control buttons are released.

## Sequence/states

R01-R12 check the signal, scale, filter and initialize. R13-R18 handle alarms. R19-R29 detect mode changes, healthy conditions, reset, trip and monitor progress. R30-R33 handle software MCR, enable latching, Auto demand and output command. R34-R38 drive indicator lamps and store previous scan states.

Cold start retains no state. Release Start and press it again to enable operation. A mode change or loss of healthy conditions clears RunEnabled and AutoDemand. ManualFeed may be held while pressing Start; once enabled, manual feeding runs only while the button is held and the level is below the high limit.

## Safety

MasterEnable requires EStopOK, StopOK, OverloadOK, HighSwitchOK, a healthy analog signal, no trip, no timeout and no Reset. FeedCmd switches off in the same scan when these conditions are lost. There is only one load. The common fault lamp covers SensorFault, HighTrip, TimeoutFault, loss of EStopOK or OverloadOK. RunLamp indicates the command only and does not confirm actual motion.

Independent emergency stop, overload protection and overflow protection circuits are required according to the machine safety design. MCR in the template is software enable logic only; it does not replace a safety relay, protective devices or hardwired circuits.

## Design additions beyond the textbook

PLC Handbook describes ultrasonic/laser distance measurement and CLICK C0-04AD-1 4-20 mA analog channel configuration, scaling 3-12 inch into DF1 and comparing a distance of 8 inch. Pages 36-39 introduce object detection. The project adds height percentage calculation, an assumed raw adapter, filtering, a high-high level sensor, thresholds, hysteresis, timing, reset, modes, interlocks, alarms and feed monitoring. These values are selected for the training rig design.

Based on G04 templates low_pass_filter, threshold_alarm_hysteresis, high_high_trip and level_onoff_control.

## Assumptions

Cycle time 100 ms, filter coefficient 0,5 per scan, linear distance range. The percentage represents relative height, not mass or conical hopper volume. The material surface must provide sufficient reflection; dust, tilt, dead zones and noise must be checked on the equipment. Monitoring uses instantaneous level and may be affected by noise. Timers and states are non-retentive.

## Testing

38 rungs, 26 cases, 100 ms simulation cycle. Run from the repo root:

| Command | Actual result |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json` | VALID |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only ultrasonic_hopper_level_station --no-report` | passed 50, templates 1 |
| `python tools/plc_validate.py --template ultrasonic_hopper_level_station` | ok true; 26/26 ca |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json` | 0 error, 1 warning, 7 info |
| `python tools/mutate_templates.py --group G10_textbook_projects --only ultrasonic_hopper_level_station --all --targets ".*"` | 30/31, 1 equivalent |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json --out 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station` | EXPORTED; SHA-256 of the 4 exported files unchanged after LF normalization |

Initial mutation result: 28/31. Added test cases for ResetAllowed when Reset is FALSE and ManualFeed in Auto at 50%, detecting two additional mutants. Only equivalent mutant: index 32 (r33), removing MasterEnable from FeedCmd. R31 computes RunEnabled after r30, requiring MasterEnable in the same scan; r33 still requires RunEnabled. Therefore, removing this contact does not change FeedCmd in any valid state. Retain the direct interlock for readability.

L003 r12: Initialized is the first valid sample initialization flag, intentionally SET until cold start, non-retentive. L011 r08 Level (filter), r11 Initialized (first sample), r19 PrevAuto (mode change), r21 PrevReset (reset edge), r24 ProgressBase (baseline), r26/r27 FeedCmd (previous scan command), and r31 StartReleased (button released in the previous scan) are all intentional.

The current Mutation tool only removes leaf conditions in actions with target/dst; it does not cover all operations or TON inputs. Direct test cases cover warnings, limits, faults, and actuation timing. The siemens_lad.md file contains an en dash generated by the fixed exporter in the source attribution section; retain the exported file content as required.

## Sources

- PLC Handbook `6a68d631c972`, trang PDF 36-39 (Object Detection), 40-42 (Distance Measuring).
- FX3U `42ccf0ec3a21`, trang 90-105, 185-193, 201-204, 489-492, 507-510, 519-520; analog `0c230f03bb59`, trang 98.
- S7-1200 `2858fe1bb0a9`, trang 81-95, 268-269; FX5 `31932c6bc71b`, trang 55-56, 138-140; IEC TON `63b123cc9026`, trang 40-41.

## Limitations

Software model, suggested addresses only. Not yet compiled or commissioned on a real PLC. Analog calibration, suitable module and sensor selection, actual timing measurements, and protective circuit checks are required.

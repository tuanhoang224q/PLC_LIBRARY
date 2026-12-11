# Pneumatic pick-and-place and sorting station

`pneumatic_pick_place_station` · phase 6.9 · `analog_v1` (IR 1.1)

## Use cases

Training/test-bench template for picking a workpiece from the pickup position to a tray, sorting good and rejected workpieces using a pusher mechanism. Based on G03 `pneumatic_sequence` (one-hot steps) and G08 `pump_duty_standby` (fault lockout, monitoring, Reset edge). Redesigned from the functional description and I/O of `Project_04_Pneumatic_Pick_and_Place` (MIT). The source for modifications is `program.ladder.json`; four export formats are generated automatically.

## Variables and mapping

| BOOL variable | FX3U | S7-1200 | Meaning |
| --- | --- | --- | --- |
| EStopOK | X000 | I0.0 | TRUE when the emergency-stop circuit is healthy |
| StopOK | X001 | I0.1 | TRUE when the normal Stop button is released |
| StartPB | X002 | I0.2 | Start button |
| ResetPB | X003 | I0.3 | Fault reset button |
| AutoMode | X004 | I0.4 | TRUE for Auto, FALSE for single cycle |
| PartPresent | X005 | I0.5 | Workpiece present |
| PartType | X006 | I0.6 | TRUE for a good workpiece |
| XHome | X007 | I0.7 | X at home position |
| XExtended | X010 | I1.0 | X at the placement position |
| ZUp | X011 | I1.1 | Z up |
| ZDown | X012 | I1.2 | Z down |
| GripOpen | X013 | I1.3 | Gripper open |
| GripClosed | X014 | I1.4 | Gripper closed |
| RejectHome | X015 | I1.5 | Reject pusher at home |
| RejectExtended | X016 | I1.6 | Reject pusher extended |
| TrayFull | X017 | I1.7 | Tray full |
| PressureOK | X020 | I2.0 | Air pressure healthy (added) |
| XExtend | Y000 | Q0.0 | X extend command |
| XRetract | Y001 | Q0.1 | X retract command |
| ZValveDown | Y002 | Q0.2 | Z down command |
| ZValveUp | Y003 | Q0.3 | Z up command |
| GripValveClose | Y004 | Q0.4 | Gripper close command |
| GripValveOpen | Y005 | Q0.5 | Gripper open command |
| RejectExtend | Y006 | Q0.6 | Reject pusher extend command |
| RunLamp | Y007 | Q0.7 | Cycle running lamp |
| StopLamp | Y010 | Q1.0 | Idle lamp |
| Alarm | Y011 | Q1.1 | Latched fault |
| AutoLamp | Y012 | Q1.2 | Auto mode indicator |
| Beep | Y013 | Q1.3 | One-scan completion pulse |

The internal S7 mapping retains equivalent addresses from the original where available, and adds areas from M10 onward for the new design. FX X/Y addresses use octal numbering.

| Variable | FX3U | Proposed S7-1200 |
| --- | --- | --- |
| MasterEnable, CycleActive, StopReq | M25, M29, M26 | M0.0, M0.1, M0.2 |
| Timeout, SensorFault, TrayFault | M21, M20, M22 | M0.4, M0.5, M0.6 |
| RunAuto, PartGood, Home | M27, M28, M19 | M10.0, M1.1, M1.3 |
| Idle to WaitClear (14 steps in the table below) | M0 to M13 | M20.0 to M21.5 |
| Initialized, StartPrev, ResetPrev, StartPulse, ResetPulse | M14 to M18 | M22.0 to M22.4 |
| RawFault, ResetAllowed | M23, M24 | M22.5, M22.6 |
| GoStart to GoRearm (18 bits in IR order) | M30 to M47 | M23.0 to M25.1 |
| T_PickDown to T_RetractReject | T0 to T9 | 10 separate IEC TON instances |
| T_CloseDwell, T_OpenDwell, T_RejectDwell | T10, T11, T12 | 3 separate IEC TON instances |
| TotalCount, GoodCount, RejectCount (DINT) | D0, D2, D4 (2 words per variable) | Counter DB, 3 DINT tags |

## Operation

Cold start sets the state to Idle and counters to 0. The Start edge is accepted after the initialization scan when Home, StopOK, and MasterEnable are healthy. Home = XHome AND ZUp AND GripOpen AND RejectHome. The operator must restore the mechanism to a safe condition and then confirm Home. The template does not automatically home the mechanism.

Select single-cycle or Auto mode at Start. In Auto mode, wait for a workpiece, process each workpiece, and wait for PartPresent to turn OFF before accepting the next workpiece. A normal Stop or a change from Auto to single-cycle latches a stop request at the end of the cycle. While waiting for a workpiece or waiting for a workpiece to leave, return to Idle immediately. Switching from single-cycle to Auto does not extend a cycle that has already started. A new Start edge is required to resume operation.

PartType is latched into PartGood when a workpiece is accepted. A good workpiece completes after X returns home. A rejected workpiece also runs the reject mechanism. Complete remains ON for one scan and increments TotalCount and the corresponding category counter. The three DINT counters saturate at 32767 and are not retained across cold start.

## Sequence/states

| Step | Main command | Next condition |
| --- | --- | --- |
| Idle | All valves OFF | Valid Start |
| WaitPart | Wait for a workpiece | Workpiece present, Home, no stop request |
| PickDown | Z down at X home, gripper open | ZDown |
| CloseGrip | Close gripper | GripClosed stable for 300 ms |
| Lift | Z up, gripper closed | ZUp |
| Traverse | X extends when Z is up and gripper is closed | XExtended |
| PlaceDown | Z down at the placement position | ZDown |
| OpenGrip | Open gripper | GripOpen stable for 300 ms |
| Raise | Z up, gripper open | ZUp |
| ReturnX | X returns home when Z is up | XHome; branch according to PartGood |
| PushReject | Push out the rejected part | RejectExtended |
| RetractReject | Pusher valve OFF, spring return | RejectHome stable for 1 s |
| Complete | Pulse Beep, count | Idle or WaitClear |
| WaitClear | Wait for part removal | PartPresent FALSE, Home, no stop request |

Each motion requires the target sensor and the auxiliary position conditions specified in the IR. Ten separate TON timers monitor steps for 8 s (T0 to T9), including settling time. Timers are called before transition conditions are latched; each scan allows at most one state transition using Go bits computed before SET/RST.

## Safety

EStopOK FALSE, PressureOK FALSE, both opposing sensors TRUE, timeout, or a full tray with a good part latch Alarm, abort the cycle to Idle, and cut all seven valve commands in the detection scan. Loss of Home during WaitPart, WaitClear, or Complete also triggers a fault. Reset requires a new edge, Idle, Home, StopOK, Start released, all active faults cleared, and an empty tray. Clearing faults does not restart operation automatically.

Three opposing coil pairs have separate cross-interlock contacts and mutually exclusive step conditions. Hardwired emergency stop, valve coil interlocking, fall prevention, and energy isolation must be independent of the PLC. The template is not a certified safety function.

## Differences from the original

- Switch to one-hot with Idle and latch transition conditions in advance; faults take priority over step transitions.
- Add PressureOK and opposing sensor checks; Reset requires Home, cleared faults, and a new edge.
- The source describes Auto/Manual, but only the Auto sequence is specified; the template uses single-cycle/Auto operation and provides no jog.
- The source uses double-coil 5/2 valves; the template assumes closed-center 5/3 valves for X/Z/gripper and a single-coil spring-return valve for the reject pusher.
- Use DINT counters to verify per-product values across two software models.

## Assumptions

Double-coil 5/3 valves return to center when OFF. A closed center does not guarantee load holding in the event of air leakage or pressure loss. Z requires independent fall prevention, and the gripper requires a part-retention mechanism independent of compressed air, assessed against the actual load. The single-coil reject valve returns by spring force when the command is lost, provided the mechanism is not jammed. The operator must restore safe conditions before Reset. Feedback and PartType must match the part position; 100 ms is the ideal simulated scan time.

## Testing

```powershell
python tools/ladder_ir.py validate 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json
python tools/ladder_ir.py export 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json --out 30_templates/G09_projects/pneumatic_pick_place_station
python tools/evaluate_templates.py --group G09_projects --only pneumatic_pick_place_station --no-report
python tools/plc_validate.py --template pneumatic_pick_place_station
python tools/plc_lint.py 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json
python tools/mutate_templates.py --group G09_projects --only pneumatic_pick_place_station --all --targets ".*"
```

S43 results (retested by Claude): validate VALID; evaluate passed (81 cases); plc_validate ok; lint 0 error, 0 warning; XSD PASS; mutation **154/172**. All 18 surviving mutants are equivalent:

- r046 removes GripClosed, r050 removes GripOpen, r055 removes RejectHome: T_CloseDwell/T_OpenDwell/T_RejectDwell (r018–r020) already include the corresponding sensor in their inputs and execute earlier, so Q turns OFF within the same scan.
- r044 and r059 remove Home: loss of Home during WaitPart/WaitClear causes r007 to set SensorFault, triggering Alarm and MasterEnable FALSE. r028 clears the step before the transition rung is reached.
- r105–r111 remove MasterEnable or opposing valve cross-interlocks: Alarm has already cleared all steps. The one-hot steps are mutually exclusive. Cross-interlocks and MasterEnable are retained at the valve coil itself in accordance with the mutually exclusive load convention.

## Sources

- `6c11a7ce365e`, PDF pages 1, 3, 5, 7: source project, I/O, sequence, and indicator lights (MIT).
- `42ccf0ec3a21`, pp. 90-109, 185-204, 216-217, 251-253, 273-276, 656-657: FX3U devices, timers, contacts, SET/RST, numeric data transfer, addition, and comparison.
- `31932c6bc71b`, pp. 55-56, 230-231: FX5 output instructions and DADD.
- `2858fe1bb0a9`, pp. 82, 201-206, 214, 219-220: S7-1200 memory areas, TON, comparison, and ADD.
- `63b123cc9026`, pp. 26, 40-41: IEC ADD and TON.

## Limitations

Simulation does not verify gripping force, air leakage, falling loads, sensors stuck at valid levels, physical timing, or mechanical travel. IDE import/build and actual PLC operation have not been performed. See `vendor_project.md` for vendor-specific conversion.

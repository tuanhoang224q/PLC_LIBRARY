# Tank heating and mixing

`tank_heat_mix` · phase 6.3 · S35 stream B · `core_scan_v1` · `software_checked`

## Use cases
Template for learning, training rigs and as a starting point for engineers. The application logic is an internal design, not a process validated by the manual.
Fill to the high level → heat and mix until TempReached → hold for 15 s (Heater off, Mixer running) → drain until Low FALSE → Idle.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| ResetPB | BOOL | input | X001 |
| StopOK | BOOL | input | X002 |
| OverloadOK | BOOL | input | X003 |
| HighHighOK | BOOL | input | X004 |
| LevelLow | BOOL | input | X005 |
| LevelMid | BOOL | input | X006 |
| LevelHigh | BOOL | input | X007 |
| OverTempOK | BOOL | input | X010 |
| TempReached | BOOL | input | X011 |
| ValveFill | BOOL | output | Y000 |
| Heater | BOOL | output | Y001 |
| Mixer | BOOL | output | Y002 |
| ValveDrain | BOOL | output | Y003 |
| Alarm | BOOL | output | Y004 |
| StartPulse | BOOL | internal | M0 |
| StartPrev | BOOL | internal | M1 |
| Fault | BOOL | internal | M2 |
| Permit | BOOL | internal | M3 |
| Abort | BOOL | internal | M4 |
| Idle | BOOL | internal | M5 |
| Fill | BOOL | internal | M6 |
| Heat | BOOL | internal | M7 |
| Hold | BOOL | internal | M8 |
| Drain | BOOL | internal | M9 |
| Tr0 | BOOL | internal | M10 |
| Tr1 | BOOL | internal | M11 |
| Tr2 | BOOL | internal | M12 |
| Tr3 | BOOL | internal | M13 |
| Tr4 | BOOL | internal | M14 |
| FillTimer | TON | instance | T0 |
| HeatTimer | TON | instance | T1 |
| HoldTimer | TON | instance | T2 |
| DrainTimer | TON | instance | T3 |

StartPB/ResetPB are command pushbuttons; ...OK signals are TRUE when healthy. LevelLow/Mid/High are TRUE when the liquid reaches the corresponding switch. TempReached is a temperature-reached switch, not an analog value. Valve*/Heater/Mixer are actuator commands; Alarm is a latched fault alarm. Tr* are snapshots of the transition conditions before the step update, Permit/Abort/Fault are coordination bits.

## Step/transition diagram
| Step | Transition condition (with Permit) | Next step |
|---|---|---|
| Idle | `StartPulse` | Fill |
| Fill | `LevelHigh` | Heat |
| Heat | `TempReached` | Hold |
| Hold | `HoldTimer.Q` | Drain |
| Drain | `NOT LevelLow` | Idle |
| All steps | StopOK FALSE / Alarm / ResetPB | Idle, all actuators OFF |

Each scan allows only one transition from the step snapshot at the beginning of the scan. All Tr* are calculated before SET/RST, preventing multiple steps from being skipped if several sensors are already TRUE. One-hot is an end-of-scan invariant; SET of the next step followed by RST of the previous step produces an intermediate state that is not used to control the output.

## Rung (Ladder-IR)
| Rung | Action | Condition | Meaning |
|---|---|---|---|
| r1 | set Idle | `(NOT Idle AND NOT Fill AND NOT Heat AND NOT Hold AND NOT Drain)` | Initialize Idle when no step is active; cold start with all bits FALSE. |
| r2 | normal StartPulse | `(StartPB AND NOT StartPrev)` | Generate the rising edge of Start using the previous-scan memory bit. |
| r3 | normal StartPrev | `StartPB` | Store Start even during stop/fault/reset to prevent automatic restart. |
| r4 | TON FillTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Fill AND NOT LevelHigh))` | TON FillTimer 30000 ms; called every scan, reset when the condition is no longer met. |
| r5 | TON HeatTimer 60000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Heat AND NOT TempReached))` | TON HeatTimer 60000 ms; called every scan, reset when the condition is no longer met. |
| r6 | TON HoldTimer 15000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND Hold)` | TON HoldTimer 15000 ms; called every scan, reset when the condition is no longer met. |
| r7 | TON DrainTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow))` | TON DrainTimer 30000 ms; called every scan, reset when the condition is no longer met. |
| r8 | normal Fault | `(NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR NOT OverTempOK OR FillTimer.Q OR HeatTimer.Q OR DrainTimer.Q OR ((Heat OR Hold) AND NOT LevelMid))` | Detects protection trips, contradictory level sensors, level loss during processing, and timeouts. |
| r9 | normal Alarm | `(Fault OR (Alarm AND NOT ResetPB))` | Alarm latches. An active fault takes priority over Reset. |
| r10 | normal Permit | `(StopOK AND NOT Alarm AND NOT ResetPB)` | Enables the sequence. Stop, Alarm, and Reset take priority over Start. |
| r11 | normal Abort | `(NOT StopOK OR Alarm OR ResetPB)` | Aborts the sequence and returns to Idle without automatic draining. |
| r12 | normal Tr0 | `(Permit AND Idle AND StartPulse)` | Captures the Idle → Fill transition before any step updates. |
| r13 | normal Tr1 | `(Permit AND Fill AND LevelHigh)` | Captures the Fill → Heat transition before any step updates. |
| r14 | normal Tr2 | `(Permit AND Heat AND TempReached)` | Captures the Heat → Hold transition before any step updates. |
| r15 | normal Tr3 | `(Permit AND Hold AND HoldTimer.Q)` | Captures the Hold → Drain transition before any step updates. |
| r16 | normal Tr4 | `(Permit AND Drain AND NOT LevelLow)` | Captures the Drain → Idle transition before any step updates. |
| r17 | set Fill | `Tr0` | SET the next step, Fill. |
| r18 | reset Idle | `Tr0` | RST the previous Idle step using the captured transition bit. |
| r19 | set Heat | `Tr1` | SET the next step, Heat. |
| r20 | reset Fill | `Tr1` | RST the previous Fill step using the captured transition bit. |
| r21 | set Hold | `Tr2` | SET the next step, Hold. |
| r22 | reset Heat | `Tr2` | RST the previous Heat step using the captured transition bit. |
| r23 | set Drain | `Tr3` | SET the next step, Drain. |
| r24 | reset Hold | `Tr3` | RST the previous Hold step using the captured transition bit. |
| r25 | set Idle | `Tr4` | SET the next step, Idle. |
| r26 | reset Drain | `Tr4` | RST the previous Drain step using the captured transition bit. |
| r27 | reset Fill | `Abort` | Aborts the Fill step on Stop/fault/reset. |
| r28 | reset Heat | `Abort` | Aborts the Heat step on Stop/fault/reset. |
| r29 | reset Hold | `Abort` | Aborts the Hold step on Stop/fault/reset. |
| r30 | reset Drain | `Abort` | Aborts the Drain step on Stop/fault/reset. |
| r31 | set Idle | `Abort` | Stop/fault/reset takes final priority in the state logic. |
| r32 | normal ValveFill | `(Permit AND Fill AND NOT LevelHigh AND NOT ValveDrain)` | The fill valve is interlocked with the drain valve and closes immediately when the tank is full. |
| r33 | normal Mixer | `(Permit AND (Heat OR Hold) AND LevelLow)` | Mixing runs during heating/holding, only when liquid is present. |
| r34 | normal Heater | `(Permit AND Heat AND NOT TempReached AND LevelMid AND Mixer AND OverTempOK)` | Heating uses level-based dry-run protection and a mixer command, with overtemperature protection. |
| r35 | normal ValveDrain | `(Permit AND Drain AND NOT ValveFill)` | The drain valve is interlocked with the fill valve. |

## Safety, assumptions and limitations
- Application design for internal training/bench use; software_checked, not tested in an actual IDE/PLC.
- StopOK/OverloadOK/HighHighOK/OverTempOK (if present) are TRUE when healthy. Stop or a fault closes all valves and stops mixing/heating; no automatic draining because a safe recovery path has not been confirmed.
- E-Stop must be an independent hardwired safety circuit; hardwired interlocking of the fill/drain valves and thermal/level/contactor protection must follow the control panel design.
- Level signals are ordered Low <= Mid <= High by height; High TRUE implies Mid/Low TRUE. Contradictory levels trigger Alarm. Level loss during mixing/heating triggers Alarm.
- Reset aborts the sequence and clears Alarm only after the cause is removed; an active fault takes priority over Reset. Start held through a fault/reset does not create a new edge. On cold start, Start TRUE is treated as a new edge; add an anti-restart procedure outside this template if required.
- All variables are non-retentive. The one-hot state is checked at the end of each scan after SET/RST and is not guaranteed between two rungs; no task/interrupt reads intermediate step states.
- Fixed timers, 100 ms model scan. Timers are called before step transitions, so they start on the scan after entering a step. The first TRUE occurs at ET=0. Q occurs after approximately P/100 scans. Reaching the target sensor by the deadline takes priority as a successful completion because the timeout timer is disabled; Stop/protection still takes priority.
- Fill and drain timeout is 30 s per step; heating is 60 s, and temperature hold is 15 s with no PID control.
- Outputs are commands only, with no valve/contactor feedback. FX3U addresses are octal examples. A sensor stuck at a plausible state cannot be diagnosed.

Stop does not initiate draining. The tank remains sealed to prevent hot liquid/untreated mixture from entering an unverified drain line. Tank recovery after a fault requires a separate procedure; this template has no manual drain mode. Software interlocking does not confirm that a valve has mechanically closed.

## Mapping to actual SFC/STL
- FX3U: map Idle to S0 and subsequent steps to S20 onward; initialize S0, use STL for the step region, and end with RET. Redesign the Stop/Alarm branch and the reset of the entire sequence. The current generated file uses only M bits and SET/RST, with no STL/RET. See 42ccf0ec3a21 pp.762–765.
- FX5: create the corresponding steps, transitions, and actions in SFC/GX Works3 (51d7829ad405 p.7). Select the timer instance and project initialization settings. Do not copy FX3U addresses.
- S7-1500: use GRAPH with Idle as the initial step and protection interlocks in the actions; GRAPH is unavailable on S7-1200 according to fed04eaddbee p.11. The siemens_lad.md file documents LAD only and is not a GRAPH import file.
- CODESYS: when implementing SFC, map each step bit to a step, Tr* to a transition, and each output to a non-retentive action. Reset timers when leaving a step. This is internal design guidance. Verify the action qualifier, initial step, and target-version libraries. No compiled SFC project is available yet.
Native SFC is recommended when the sequence is long, has multiple/parallel branches, requires step monitoring, or needs manual recovery. Do not mechanically replace SET/RST with STL. Re-verify step transition timing, action order, protection priority, and timer resets.

## Files and regeneration
Source of truth: program.ladder.json. Four auto-generated files: program.st, program.fx3u.il, program.plcopen.xml, siemens_lad.md. testcases.json contains scenarios and invariants.

`python tools/ladder_ir.py export 30_templates/G03_sequence/tank_heat_mix/program.ladder.json --out 30_templates/G03_sequence/tank_heat_mix`

## Testing
22 test cases, 3031 scans per model, 18 invariants checked on every scan. Coverage includes the complete cycle, Stop at every active step, Start held through Stop/fault, Reset, protection trips, contradictory level signals, and timer boundaries.
`python tools/evaluate_templates.py --group G03_sequence --only tank_heat_mix --no-report`

XSD TC6 2.01 validated with tools/evaluate_ladder_xml.ps1. Test results and mutation records are in tracking/s35_review_sample.json. Only the ST/IL submodels have been tested. No GX Works/CODESYS/TIA import/compile or actual PLC testing has been performed.

## Sources (1-based PDF pages read in 10_processed/text)
- `42ccf0ec3a21` pp.97–98: State relays and step transitions; not a tank-mixing formula.
- `42ccf0ec3a21` p.100: Standard timers and the FX3U time base.
- `42ccf0ec3a21` p.102: K preset and scan-time error.
- `42ccf0ec3a21` pp.762–765: Step/condition assignment, S0 initialization, STL, and RET.
- `51d7829ad405` p.7: FX5 supports SFC representation of steps and execution conditions.
- `fed04eaddbee` p.11: GRAPH is available on S7-1500 and unavailable on S7-1200.

# Mixing Two Liquids

`tank_mixing` · phase 6.3 · S35 flow B · `core_scan_v1` · `software_checked`

## Use cases
Template for learning, training rigs and as a starting point for engineers. The application logic is an internal design, not a process validated by the manual.
Fill A to Mid → fill B to High → mix for 10 s → drain until Low is FALSE → continue draining for an additional 2 s → Idle or repeat if CycleMode.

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
| CycleMode | BOOL | input | X010 |
| ValveA | BOOL | output | Y000 |
| ValveB | BOOL | output | Y001 |
| Mixer | BOOL | output | Y002 |
| ValveDrain | BOOL | output | Y003 |
| Alarm | BOOL | output | Y004 |
| StartPulse | BOOL | internal | M0 |
| StartPrev | BOOL | internal | M1 |
| Fault | BOOL | internal | M2 |
| Permit | BOOL | internal | M3 |
| Abort | BOOL | internal | M4 |
| Idle | BOOL | internal | M5 |
| FillA | BOOL | internal | M6 |
| FillB | BOOL | internal | M7 |
| Mix | BOOL | internal | M8 |
| Drain | BOOL | internal | M9 |
| Tail | BOOL | internal | M10 |
| Tr0 | BOOL | internal | M11 |
| Tr1 | BOOL | internal | M12 |
| Tr2 | BOOL | internal | M13 |
| Tr3 | BOOL | internal | M14 |
| Tr4 | BOOL | internal | M15 |
| Tr5 | BOOL | internal | M16 |
| Tr6 | BOOL | internal | M17 |
| FillATimer | TON | instance | T0 |
| FillBTimer | TON | instance | T1 |
| MixTimer | TON | instance | T2 |
| DrainTimer | TON | instance | T3 |
| TailTimer | TON | instance | T4 |

StartPB/ResetPB are command pushbuttons; ...OK signals are TRUE when healthy. LevelLow/Mid/High are TRUE when the liquid reaches the corresponding switch. TempReached is a temperature-reached switch, not an analog value. Valve*/Heater/Mixer are actuator commands; Alarm is a latched fault alarm. Tr* are snapshots of the transition conditions before the step update, Permit/Abort/Fault are coordination bits.

## Step/transition diagram
| Step | Transition condition (with Permit) | Next step |
|---|---|---|
| Idle | `StartPulse` | FillA |
| FillA | `LevelMid` | FillB |
| FillB | `LevelHigh` | Mix |
| Mix | `MixTimer.Q` | Drain |
| Drain | `NOT LevelLow` | Tail |
| Tail | `(TailTimer.Q AND NOT CycleMode)` | Idle |
| Tail | `(TailTimer.Q AND CycleMode)` | FillA |
| All steps | StopOK FALSE / Alarm / ResetPB | Idle, all actuators OFF |

Each scan allows only one transition from the step snapshot at the beginning of the scan. All Tr* are calculated before SET/RST, preventing multiple steps from being skipped if several sensors are already TRUE. One-hot is an end-of-scan invariant; SET of the next step followed by RST of the previous step produces an intermediate state that is not used to control the output.

## Rung (Ladder-IR)
| Rung | Action | Condition | Meaning |
|---|---|---|---|
| r1 | set Idle | `(NOT Idle AND NOT FillA AND NOT FillB AND NOT Mix AND NOT Drain AND NOT Tail)` | Initialize Idle when no step is active; all bits are FALSE on cold start. |
| r2 | normal StartPulse | `(StartPB AND NOT StartPrev)` | Generate the rising edge of Start using the previous-scan memory bit. |
| r3 | normal StartPrev | `StartPB` | Store Start even during stop/fault/reset to prevent automatic restart. |
| r4 | TON FillATimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (FillA AND NOT LevelMid))` | TON FillATimer 30000 ms; called every scan and reset when its condition is no longer met. |
| r5 | TON FillBTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (FillB AND NOT LevelHigh))` | TON FillBTimer 30000 ms; called every scan and reset when its condition is no longer met. |
| r6 | TON MixTimer 10000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND Mix)` | TON MixTimer 10000 ms; called every scan and reset when its condition is no longer met. |
| r7 | TON DrainTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow))` | TON DrainTimer 30000 ms; called every scan, reset when the condition is no longer met. |
| r8 | TON TailTimer 2000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Tail AND NOT LevelLow))` | TON TailTimer 2000 ms; called on every scan and reset when the condition is no longer met. |
| r9 | normal Fault | `(NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR FillATimer.Q OR FillBTimer.Q OR DrainTimer.Q OR (Mix AND NOT LevelLow))` | Detects protection trips, conflicting level sensors, level loss during processing, and timeouts. |
| r10 | normal Alarm | `(Fault OR (Alarm AND NOT ResetPB))` | Alarm is latched; an active fault takes priority over Reset. |
| r11 | normal Permit | `(StopOK AND NOT Alarm AND NOT ResetPB)` | Enables the sequence; Stop, Alarm, and Reset take priority over Start. |
| r12 | normal Abort | `(NOT StopOK OR Alarm OR ResetPB)` | Aborts the sequence and returns to Idle without automatic draining. |
| r13 | normal Tr0 | `(Permit AND Idle AND StartPulse)` | Captures the Idle → FillA transition before any step updates. |
| r14 | normal Tr1 | `(Permit AND FillA AND LevelMid)` | Captures the FillA → FillB transition before any step updates. |
| r15 | normal Tr2 | `(Permit AND FillB AND LevelHigh)` | Captures the FillB → Mix transition before any step updates. |
| r16 | normal Tr3 | `(Permit AND Mix AND MixTimer.Q)` | Captures the Mix → Drain transition before any step updates. |
| r17 | normal Tr4 | `(Permit AND Drain AND NOT LevelLow)` | Captures the Drain → Tail transition before any step updates. |
| r18 | normal Tr5 | `(Permit AND Tail AND (TailTimer.Q AND NOT CycleMode))` | Captures the Tail → Idle transition before any step updates. |
| r19 | normal Tr6 | `(Permit AND Tail AND (TailTimer.Q AND CycleMode))` | Captures the Tail → FillA transition before any step updates. |
| r20 | set FillA | `Tr0` | SET the next step to FillA. |
| r21 | reset Idle | `Tr0` | RST the old Idle step; use the captured transition bit. |
| r22 | set FillB | `Tr1` | SET the next step to FillB. |
| r23 | reset FillA | `Tr1` | RST the old FillA step; use the captured transition bit. |
| r24 | set Mix | `Tr2` | SET the next step to Mix. |
| r25 | reset FillB | `Tr2` | RST the old FillB step; use the captured transition bit. |
| r26 | set Drain | `Tr3` | SET the next step to Drain. |
| r27 | reset Mix | `Tr3` | RST the old Mix step; use the captured transition bit. |
| r28 | set Tail | `Tr4` | SET the next step to Tail. |
| r29 | reset Drain | `Tr4` | RST the old Drain step; use the captured transition bit. |
| r30 | set Idle | `Tr5` | SET the next step to Idle. |
| r31 | reset Tail | `Tr5` | RST the old Tail step; use the captured transition bit. |
| r32 | set FillA | `Tr6` | SET the next step to FillA. |
| r33 | reset Tail | `Tr6` | RST the old Tail step; use the captured transition bit. |
| r34 | reset FillA | `Abort` | Cancels the FillA step on Stop/fault/Reset. |
| r35 | reset FillB | `Abort` | Cancels the FillB step on Stop/fault/Reset. |
| r36 | reset Mix | `Abort` | Cancels the Mix step on Stop/fault/Reset. |
| r37 | reset Drain | `Abort` | Cancels the Drain step on Stop/fault/Reset. |
| r38 | reset Tail | `Abort` | Cancels the Tail step on Stop/fault/Reset. |
| r39 | set Idle | `Abort` | Stop/fault/Reset takes final priority over the state. |
| r40 | normal ValveA | `(Permit AND FillA AND NOT LevelMid AND NOT ValveB AND NOT ValveDrain)` | ValveA is interlocked with ValveB and ValveDrain; it closes at the mid level. |
| r41 | normal ValveB | `(Permit AND FillB AND NOT LevelHigh AND NOT ValveA AND NOT ValveDrain)` | ValveB is interlocked with ValveA and ValveDrain; it closes at the high level. |
| r42 | normal Mixer | `(Permit AND Mix AND LevelLow)` | Mix for 10 s; dry running is not allowed. |
| r43 | normal ValveDrain | `(Permit AND (Drain OR Tail) AND NOT ValveA AND NOT ValveB)` | Drains until the low level is reached, then continues for another 2 s; it is interlocked with both inlet valves. |

## Safety, assumptions and limitations
- Application design for internal training/bench use; software_checked, not tested in an actual IDE/PLC.
- StopOK/OverloadOK/HighHighOK/OverTempOK (if present) are TRUE when healthy. Stop or a fault closes all valves and stops mixing/heating; no automatic draining because a safe recovery path has not been confirmed.
- E-Stop must be an independent hardwired safety circuit; hardwired interlocking of the fill/drain valves and thermal/level/contactor protection must follow the control panel design.
- Level signals are ordered Low <= Mid <= High by height; High TRUE implies Mid/Low TRUE. Contradictory levels trigger Alarm. Level loss during mixing/heating triggers Alarm.
- Reset aborts the sequence and clears Alarm only after the cause is removed; an active fault takes priority over Reset. Start held through a fault/reset does not create a new edge. On cold start, Start TRUE is treated as a new edge; add an anti-restart procedure outside this template if required.
- All variables are non-retentive. The one-hot state is checked at the end of each scan after SET/RST and is not guaranteed between two rungs; no task/interrupt reads intermediate step states.
- Fixed timers, 100 ms model scan. Timers are called before step transitions, so they start on the scan after entering a step. The first TRUE occurs at ET=0. Q occurs after approximately P/100 scans. Reaching the target sensor by the deadline takes priority as a successful completion because the timeout timer is disabled; Stop/protection still takes priority.
- 30 s timeout for filling and draining at each step; mixing for 10 s; continue draining for another 2 s continuously while Low is FALSE. When Low returns TRUE, reset TailTimer. Tail has no separate overall watchdog.
- Outputs are commands only, with no valve/contactor feedback. FX3U addresses are octal examples. A sensor stuck at a plausible state cannot be diagnosed.
- CycleMode repeats from Tail only after normal completion; it does not auto-start from Idle after Stop/Alarm. On a repeat, the previous drain-valve interlock state causes all valves to close for one scan before filling A.

Stop does not initiate draining. The tank remains sealed to prevent hot liquid/untreated mixture from entering an unverified drain line. Tank recovery after a fault requires a separate procedure; this template has no manual drain mode. Software interlocking does not confirm that a valve has mechanically closed.

## Mapping to actual SFC/STL
- FX3U: map Idle to S0 and subsequent steps to S20 onward; initialize S0, use STL for the step region, and end with RET. Redesign the Stop/Alarm branch and the reset of the entire sequence. The current generated file uses only M bits and SET/RST, with no STL/RET. See 42ccf0ec3a21 pp.762–765.
- FX5: create the corresponding steps, transitions, and actions in SFC/GX Works3 (51d7829ad405 p.7). Select the timer instance and project initialization settings. Do not copy FX3U addresses.
- S7-1500: use GRAPH with Idle as the initial step and protection interlocks in the actions; GRAPH is unavailable on S7-1200 according to fed04eaddbee p.11. The siemens_lad.md file documents LAD only and is not a GRAPH import file.
- CODESYS: when implementing SFC, map each step bit to a step, Tr* to a transition, and each output to a non-retentive action. Reset timers when leaving a step. This is internal design guidance. Verify the action qualifier, initial step, and target-version libraries. No compiled SFC project is available yet.
Native SFC is recommended when the sequence is long, has multiple/parallel branches, requires step monitoring, or needs manual recovery. Do not mechanically replace SET/RST with STL. Re-verify step transition timing, action order, protection priority, and timer resets.

## Files and regeneration
Source of truth: program.ladder.json. Four auto-generated files: program.st, program.fx3u.il, program.plcopen.xml, siemens_lad.md. testcases.json contains scenarios and invariants.

`python tools/ladder_ir.py export 30_templates/G03_sequence/tank_mixing/program.ladder.json --out 30_templates/G03_sequence/tank_mixing`

## Testing
21 cases, 2165 scans per model, 23 invariants checked on every scan. Coverage includes the full cycle, Stop at every active step, Start held through Stop/fault, Reset, protection, contradictory level signals, and timer boundaries.
`python tools/evaluate_templates.py --group G03_sequence --only tank_mixing --no-report`

XSD TC6 2.01 validated with tools/evaluate_ladder_xml.ps1. Test results and mutation records are in tracking/s35_review_sample.json. Only the ST/IL submodels have been tested. No GX Works/CODESYS/TIA import/compile or actual PLC testing has been performed.

## Sources (1-based PDF pages read in 10_processed/text)
- `42ccf0ec3a21` pp.97–98: State relays and step transitions; not a tank-mixing formula.
- `42ccf0ec3a21` p.100: Standard timers and the FX3U time base.
- `42ccf0ec3a21` p.102: K preset and scan-time error.
- `42ccf0ec3a21` pp.762–765: Step/condition assignment, S0 initialization, STL, and RET.
- `51d7829ad405` p.7: FX5 supports SFC representation of steps and execution conditions.
- `fed04eaddbee` p.11: GRAPH is available on S7-1500 and unavailable on S7-1200.

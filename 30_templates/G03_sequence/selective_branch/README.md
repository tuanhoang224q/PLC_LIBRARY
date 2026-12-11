# Selective branching and branch merging

`selective_branch` · phase 6.3 · S35 · `core_scan_v1` · `software_checked`

## Use cases

Idle → StartStep 1 s → select A1 2 s → A2 2 s or B1 4 s → Finish 1 s → Idle. RecipeA TRUE selects A, FALSE selects B. Changing Recipe before the StartStep transition takes effect; the branch cannot be changed afterward.

Learning framework, training testbed, and starting point for engineers to replicate. Application logic, preset times, and fault handling are internal designs; this is not a manufacturer-certified machine program.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example | Description |
|---|---|---|---|---|
| StartPB | BOOL | input | X000 | Start pushbutton, rising edge detected using a memory bit |
| StopOK | BOOL | input | X001 | TRUE when the NC stop contact is healthy |
| OverloadOK | BOOL | input | X002 | TRUE when overload protection is healthy; FALSE latches Alarm |
| ResetPB | BOOL | input | X003 | Fault acknowledgment edge; TRUE level also aborts the cycle |
| RecipeA | BOOL | input | X004 | Recipe switch, latched by the branch step when leaving StartStep |
| OutStart | BOOL | output | Y000 | Output command for the corresponding step, not load feedback |
| OutA1 | BOOL | output | Y001 | Output command for the corresponding step, not load feedback |
| OutA2 | BOOL | output | Y002 | Output command for the corresponding step, not load feedback |
| OutB1 | BOOL | output | Y003 | Output command for the corresponding step, not load feedback |
| OutFinish | BOOL | output | Y004 | Output command for the corresponding step, not load feedback |
| Running | BOOL | output | Y005 | Indicator for an active operating step |
| Alarm | BOOL | output | Y006 | Latched fault, not retained across power loss |
| Idle | BOOL | internal | M0 | Waiting/initialization step |
| StartStep | BOOL | internal | M1 | One-hot step bit at end of scan |
| A1 | BOOL | internal | M2 | One-hot step bit at end of scan |
| A2 | BOOL | internal | M3 | One-hot step bit at end of scan |
| B1 | BOOL | internal | M4 | One-hot step bit at end of scan |
| Finish | BOOL | internal | M5 | One-hot step bit at end of scan |
| StartPulse | BOOL | internal | M6 | One-scan rising-edge pulse |
| StartPrev | BOOL | internal | M7 | Stores the pushbutton level from the previous scan |
| ResetPulse | BOOL | internal | M8 | One-scan rising-edge pulse |
| ResetPrev | BOOL | internal | M9 | Stores the pushbutton level from the previous scan |
| Permit | BOOL | internal | M10 | Permission after checking Stop, protection, Alarm, and Reset |
| Abort | BOOL | internal | M11 | Abort the cycle when Permit is FALSE |
| GoStart | BOOL | internal | M12 | Transition bit captured before SET/RST |
| ChooseA | BOOL | internal | M13 | Transition bit captured before SET/RST |
| ChooseB | BOOL | internal | M14 | Transition bit captured before SET/RST |
| GoA2 | BOOL | internal | M15 | Transition bit captured before SET/RST |
| AJoin | BOOL | internal | M16 | Transition bit captured before SET/RST |
| BJoin | BOOL | internal | M17 | Transition bit captured before SET/RST |
| GoIdle | BOOL | internal | M18 | Transition bit captured before SET/RST |
| StartTimer | TON | instance | T0 | TON 1000 ms |
| A1Timer | TON | instance | T1 | TON 2000 ms |
| A2Timer | TON | instance | T2 | TON 2000 ms |
| B1Timer | TON | instance | T3 | TON 4000 ms |
| FinishTimer | TON | instance | T4 | TON 1000 ms |

## Step and transition diagram

All transitions require Permit. Stop, a protection fault, or Reset returns all steps to Idle and turns off the load commands in the same scan. Alarm remains on to indicate the fault; this is an intentional exception for the status indication output.

| Step | Transition condition | Next step |
|---|---|---|
| Idle | `StartPulse` | StartStep |
| StartStep | `(StartTimer.Q AND RecipeA)` | A1 |
| StartStep | `(StartTimer.Q AND NOT RecipeA)` | B1 |
| A1 | `A1Timer.Q` | A2 |
| A2 | `A2Timer.Q` | Finish |
| B1 | `B1Timer.Q` | Finish |
| Finish | `FinishTimer.Q` | Idle |

## Operation by scan

All TON instructions are called before the transition conditions are captured. Then SET the destination step and RST the source step using the same transition bit. Since all conditions are captured beforehand, no cascading transitions through multiple steps occur in one scan. Outputs are evaluated only after all SET/RST operations and Abort handling.

The one-hot invariant applies at the scan/output image boundary: between SET of the next step and RST of the previous step, two step bits are temporarily TRUE. Do not place output instructions or other tasks that read the step bits between these rungs. At Cold start all bits are initially FALSE, and the initialization rung sets Idle in the first scan.

Timer reference point: TON has not started on the step entry scan; the next scan is t=0. StartStep/Finish last 11 intervals of 100 ms from the entry scan to the exit scan; A1/A2 last 21 intervals, and B1 lasts 41 intervals. This is a model delay due to rung order, not a timing guarantee for an actual PLC.

## Rung (Ladder-IR)

| Rung | Action | Condition | Description |
|---|---|---|---|
| r1 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Generate a rising edge from the previous scan memory bit. |
| r2 | NORMAL StartPrev | `StartPB` | Update edge memory, including during stop/fault conditions. |
| r3 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev)` | Generate a rising edge from the previous scan memory bit. |
| r4 | NORMAL ResetPrev | `ResetPB` | Update edge memory, including during stop/fault conditions. |
| r5 | SET Idle | `(NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | Initialize Idle when no step is active. |
| r6 | RESET Alarm | `(ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB)` | Acknowledge the fault when Idle is active and Start is released. |
| r7 | TON StartTimer 1000 ms | `(StartStep AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON StartStep: 1000 ms; always call every scan to reset when IN is FALSE. |
| r8 | TON A1Timer 2000 ms | `(A1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A1: 2000 ms; always call every scan to reset when IN is FALSE. |
| r9 | TON A2Timer 2000 ms | `(A2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A2: 2000 ms; always call every scan to reset when IN is FALSE. |
| r10 | TON B1Timer 4000 ms | `(B1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON B1: 4000 ms; always call every scan to reset when IN is FALSE. |
| r11 | TON FinishTimer 1000 ms | `(Finish AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON Finish: 1000 ms; always call every scan to reset when IN is FALSE. |
| r12 | SET Alarm | `NOT OverloadOK` | Fault takes priority after reset; latches until a valid Reset edge. |
| r13 | NORMAL Permit | `(StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | Permit step transitions and outputs. |
| r14 | NORMAL Abort | `NOT Permit` | Abort the cycle on stop, fault, or Reset. |
| r15 | NORMAL GoStart | `(Permit AND Idle AND StartPulse)` | Capture the Idle -> StartStep condition before writing any step. |
| r16 | NORMAL ChooseA | `(Permit AND StartStep AND (StartTimer.Q AND RecipeA))` | Capture the StartStep -> A1 condition before writing any step. |
| r17 | NORMAL ChooseB | `(Permit AND StartStep AND (StartTimer.Q AND NOT RecipeA))` | Capture the StartStep -> B1 condition before writing any step. |
| r18 | NORMAL GoA2 | `(Permit AND A1 AND A1Timer.Q)` | Capture the A1 -> A2 condition before writing any step. |
| r19 | NORMAL AJoin | `(Permit AND A2 AND A2Timer.Q)` | Capture the A2 -> Finish condition before writing any step. |
| r20 | NORMAL BJoin | `(Permit AND B1 AND B1Timer.Q)` | Capture the B1 -> Finish condition before writing any step. |
| r21 | NORMAL GoIdle | `(Permit AND Finish AND FinishTimer.Q)` | Capture the Finish -> Idle condition before writing any steps. |
| r22 | SET StartStep | `GoStart` | SET the next step StartStep using GoStart. |
| r23 | RESET Idle | `GoStart` | RST the previous step Idle using the same transition bit GoStart. |
| r24 | SET A1 | `ChooseA` | SET the next step A1 using ChooseA. |
| r25 | RESET StartStep | `ChooseA` | RST the previous step StartStep using the same transition bit ChooseA. |
| r26 | SET B1 | `ChooseB` | SET the next step B1 using ChooseB. |
| r27 | RESET StartStep | `ChooseB` | RST the previous step StartStep using the same transition bit ChooseB. |
| r28 | SET A2 | `GoA2` | SET the next step A2 using GoA2. |
| r29 | RESET A1 | `GoA2` | RST the previous step A1 using the same transition bit GoA2. |
| r30 | SET Finish | `AJoin` | SET the next step Finish using AJoin. |
| r31 | RESET A2 | `AJoin` | RST the previous step A2 using the same transition bit AJoin. |
| r32 | SET Finish | `BJoin` | SET the next step Finish using BJoin. |
| r33 | RESET B1 | `BJoin` | RST the previous step B1 using the same transition bit BJoin. |
| r34 | SET Idle | `GoIdle` | SET the next step Idle using GoIdle. |
| r35 | RESET Finish | `GoIdle` | RST the previous step Finish using the same transition bit GoIdle. |
| r36 | RESET StartStep | `Abort` | Stop/protection takes priority and clears the active step. |
| r37 | RESET A1 | `Abort` | Stop/protection takes priority and clears the active step. |
| r38 | RESET A2 | `Abort` | Stop/protection takes priority and clears the active step. |
| r39 | RESET B1 | `Abort` | Stop/protection takes priority and clears the active step. |
| r40 | RESET Finish | `Abort` | Stop/protection takes priority and clears the active step. |
| r41 | SET Idle | `Abort` | Stop/protection returns the sequence to Idle in the same scan. |
| r42 | NORMAL OutStart | `(Permit AND StartStep AND NOT Idle AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | StartStep command; interlock all remaining steps, after all step transitions. |
| r43 | NORMAL OutA1 | `(Permit AND A1 AND NOT Idle AND NOT StartStep AND NOT A2 AND NOT B1 AND NOT Finish)` | A1 command; interlock all remaining steps, after all step transitions. |
| r44 | NORMAL OutA2 | `(Permit AND A2 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT B1 AND NOT Finish)` | A2 command; interlock all remaining steps, after all step transitions. |
| r45 | NORMAL OutB1 | `(Permit AND B1 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT Finish)` | B1 command; interlock all remaining steps, after all step transitions. |
| r46 | NORMAL OutFinish | `(Permit AND Finish AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1)` | Finish command; interlock all remaining steps, after all step transitions. |
| r47 | NORMAL Running | `(Permit AND (StartStep OR A1 OR A2 OR B1 OR Finish))` | Indicator showing that a working step is active. |

## Wiring, safety, and limitations

- Internal application design for training and demonstration rigs; software_checked, not yet tested in an IDE/on a real PLC.
- Cold start is non-retentive. Start TRUE at power-up is treated as a rising edge. Alarm is not retained through power loss.
- StopOK/OverloadOK are TRUE when healthy. Stop, a fault, or Reset returns the sequence to Idle; holding Start does not cause an automatic restart.
- Reset clears Alarm only on a rising edge when the sequence is already Idle at the start of the scan, protection is healthy, and Start is released; then release Reset and press Start again.
- Capture all transitions before SET/RST: at most one transition per scan. One-hot is checked at the end of the scan; SETting the next step and then RSTing the previous step creates a temporary internal bit overlap between the two rungs, before outputs are updated.
- Timer execution precedes transitions, so timing begins in the scan after step entry. Q becomes TRUE after P/100+1 calls with TRUE, with a model scan of 100 ms.
- E-Stop is an independent hardwired safety circuit. Outputs are interlocked using the other step bits; mutually exclusive loads require hardwired interlocking and adequate mechanical release time.
- Start 1 s; A1/A2 2 s per step; B1 4 s; Finish 1 s. Recipe is read only at the transition out of StartStep. There is no sensor-wait step, so no watchdog timer is added; OverloadOK generates a latched Alarm.

The NC contacts of the other steps provide logic interlocking for each output. There is no dead time between consecutive commands: if adapted for a dual-coil valve or reversing operation, add an intermediate step and verify the actual release time. Maintain independent electrical/mechanical interlocking. E-Stop must use a hardwired safety circuit; StopOK is only a normal control command.

Reset during the cycle aborts the step without an automatic restart. Holding Reset before a fault occurs does not automatically acknowledge the fault: release and press it again in Idle. OverloadOK FALSE sets Alarm even in Idle; after recovery, Reset and a new Start are still required.

## Mapping to actual SFC/STL

| Platform | Corresponding implementation |
|---|---|
| FX3U STL/RET | Assign Idle to S0 and working steps to S20 onward; initialize S0 using the project initialization circuit. Use STL Sx for the step body, conditions, and SET of the next step; terminate the region with RET. For jumps/loops back to a previous step, follow the OUT state rules in the manual p.791, and do not mechanically replace all SET/RST M with SET/RST S. |
| FX5 SFC | Create the initial step Idle, actions for outputs, and transitions according to the table; use a selective branch with RecipeA/NOT RecipeA and merge the two paths into Finish. FX5 supports SFC according to 51d7829ad405 p.7. |
| S7-1500 GRAPH | Build the initial step, actions, transitions, and selective branch in GRAPH. Language support is confirmed in fed04eaddbee p.11; the monitoring/fault/reset configuration must be tested for the TIA version. |
| CODESYS SFC | Proposed mapping: initial step Idle, non-retentive action for load commands, alternative branch with RecipeA and NOT RecipeA, and two paths merging before Finish. This section provides design guidance; syntax/import and execution order in the target CODESYS runtime have not been verified. |

Use native SFC when the sequence has many steps, requires visual monitoring, or requires maintenance of transition/action logic. When converting, recheck action/transition order, multiple transitions in one scan, timer reset, step retention, and fault recovery. The current FX3U file uses M with SET/RST and contains no STL/RET; the PLCopen file is LD, not SFC. A selective branch runs only one path; do not substitute a parallel split/join.

## Files and regeneration

`program.ladder.json` is the source of truth. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the exporter. `testcases.json` contains independent scenarios.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py export 30_templates/G03_sequence/selective_branch/program.ladder.json --out 30_templates/G03_sequence/selective_branch
python tools/ladder_ir.py validate 30_templates/G03_sequence/selective_branch/program.ladder.json
python tools/evaluate_templates.py --group G03_sequence --only selective_branch --no-report
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\selective_branch -Expected 1 -ReportPath tracking\template_xml_validation_one.json
```

## Testing

19 cases, 604 scans per model, 40 invariants checked every scan; ST/IL are compared for all variables. Schema/semantics, stable export, XML links, and XSD are checked separately. 3/3 mutations are detected: timer 100 ms early, removal of StopOK from Permit, removal of RST for the source step. Do not use mutations that remove redundant interlocking as evidence of strong tests.

- Branch A: change Recipe before/after selection; all timer boundaries; restart
- Branch B: change Recipe before/after selection; all timer boundaries; restart
- StopOK at StartStep; hold Start through recovery, then initiate a new start
- OverloadOK at StartStep; hold Start through recovery, then initiate a new start
- ResetPB at StartStep; hold Start through recovery, then initiate a new start
- StopOK at A1; hold Start through recovery, then initiate a new start
- OverloadOK at A1; hold Start through recovery, then initiate a new start
- ResetPB at A1; hold Start through recovery, then initiate a new start
- StopOK at A2; hold Start through recovery, then initiate a new start
- OverloadOK at A2; hold Start through recovery, then initiate a new start
- ResetPB at A2; hold Start through recovery, then initiate a new start
- StopOK at B1; hold Start through recovery, then initiate a new start
- OverloadOK at B1; hold Start through recovery, then initiate a new start
- ResetPB at B1; hold Start through recovery, then initiate a new start
- StopOK at Finish; hold Start through recovery, then initiate a new start
- OverloadOK at Finish; hold Start through recovery, then initiate a new start
- ResetPB at Finish; hold Start through recovery, then initiate a new start
- Stop overrides Start; no automatic restart upon recovery
- Protection fault; holding Reset through recovery does not clear the fault; simultaneous Start and Reset are blocked

Not yet imported/compiled in GX Works, TIA Portal, or CODESYS or run on an actual PLC. Do not raise the status above software_checked.

## Sources

Read the following pages in `10_processed/text/<group>/<doc_id>.md` marked with `<!-- page: n -->`; all page numbers are PDF 1-based. Did not read library.db.
- `42ccf0ec3a21` p.97: State relay S, STL and SFC.
- `42ccf0ec3a21` p.100: Standard timer and FX3U time bases.
- `42ccf0ec3a21` p.102: Preset K and timer error due to scan timing.
- `42ccf0ec3a21` pp.216–217: SET/RST latch and clear bits in execution order.
- `42ccf0ec3a21` p.762: Assignment of initial steps S0-S9, subsequent steps and transition conditions.
- `42ccf0ec3a21` p.766: Interlocks within the program and external to the PLC; timers in adjacent steps.
- `42ccf0ec3a21` pp.773–774: Selective branch and selective recombination differ from parallel branches.
- `42ccf0ec3a21` pp.790–791: STL/RET, state transitions and OUT for jump/repeat.
- `51d7829ad405` p.7: FX5 supports SFC with steps and execution conditions.
- `fed04eaddbee` p.11: GRAPH is supported on S7-1500, but not on S7-1200.

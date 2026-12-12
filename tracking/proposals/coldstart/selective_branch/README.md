# Selective branching and branch recombination

`selective_branch` · GĐ 6.3 · S35 · `core_scan_v1` · `software_checked`

## Use case

Idle → StartStep 1 s → select A1 2 s → A2 2 s or B1 4 s → Finish 1 s → Idle. RecipeA TRUE selects A, FALSE selects B. Changing Recipe before the StartStep transition takes effect. The branch cannot be changed afterward.

An educational framework, bench setup, and starting point for engineers to adapt. The application logic, preset times, and fault handling are internal designs, not a vendor-certified machine program.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example | Meaning |
|---|---|---|---|---|
| StartPB | BOOL | input | X000 | Start button, rising edge detected by a memory bit |
| StopOK | BOOL | input | X001 | TRUE when the NC stop contact is healthy |
| OverloadOK | BOOL | input | X002 | TRUE when overload protection is healthy; FALSE latches Alarm |
| ResetPB | BOOL | input | X003 | Rising edge acknowledges the fault; TRUE level also aborts the cycle |
| RecipeA | BOOL | input | X004 | Recipe selector, latched by the branch step when leaving StartStep |
| OutStart | BOOL | output | Y000 | Output command for the corresponding step, not load feedback |
| OutA1 | BOOL | output | Y001 | Output command for the corresponding step, not load feedback |
| OutA2 | BOOL | output | Y002 | Output command for the corresponding step, not load feedback |
| OutB1 | BOOL | output | Y003 | Output command for the corresponding step, not load feedback |
| OutFinish | BOOL | output | Y004 | Output command for the corresponding step, not load feedback |
| Running | BOOL | output | Y005 | Indicator that a work step is active |
| Alarm | BOOL | output | Y006 | Latched fault, not retained through power loss |
| Idle | BOOL | internal | M0 | Idle/initialization step |
| StartStep | BOOL | internal | M1 | One-hot step bit at the end of the scan |
| A1 | BOOL | internal | M2 | One-hot step bit at the end of the scan |
| A2 | BOOL | internal | M3 | One-hot step bit at the end of the scan |
| B1 | BOOL | internal | M4 | One-hot step bit at the end of the scan |
| Finish | BOOL | internal | M5 | One-hot step bit at the end of the scan |
| StartPulse | BOOL | internal | M6 | One-scan rising-edge pulse |
| StartPrev | BOOL | internal | M7 | Stores the button state from the previous scan |
| ResetPulse | BOOL | internal | M8 | One-scan rising-edge pulse |
| ResetPrev | BOOL | internal | M9 | Stores the button state from the previous scan |
| Permit | BOOL | internal | M10 | Permission after checking Stop, protection, Alarm, and Reset |
| Abort | BOOL | internal | M11 | Aborts the cycle when Permit is false |
| GoStart | BOOL | internal | M12 | Transition bit captured before SET/RST |
| ChooseA | BOOL | internal | M13 | Transition bit captured before SET/RST |
| ChooseB | BOOL | internal | M14 | Transition bit captured before SET/RST |
| GoA2 | BOOL | internal | M15 | Transition bit captured before SET/RST |
| AJoin | BOOL | internal | M16 | Transition bit captured before SET/RST |
| BJoin | BOOL | internal | M17 | Transition bit captured before SET/RST |
| GoIdle | BOOL | internal | M18 | Transition bit captured before SET/RST |
| Initialized | BOOL | internal | M19 | TRUE after the first scan, non-retentive |
| StartTimer | TON | instance | T0 | TON 1000 ms |
| A1Timer | TON | instance | T1 | TON 2000 ms |
| A2Timer | TON | instance | T2 | TON 2000 ms |
| B1Timer | TON | instance | T3 | TON 4000 ms |
| FinishTimer | TON | instance | T4 | TON 1000 ms |

## Step and transition diagram

Every transition requires Permit. Stop, a protection fault, or Reset returns all steps to Idle and turns off load commands in the same scan. Alarm remains on to indicate the fault. This is an intentional exception for the status output.

| Step | Transition condition | Next step |
|---|---|---|
| Idle | `StartPulse` | StartStep |
| StartStep | `(StartTimer.Q AND RecipeA)` | A1 |
| StartStep | `(StartTimer.Q AND NOT RecipeA)` | B1 |
| A1 | `A1Timer.Q` | A2 |
| A2 | `A2Timer.Q` | Finish |
| B1 | `B1Timer.Q` | Finish |
| Finish | `FinishTimer.Q` | Idle |

## Scan operation

All TONs are called before transition conditions are captured. The destination step is then SET and the source step RST using the same transition bit. Because all conditions are captured first, there are no cascading transitions across multiple steps in one scan. Outputs are calculated only after all SET/RST operations and Abort handling.

The one-hot invariant applies at the scan boundary/output image. Between SET of the next step and RST of the previous step, two step bits are temporarily TRUE. Do not place output commands or other tasks that read step bits between these rungs. At cold start, all bits are initially FALSE and the initialization rung sets Idle in the first scan. Initialized is SET only in the final rung. If StartPB is held TRUE in the first scan, no StartPulse is generated, while StartPrev is still sampled.

Timer timing: the TON does not start in the scan that enters a step. The next scan is t=0. StartStep/Finish last 11 intervals of 100 ms from the scan entering the step to the scan leaving it. A1/A2 last 21 intervals and B1 lasts 41 intervals. This is model latency caused by rung order, not a real-PLC timing guarantee.

## Rungs (Ladder-IR)

| Rung | Action | Condition | Description |
|---|---|---|---|
| r1 | NORMAL StartPulse | `(Initialized AND StartPB AND NOT StartPrev)` | Blocks a Start edge in the first scan. |
| r2 | NORMAL StartPrev | `StartPB` | Updates edge memory, including during stop/fault conditions. |
| r3 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev)` | Generates a rising edge from the previous-scan memory bit. |
| r4 | NORMAL ResetPrev | `ResetPB` | Updates edge memory, including during stop/fault conditions. |
| r5 | SET Idle | `(NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | Initializes Idle when no step is active. |
| r6 | RESET Alarm | `(ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB)` | Acknowledges the fault when Idle and Start is released. |
| r7 | TON StartTimer 1000 ms | `(StartStep AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON StartStep: 1000 ms; called every scan to reset when IN is FALSE. |
| r8 | TON A1Timer 2000 ms | `(A1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A1: 2000 ms; called every scan to reset when IN is FALSE. |
| r9 | TON A2Timer 2000 ms | `(A2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A2: 2000 ms; called every scan to reset when IN is FALSE. |
| r10 | TON B1Timer 4000 ms | `(B1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON B1: 4000 ms; called every scan to reset when IN is FALSE. |
| r11 | TON FinishTimer 1000 ms | `(Finish AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON Finish: 1000 ms; called every scan to reset when IN is FALSE. |
| r12 | SET Alarm | `NOT OverloadOK` | Fault takes priority after reset and remains latched until a valid Reset edge. |
| r13 | NORMAL Permit | `(StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | Permits step transitions and outputs. |
| r14 | NORMAL Abort | `NOT Permit` | Aborts the cycle on stop, fault, or Reset. |
| r15 | NORMAL GoStart | `(Permit AND Idle AND StartPulse)` | Captures the Idle -> StartStep condition before writing any step. |
| r16 | NORMAL ChooseA | `(Permit AND StartStep AND (StartTimer.Q AND RecipeA))` | Captures the StartStep -> A1 condition before writing any step. |
| r17 | NORMAL ChooseB | `(Permit AND StartStep AND (StartTimer.Q AND NOT RecipeA))` | Captures the StartStep -> B1 condition before writing any step. |
| r18 | NORMAL GoA2 | `(Permit AND A1 AND A1Timer.Q)` | Captures the A1 -> A2 condition before writing any step. |
| r19 | NORMAL AJoin | `(Permit AND A2 AND A2Timer.Q)` | Captures the A2 -> Finish condition before writing any step. |
| r20 | NORMAL BJoin | `(Permit AND B1 AND B1Timer.Q)` | Captures the B1 -> Finish condition before writing any step. |
| r21 | NORMAL GoIdle | `(Permit AND Finish AND FinishTimer.Q)` | Captures the Finish -> Idle condition before writing any step. |
| r22 | SET StartStep | `GoStart` | SETs the step after StartStep using GoStart. |
| r23 | RESET Idle | `GoStart` | RSTs the previous step Idle using the same GoStart transition bit. |
| r24 | SET A1 | `ChooseA` | SETs the step after A1 using ChooseA. |
| r25 | RESET StartStep | `ChooseA` | RSTs the previous step StartStep using the same ChooseA transition bit. |
| r26 | SET B1 | `ChooseB` | SETs the step after B1 using ChooseB. |
| r27 | RESET StartStep | `ChooseB` | RSTs the previous step StartStep using the same ChooseB transition bit. |
| r28 | SET A2 | `GoA2` | SETs the step after A2 using GoA2. |
| r29 | RESET A1 | `GoA2` | RSTs the previous step A1 using the same GoA2 transition bit. |
| r30 | SET Finish | `AJoin` | SETs the step after Finish using AJoin. |
| r31 | RESET A2 | `AJoin` | RSTs the previous step A2 using the same AJoin transition bit. |
| r32 | SET Finish | `BJoin` | SETs the step after Finish using BJoin. |
| r33 | RESET B1 | `BJoin` | RSTs the previous step B1 using the same BJoin transition bit. |
| r34 | SET Idle | `GoIdle` | SETs the step after Idle using GoIdle. |
| r35 | RESET Finish | `GoIdle` | RSTs the previous step Finish using the same GoIdle transition bit. |
| r36 | RESET StartStep | `Abort` | Stop/protection has priority and clears the active step. |
| r37 | RESET A1 | `Abort` | Stop/protection has priority and clears the active step. |
| r38 | RESET A2 | `Abort` | Stop/protection has priority and clears the active step. |
| r39 | RESET B1 | `Abort` | Stop/protection has priority and clears the active step. |
| r40 | RESET Finish | `Abort` | Stop/protection has priority and clears the active step. |
| r41 | SET Idle | `Abort` | Stop/protection returns the sequence to Idle in the same scan. |
| r42 | NORMAL OutStart | `(Permit AND StartStep AND NOT Idle AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | StartStep command; interlocks all other steps, after all step transitions. |
| r43 | NORMAL OutA1 | `(Permit AND A1 AND NOT Idle AND NOT StartStep AND NOT A2 AND NOT B1 AND NOT Finish)` | A1 command; interlocks all other steps, after all step transitions. |
| r44 | NORMAL OutA2 | `(Permit AND A2 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT B1 AND NOT Finish)` | A2 command; interlocks all other steps, after all step transitions. |
| r45 | NORMAL OutB1 | `(Permit AND B1 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT Finish)` | B1 command; interlocks all other steps, after all step transitions. |
| r46 | NORMAL OutFinish | `(Permit AND Finish AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1)` | Finish command; interlocks all other steps, after all step transitions. |
| r47 | NORMAL Running | `(Permit AND (StartStep OR A1 OR A2 OR B1 OR Finish))` | Indicator that a work step is active. |
| r48 | SET Initialized | `NOT Initialized` | Marks the end of the initialization scan. |

## Wiring, safety, and limitations

- Internal application design for learning and a bench setup; software_checked, not tested in a real IDE/PLC.
- Cold start is non-retentive. Start TRUE during the first scan is ignored; release and press it again to start. Alarm is not retained through a power loss.
- StopOK/OverloadOK are TRUE when healthy. Stop, a fault, or Reset returns the sequence to Idle; holding Start does not restart it automatically.
- Reset clears Alarm only on a rising edge when the scan begins in Idle, protection is healthy, and Start is released; then release Reset and press Start again.
- Capture all transitions before SET/RST. At most one transition occurs per scan. Check one-hot at the end of the scan; SETting the next step and then RSTing the previous step temporarily overlaps internal bits between the two rungs, before the output image is updated.
- Timers execute before transitions, so they start in the scan after entering a step. Q becomes TRUE after P/100+1 TRUE calls, with a 100 ms model scan.
- E-Stop is an independent hardwired safety circuit. Outputs are interlocked by the other step bits; mutually exclusive loads require hardwired interlocking and an appropriate mechanical release time.
- Start 1 s; A1/A2 2 s per step; B1 4 s; Finish 1 s. Recipe is read only when transitioning out of StartStep. There is no sensor-wait step, so no watchdog timer is added; OverloadOK latches Alarm.

The NC contacts of the other steps provide logical interlocking for each output. There is no dead time between consecutive commands. If adapting this for a double-solenoid valve or reversing drive, add an intermediate step and verify the actual release time. Keep electrical/mechanical interlocking independent. E-Stop must use a hardwired safety circuit; StopOK is an ordinary control command.

Reset during a cycle cancels the step but does not restart the sequence. Holding Reset before a fault occurs does not acknowledge the fault automatically. Release it, then press it again while in Idle. OverloadOK FALSE sets Alarm even in Idle; after recovery, a new Reset followed by Start is still required.

## Mapping to actual SFC/STL implementations

| Platform | Corresponding implementation |
|---|---|
| FX3U STL/RET | Assign Idle to S0 and work steps to S20 onward; initialize S0 using the project's initialization circuit. Use STL Sx for the step body, conditions, and next-step SET; end the region with RET. For jumps/repeats to a previous step, use the manual's OUT state rule on page 791. Do not mechanically replace every SET/RST M with SET/RST S. |
| FX5 SFC | Create the Idle initial step, output actions, and transitions according to the table; use RecipeA/NOT RecipeA for the selective branch and merge both paths into Finish. FX5 supports SFC according to 51d7829ad405 page 7. |
| S7-1500 GRAPH | Build the initial step, actions, transitions, and selective branch in GRAPH. Language support is confirmed in fed04eaddbee page 11; monitoring/fault/reset configuration must be tested against the TIA version. |
| CODESYS SFC | Proposed mapping: Idle initial step, non-retentive actions for load commands, an alternative branch using RecipeA and NOT RecipeA, and two paths merging before Finish. This section is design guidance. The syntax/import and execution order of the target CODESYS runtime have not been verified. |

Use native SFC when the sequence has many steps or requires visual monitoring or transition/action maintenance. During conversion, recheck action/transition order, multiple transitions in one scan, timer reset, step retention, and fault recovery. The current FX3U file uses M with SET/RST and does not contain STL/RET; the PLCopen file is LD, not SFC. A selective branch has only one active path; do not replace it with a parallel split/join.

## Files and regeneration

`program.ladder.json` is the canonical source. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated only by the exporter. `testcases.json` is an independent test scenario set.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py export tracking/proposals/coldstart/selective_branch/program.ladder.json --out tracking/proposals/coldstart/selective_branch
python tools/ladder_ir.py validate tracking/proposals/coldstart/selective_branch/program.ladder.json
python tools/plc_validate.py tracking/proposals/coldstart/selective_branch/program.ladder.json --testcases tracking/proposals/coldstart/selective_branch/testcases.json
```

## Testing

19 cases, 604 scans per model, and 40 invariants checked on every scan; every variable is cross-checked against ST/IL. Schema/semantics, stable export, XML links, and XSD are checked separately. All 3/3 mutations were caught: timer 100 ms too early, StopOK removed from Permit, and source-step RST removed. Do not use a mutation that removes redundant interlocking as evidence of strong test coverage.

- Branch A: change Recipe before/after selection; test every timer boundary; restart
- Branch B: change Recipe before/after selection; test every timer boundary; restart
- StopOK at StartStep; hold Start through recovery, then perform a new start
- OverloadOK at StartStep; hold Start through recovery, then perform a new start
- ResetPB at StartStep; hold Start through recovery, then perform a new start
- StopOK at A1; hold Start through recovery, then perform a new start
- OverloadOK at A1; hold Start through recovery, then perform a new start
- ResetPB at A1; hold Start through recovery, then perform a new start
- StopOK at A2; hold Start through recovery, then perform a new start
- OverloadOK at A2; hold Start through recovery, then perform a new start
- ResetPB at A2; hold Start through recovery, then perform a new start
- StopOK at B1; hold Start through recovery, then perform a new start
- OverloadOK at B1; hold Start through recovery, then perform a new start
- ResetPB at B1; hold Start through recovery, then perform a new start
- StopOK at Finish; hold Start through recovery, then perform a new start
- OverloadOK at Finish; hold Start through recovery, then perform a new start
- ResetPB at Finish; hold Start through recovery, then perform a new start
- Stop takes priority over Start; no automatic restart after recovery
- Protection fault; Reset held through recovery does not clear it; Start while Reset is held is blocked

Not yet imported/compiled in GX Works, TIA Portal, or CODESYS, and not run on a physical PLC. Do not raise the status above software_checked.

## Sources

The following pages were read in `10_processed/text/<group>/<doc_id>.md` with `<!-- page: n -->` markers; all page numbers are 1-based PDF pages. library.db was not read.
- `42ccf0ec3a21` p.97: State relay S, STL, and SFC.
- `42ccf0ec3a21` p.100: Standard timers and the FX3U time base.
- `42ccf0ec3a21` p.102: K presets and timer scan-related error.
- `42ccf0ec3a21` pp.216–217: SET/RST bit retention and clearing according to execution order.
- `42ccf0ec3a21` p.762: Assigning initial steps S0-S9, subsequent steps, and transition conditions.
- `42ccf0ec3a21` p.766: Interlocking inside and outside the PLC program; timers in adjacent steps.
- `42ccf0ec3a21` pp.773–774: How selective branching and selective recombination differ from parallel branching.
- `42ccf0ec3a21` pp.790–791: STL/RET, state transitions, and OUT for jump/repeat.
- `51d7829ad405` p.7: FX5 SFC support for steps and execution conditions.
- `fed04eaddbee` p.11: GRAPH is supported on S7-1500, not S7-1200.

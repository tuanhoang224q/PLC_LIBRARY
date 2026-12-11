# Four-step sequential state machine

`step_sequence` · phase 6.3 · S35 · `core_scan_v1` · `software_checked`

## Use cases

Idle → S1 (Done1) → S2 (3 s) → S3 (Done3) → S4 (2 s). CycleMode TRUE returns to S1; FALSE returns to Idle. S1/S3 have separate 10 s timeouts, setting a latched Alarm.

Learning framework, training testbed, and starting point for engineers to replicate. Application logic, preset times, and fault handling are internal designs; this is not a manufacturer-certified machine program.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example | Description |
|---|---|---|---|---|
| StartPB | BOOL | input | X000 | Start pushbutton, rising edge detected using a memory bit |
| StopOK | BOOL | input | X001 | TRUE when the NC stop contact is healthy |
| OverloadOK | BOOL | input | X002 | TRUE when overload protection is healthy; FALSE latches Alarm |
| ResetPB | BOOL | input | X003 | Fault acknowledgment edge; TRUE level also aborts the cycle |
| CycleMode | BOOL | input | X004 | TRUE for continuous operation, FALSE for a single cycle; read at the end of S4 |
| Done1 | BOOL | input | X005 | S1 completion level |
| Done3 | BOOL | input | X006 | S3 completion level |
| Out1 | BOOL | output | Y000 | Output command for the corresponding step, not load feedback |
| Out2 | BOOL | output | Y001 | Output command for the corresponding step, not load feedback |
| Out3 | BOOL | output | Y002 | Output command for the corresponding step, not load feedback |
| Out4 | BOOL | output | Y003 | Output command for the corresponding step, not load feedback |
| Running | BOOL | output | Y004 | Indicator for an active operating step |
| Alarm | BOOL | output | Y005 | Latched fault, not retained through power loss |
| Idle | BOOL | internal | M0 | Waiting/initialization step |
| S1 | BOOL | internal | M1 | One-hot step bit at the end of the scan |
| S2 | BOOL | internal | M2 | One-hot step bit at the end of the scan |
| S3 | BOOL | internal | M3 | One-hot step bit at the end of the scan |
| S4 | BOOL | internal | M4 | One-hot step bit at the end of the scan |
| StartPulse | BOOL | internal | M5 | One-scan rising-edge pulse |
| StartPrev | BOOL | internal | M6 | Stores the button level from the previous scan |
| ResetPulse | BOOL | internal | M7 | One-scan rising-edge pulse |
| ResetPrev | BOOL | internal | M8 | Stores the button level from the previous scan |
| Permit | BOOL | internal | M9 | Permission after checking Stop, protection, Alarm and Reset |
| Abort | BOOL | internal | M10 | Abort the cycle when Permit is false |
| GoStart | BOOL | internal | M11 | Transition bit captured before SET/RST |
| Go12 | BOOL | internal | M12 | Transition bit captured before SET/RST |
| Go23 | BOOL | internal | M13 | Transition bit captured before SET/RST |
| Go34 | BOOL | internal | M14 | Transition bit captured before SET/RST |
| Go41 | BOOL | internal | M15 | Transition bit captured before SET/RST |
| Go40 | BOOL | internal | M16 | Transition bit captured before SET/RST |
| S2Timer | TON | instance | T0 | TON 3000 ms |
| S4Timer | TON | instance | T1 | TON 2000 ms |
| Wait1Timeout | TON | instance | T2 | TON 10000 ms |
| Wait3Timeout | TON | instance | T3 | TON 10000 ms |

## Step and transition diagram

All transitions require Permit. Stop, a protection fault, or Reset returns all steps to Idle and turns off the load commands in the same scan. Alarm remains on to indicate the fault; this is an intentional exception for the status indication output.

| Step | Transition condition | Next step |
|---|---|---|
| Idle | `StartPulse` | S1 |
| S1 | `Done1` | S2 |
| S2 | `S2Timer.Q` | S3 |
| S3 | `Done3` | S4 |
| S4 | `(S4Timer.Q AND CycleMode)` | S1 |
| S4 | `(S4Timer.Q AND NOT CycleMode)` | Idle |

## Operation by scan

All TON instructions are called before the transition conditions are captured. Then SET the destination step and RST the source step using the same transition bit. Since all conditions are captured beforehand, no cascading transitions through multiple steps occur in one scan. Outputs are evaluated only after all SET/RST operations and Abort handling.

The one-hot invariant applies at the scan/output image boundary: between SET of the next step and RST of the previous step, two step bits are temporarily TRUE. Do not place output instructions or other tasks that read the step bits between these rungs. At Cold start all bits are initially FALSE, and the initialization rung sets Idle in the first scan.

Timer reference: TON does not start on the step entry scan; the next scan is t=0. Therefore, the interval from the S2 entry scan to the S2 exit scan is 31 periods of 100 ms with a preset of 3 s; S4 takes 21 periods. This is a model delay due to rung order, not a timing guarantee for an actual PLC. The 10 s Timeout is reached on TRUE call number 101, i.e. 10,1 s after the step entry scan.

## Rung (Ladder-IR)

| Rung | Action | Condition | Description |
|---|---|---|---|
| r1 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Generate a rising edge from the previous scan memory bit. |
| r2 | NORMAL StartPrev | `StartPB` | Update edge memory, including during stop/fault conditions. |
| r3 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev)` | Generate a rising edge from the previous scan memory bit. |
| r4 | NORMAL ResetPrev | `ResetPB` | Update edge memory, including during stop/fault conditions. |
| r5 | SET Idle | `(NOT Idle AND NOT S1 AND NOT S2 AND NOT S3 AND NOT S4)` | Initialize Idle when no step is active. |
| r6 | RESET Alarm | `(ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB)` | Acknowledge the fault when Idle is active and Start is released. |
| r7 | TON S2Timer 3000 ms | `(S2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S2: 3000 ms; always call every scan to reset when IN is FALSE. |
| r8 | TON S4Timer 2000 ms | `(S4 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S4: 2000 ms; always call every scan to reset when IN is FALSE. |
| r9 | TON Wait1Timeout 10000 ms | `(S1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S1: 10000 ms; always call every scan to reset when IN is FALSE. |
| r10 | TON Wait3Timeout 10000 ms | `(S3 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S3: 10000 ms; always call every scan to reset when IN is FALSE. |
| r11 | SET Alarm | `(NOT OverloadOK OR Wait1Timeout.Q OR Wait3Timeout.Q)` | Fault takes priority after reset; remains latched until a valid Reset edge. |
| r12 | NORMAL Permit | `(StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | Permit step transitions and outputs. |
| r13 | NORMAL Abort | `NOT Permit` | Abort the cycle on stop, fault or Reset. |
| r14 | NORMAL GoStart | `(Permit AND Idle AND StartPulse)` | Capture the Idle -> S1 condition before writing to any step. |
| r15 | NORMAL Go12 | `(Permit AND S1 AND Done1)` | Capture the S1 -> S2 condition before writing to any step. |
| r16 | NORMAL Go23 | `(Permit AND S2 AND S2Timer.Q)` | Capture the S2 -> S3 condition before writing to any step. |
| r17 | NORMAL Go34 | `(Permit AND S3 AND Done3)` | Capture the S3 -> S4 condition before writing to any step. |
| r18 | NORMAL Go41 | `(Permit AND S4 AND (S4Timer.Q AND CycleMode))` | Capture the S4 -> S1 condition before writing to any step. |
| r19 | NORMAL Go40 | `(Permit AND S4 AND (S4Timer.Q AND NOT CycleMode))` | Capture the S4 -> Idle condition before writing to any step. |
| r20 | SET S1 | `GoStart` | SET the next step S1 using GoStart. |
| r21 | RESET Idle | `GoStart` | RST the previous step Idle using the same transition bit GoStart. |
| r22 | SET S2 | `Go12` | SET next step S2 using Go12. |
| r23 | RESET S1 | `Go12` | RST previous step S1 using the same transition bit Go12. |
| r24 | SET S3 | `Go23` | SET next step S3 using Go23. |
| r25 | RESET S2 | `Go23` | RST previous step S2 using the same transition bit Go23. |
| r26 | SET S4 | `Go34` | SET next step S4 using Go34. |
| r27 | RESET S3 | `Go34` | RST previous step S3 using the same transition bit Go34. |
| r28 | SET S1 | `Go41` | SET next step S1 using Go41. |
| r29 | RESET S4 | `Go41` | RST previous step S4 using the same transition bit Go41. |
| r30 | SET Idle | `Go40` | SET next step Idle using Go40. |
| r31 | RESET S4 | `Go40` | RST previous step S4 using the same transition bit Go40. |
| r32 | RESET S1 | `Abort` | Stop/protection takes priority, clearing the active step. |
| r33 | RESET S2 | `Abort` | Stop/protection takes priority, clearing the active step. |
| r34 | RESET S3 | `Abort` | Stop/protection takes priority, clearing the active step. |
| r35 | RESET S4 | `Abort` | Stop/protection takes priority, clearing the active step. |
| r36 | SET Idle | `Abort` | Stop/protection returns to Idle in the same scan. |
| r37 | NORMAL Out1 | `(Permit AND S1 AND NOT Idle AND NOT S2 AND NOT S3 AND NOT S4)` | S1 command; interlock with all other steps, after all step transitions. |
| r38 | NORMAL Out2 | `(Permit AND S2 AND NOT Idle AND NOT S1 AND NOT S3 AND NOT S4)` | S2 command; interlock with all other steps, after all step transitions. |
| r39 | NORMAL Out3 | `(Permit AND S3 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S4)` | S3 command; interlock with all other steps, after all step transitions. |
| r40 | NORMAL Out4 | `(Permit AND S4 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S3)` | S4 command; interlock with all other steps, after all step transitions. |
| r41 | NORMAL Running | `(Permit AND (S1 OR S2 OR S3 OR S4))` | Indicator showing that a working step is active. |

## Wiring, safety, and limitations

- Internal application design for training and demonstration rigs; software_checked, not yet tested in an IDE/on a real PLC.
- Cold start is non-retentive. Start TRUE at power-up is treated as a rising edge. Alarm is not retained through power loss.
- StopOK/OverloadOK are TRUE when healthy. Stop, a fault, or Reset returns the sequence to Idle; holding Start does not cause an automatic restart.
- Reset clears Alarm only on a rising edge when the sequence is already Idle at the start of the scan, protection is healthy, and Start is released; then release Reset and press Start again.
- Capture all transitions before SET/RST: at most one transition per scan. One-hot is checked at the end of the scan; SETting the next step and then RSTing the previous step creates a temporary internal bit overlap between the two rungs, before outputs are updated.
- Timer execution precedes transitions, so timing begins in the scan after step entry. Q becomes TRUE after P/100+1 calls with TRUE, with a model scan of 100 ms.
- E-Stop is an independent hardwired safety circuit. Outputs are interlocked using the other step bits; mutually exclusive loads require hardwired interlocking and adequate mechanical release time.
- Done1/Done3 are level-triggered, not edge-triggered; a sensor stuck TRUE will cause a transition on the next scan after entering the step. Timeout takes precedence over Done at the same 10 s boundary. CycleMode is read at the end of S4.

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
python tools/ladder_ir.py export 30_templates/G03_sequence/step_sequence/program.ladder.json --out 30_templates/G03_sequence/step_sequence
python tools/ladder_ir.py validate 30_templates/G03_sequence/step_sequence/program.ladder.json
python tools/evaluate_templates.py --group G03_sequence --only step_sequence --no-report
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\step_sequence -Expected 1 -ReportPath tracking\template_xml_validation_one.json
```

## Testing

23 cases, 1251 scans per model, 28 invariants checked on every scan; ST/IL cross-checks all variables. Schema/semantics, export stability, XML links and XSD are checked separately. 3/3 mutations detected: timer 100 ms early, removing StopOK from Permit, and omitting RST of the source step. Removing redundant interlocks is not used as mutation evidence of test strength.

- Single cycle; holding Start does not automatically repeat the cycle
- Continuous cycle then switch to a single cycle
- Timeout S1; Done at boundary=False; reset and rerun
- Timeout S1; Done at boundary=True; reset and rerun
- Done S1 one scan before timeout
- Timeout S3; Done at boundary=False; reset and rerun
- Timeout S3; Done at boundary=True; reset and rerun
- Done S3 one scan before timeout
- Sensors TRUE from the start do not skip multiple steps in one scan
- StopOK at S1; hold Start through recovery, then initiate a new start
- OverloadOK at S1; hold Start through recovery, then initiate a new start
- ResetPB at S1; hold Start through recovery, then initiate a new start
- StopOK at S2; hold Start through recovery, then initiate a new start
- OverloadOK at S2; hold Start through recovery, then initiate a new start
- ResetPB at S2; hold Start through recovery, then initiate a new start
- StopOK at S3; hold Start through recovery, then initiate a new start
- OverloadOK at S3; hold Start through recovery, then initiate a new start
- ResetPB at S3; hold Start through recovery, then initiate a new start
- StopOK at S4; hold Start through recovery, then initiate a new start
- OverloadOK at S4; hold Start through recovery, then initiate a new start
- ResetPB at S4; hold Start through recovery, then initiate a new start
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

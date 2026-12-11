# Simple Washing Machine

`washing_machine` · phase 6.3 · S35 flow C · `core_scan_v1` · `software_checked`

## Use cases
Training/test bench template and starting point for engineers. The application logic is an internal design, not a machine program published by the manufacturer.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| StopOK | BOOL | input | X001 |
| OverloadOK | BOOL | input | X002 |
| ResetPB | BOOL | input | X003 |
| DoorClosed | BOOL | input | X004 |
| LevelFull | BOOL | input | X005 |
| LevelEmpty | BOOL | input | X006 |
| FillValve | BOOL | output | Y000 |
| DrainValve | BOOL | output | Y001 |
| MotorFwd | BOOL | output | Y002 |
| MotorRev | BOOL | output | Y003 |
| Spin | BOOL | output | Y004 |
| DoorLock | BOOL | output | Y005 |
| Done | BOOL | output | Y006 |
| Alarm | BOOL | output | Y007 |
| Idle | BOOL | internal | M0 |
| Fill | BOOL | internal | M1 |
| WashFwd | BOOL | internal | M2 |
| PauseFwd | BOOL | internal | M3 |
| WashRev | BOOL | internal | M4 |
| PauseRev | BOOL | internal | M5 |
| Drain | BOOL | internal | M6 |
| Spinning | BOOL | internal | M7 |
| Complete | BOOL | internal | M8 |
| StartPulse | BOOL | internal | M9 |
| StartPrev | BOOL | internal | M10 |
| Active | BOOL | internal | M11 |
| Abort | BOOL | internal | M12 |
| FillTimer | TON | instance | T0 |
| FwdTimer | TON | instance | T1 |
| PauseFwdTimer | TON | instance | T2 |
| RevTimer | TON | instance | T3 |
| PauseRevTimer | TON | instance | T4 |
| DrainTimer | TON | instance | T5 |
| SpinTimer | TON | instance | T6 |
| Go0 | BOOL | internal | M13 |
| Go1 | BOOL | internal | M14 |
| Go2 | BOOL | internal | M15 |
| Go3 | BOOL | internal | M16 |
| Go4 | BOOL | internal | M17 |
| Go5 | BOOL | internal | M18 |
| Go6 | BOOL | internal | M19 |
| Go7 | BOOL | internal | M20 |
| WashCount | CTU | instance | C0 |
| GoStart | BOOL | internal | M21 |

StopOK/OverloadOK = TRUE when healthy. StartPB/ResetPB are NO pushbuttons; DoorClosed/CarInPlace and travel limit/level sensors are confirmation signals that are TRUE when the required condition is met.

## Operation and step diagram

| Step | Transition condition (when no Abort) | Next step |
|---|---|---|
| Idle | `StartPulse` | Fill |
| Fill | `LevelFull` | WashFwd |
| WashFwd | `FwdTimer.Q` | PauseFwd |
| PauseFwd | `PauseFwdTimer.Q` | WashRev |
| WashRev | `RevTimer.Q` | PauseRev |
| PauseRev | `(PauseRevTimer.Q AND NOT WashCount.Q)` | WashFwd |
| PauseRev | `(PauseRevTimer.Q AND WashCount.Q)` | Drain |
| Drain | `LevelEmpty` | Spinning |
| Spinning | `SpinTimer.Q` | Complete |
| Any step | Stop/protection/Reset/Alarm | Idle, loads off |
| All step bits OFF | Initialization at scan start | Idle |

Alarm is latched on a fault; Reset clears it only when healthy and Start has been released. Reset does not start the machine. A new Start press is required after Reset. Complete is the step bit; Done is the output lamp.

## Rung (Ladder-IR)

| Rung | Action | Condition/input | Description |
|---|---|---|---|
| r1 | SET Idle | `(NOT Idle AND NOT Fill AND NOT WashFwd AND NOT PauseFwd AND NOT WashRev AND NOT PauseRev AND NOT Drain AND NOT Spinning AND NOT Complete)` | Initializes Idle when all steps are OFF (cold start). |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Generate the Start edge using the previous scan bit. |
| r3 | NORMAL StartPrev | `StartPB` | Store Start even during Stop or a fault; holding the pushbutton does not restart the machine. |
| r4 | NORMAL Active | `(Fill OR WashFwd OR PauseFwd OR WashRev OR PauseRev OR Drain OR Spinning)` | Snapshot of the running cycle before a step transition. |
| r5 | TON FillTimer 30000 | `(Fill AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON FillTimer: 30000 ms; always called to reset when the condition is no longer met. |
| r6 | TON FwdTimer 5000 | `(WashFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON FwdTimer: 5000 ms; always called to reset when the condition is no longer met. |
| r7 | TON PauseFwdTimer 1000 | `(PauseFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON PauseFwdTimer: 1000 ms; always called to reset when the condition is no longer met. |
| r8 | TON RevTimer 5000 | `(WashRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON RevTimer: 5000 ms; always called to reset when the condition is no longer met. |
| r9 | TON PauseRevTimer 1000 | `(PauseRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON PauseRevTimer: 1000 ms; always called to reset when the condition is no longer met. |
| r10 | TON DrainTimer 30000 | `(Drain AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON DrainTimer: 30000 ms; always called to reset when the condition is no longer met. |
| r11 | TON SpinTimer 10000 | `(Spinning AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON SpinTimer: 10000 ms; always called to reset when the condition is no longer met. |
| r12 | NORMAL Alarm | `(((Active AND (NOT DoorClosed OR NOT OverloadOK)) OR (LevelFull AND LevelEmpty) OR (Fill AND FillTimer.Q AND NOT LevelFull) OR (Drain AND DrainTimer.Q AND NOT LevelEmpty) OR (Spinning AND NOT LevelEmpty)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT DoorClosed)))` | Fault takes priority over Reset. Alarm is latched; it clears only when the system is healthy and both Reset and Start have been released. |
| r13 | NORMAL Abort | `(NOT StopOK OR NOT OverloadOK OR NOT DoorClosed OR ResetPB OR Alarm)` | Stop/protection/Reset abort the cycle and take priority over every step transition. |
| r14 | CTU WashCount 3 | `(PauseRev AND PauseRevTimer.Q AND NOT Abort); RESET=(Idle OR Abort)` | Counts once when the reverse pause ends; CTU K3, reset at Idle/Abort. |
| r15 | NORMAL GoStart | `(Idle AND StartPulse AND NOT Abort)` | Latches the transition from Idle → Fill; the step has not been written yet. |
| r16 | NORMAL Go0 | `(Fill AND LevelFull AND NOT Abort)` | Latches the transition from Fill → WashFwd; the step has not been written yet. |
| r17 | NORMAL Go1 | `(WashFwd AND FwdTimer.Q AND NOT Abort)` | Latches the transition from WashFwd → PauseFwd; the step has not been written yet. |
| r18 | NORMAL Go2 | `(PauseFwd AND PauseFwdTimer.Q AND NOT Abort)` | Latches the transition from PauseFwd → WashRev; the step has not been written yet. |
| r19 | NORMAL Go3 | `(WashRev AND RevTimer.Q AND NOT Abort)` | Latches the transition from WashRev → PauseRev; the step has not been written yet. |
| r20 | NORMAL Go4 | `(PauseRev AND (PauseRevTimer.Q AND NOT WashCount.Q) AND NOT Abort)` | Latches the transition from PauseRev → WashFwd; the step has not been written yet. |
| r21 | NORMAL Go5 | `(PauseRev AND (PauseRevTimer.Q AND WashCount.Q) AND NOT Abort)` | Latches the transition from PauseRev → Drain; the step has not been written yet. |
| r22 | NORMAL Go6 | `(Drain AND LevelEmpty AND NOT Abort)` | Latch the transition from Drain to Spinning; the step has not yet been recorded. |
| r23 | NORMAL Go7 | `(Spinning AND SpinTimer.Q AND NOT Abort)` | Latch the transition from Spinning to Complete; the step has not yet been recorded. |
| r24 | SET Fill | `GoStart` | SET the next step, Fill, on GoStart. |
| r25 | RESET Idle | `GoStart` | RST the previous step, Idle, using the same latched pulse. |
| r26 | SET WashFwd | `Go0` | SET the next step, WashFwd, on Go0. |
| r27 | RESET Fill | `Go0` | RST the previous step, Fill, using the same latched pulse. |
| r28 | SET PauseFwd | `Go1` | SET the next step, PauseFwd, on Go1. |
| r29 | RESET WashFwd | `Go1` | RST the previous step, WashFwd, using the same latched pulse. |
| r30 | SET WashRev | `Go2` | SET the next step, WashRev, on Go2. |
| r31 | RESET PauseFwd | `Go2` | RST the previous step, PauseFwd, using the same latched pulse. |
| r32 | SET PauseRev | `Go3` | SET the next step, PauseRev, on Go3. |
| r33 | RESET WashRev | `Go3` | RST the previous step, WashRev, using the same latched pulse. |
| r34 | SET WashFwd | `Go4` | SET the next step, WashFwd, on Go4. |
| r35 | RESET PauseRev | `Go4` | RST the previous step, PauseRev, using the same latched pulse. |
| r36 | SET Drain | `Go5` | SET the next step, Drain, on Go5. |
| r37 | RESET PauseRev | `Go5` | RST the previous step, PauseRev, using the same latched pulse. |
| r38 | SET Spinning | `Go6` | SET the next step, Spinning, on Go6. |
| r39 | RESET Drain | `Go6` | RST the previous step, Drain, using the same latched pulse. |
| r40 | SET Complete | `Go7` | SET the next step, Complete, on Go7. |
| r41 | RESET Spinning | `Go7` | RST the previous step, Spinning, using the same latched pulse. |
| r42 | SET Idle | `Abort` | Abort overrides step transitions. Set Idle to ON. |
| r43 | RESET Fill | `Abort` | Abort overrides step transitions. Set Fill to OFF. |
| r44 | RESET WashFwd | `Abort` | Abort overrides step transitions. Set WashFwd to OFF. |
| r45 | RESET PauseFwd | `Abort` | Abort overrides step transitions. Set PauseFwd to OFF. |
| r46 | RESET WashRev | `Abort` | Abort overrides step transitions. Set WashRev to OFF. |
| r47 | RESET PauseRev | `Abort` | Abort overrides step transitions. Set PauseRev to OFF. |
| r48 | RESET Drain | `Abort` | Abort overrides step transitions. Set Drain to OFF. |
| r49 | RESET Spinning | `Abort` | Abort overrides step transitions. Set Spinning to OFF. |
| r50 | RESET Complete | `Abort` | Abort overrides step transitions. Set Complete to OFF. |
| r51 | NORMAL FillValve | `(Fill AND NOT Abort AND NOT LevelFull AND NOT DrainValve)` | Decode the FillValve output after the step transition, with enable and interlocking where required. |
| r52 | NORMAL DrainValve | `(Drain AND NOT Abort AND NOT LevelEmpty AND NOT FillValve)` | Decode the DrainValve output after the step transition, with enable and interlocking where required. |
| r53 | NORMAL MotorFwd | `(WashFwd AND NOT Abort AND NOT MotorRev AND NOT Spin)` | Decode the MotorFwd output after the step transition, with enable and interlocking where required. |
| r54 | NORMAL MotorRev | `(WashRev AND NOT Abort AND NOT MotorFwd AND NOT Spin)` | Decode the MotorRev output after the step transition, with enable and interlocking where required. |
| r55 | NORMAL Spin | `(Spinning AND NOT Abort AND LevelEmpty AND NOT FillValve AND NOT MotorFwd AND NOT MotorRev)` | Decode the Spin output after the step transition, with enable and interlocking where required. |
| r56 | NORMAL DoorLock | `(NOT Idle AND NOT Complete AND NOT Abort)` | Decode the DoorLock output after the step transition, with enable and interlocking where required. |
| r57 | NORMAL Done | `(Complete AND NOT Abort)` | Decode the Done output after the step transition, with enable and interlocking where required. |

## Safety, assumptions and limitations
- Internal application logic design for learning/training rigs and as an engineering starting point; software_checked, not yet tested in an actual IDE/PLC.
- StopOK/OverloadOK TRUE when healthy; Stop takes priority over Start. Reset aborts the cycle. Alarm requires Reset when healthy and Start has been released, followed by a new Start edge.
- Cold start is non-retentive, all BOOL FALSE; the first rung establishes Idle. Start already TRUE at power-up is treated as a rising edge. No step recovery after power loss.
- One-hot is checked at the end of the scan; the SET next step/RST previous step pair has an intermediate interval with two bits ON within the scan. No other task/interrupt reads the step area.
- Each transition is latched before SET/RST, with at most one transition/scan. Timer reads the step at the start of the scan, outputs read the step at the end of the scan: each timer phase lasts preset + 1 scan (100 ms) from step entry.
- Timer preset is fixed; 100 ms model, ET=0 on the first TRUE evaluation. No ET/CV, arithmetic, comparisons, dedicated edge instructions or STL in IR.
- FX3U addresses are illustrative only, X/Y are octal. Configure M/T/C as non-retentive; map I/O and verify on the target CPU before use.
- E-Stop is an independent hardwired safety circuit. Hardwired electrical/mechanical interlocks for reversing contactors and mutually exclusive valves; software does not detect welded contactors.
- Fill/drain timeout 30 s (bench setup assumption). A sensor reaching its target on the exact timeout scan takes precedence over the timeout; both Full/Empty sensors TRUE indicate a fault.
- Forward rotation 5 s, pause 1 s, reverse rotation 5 s, pause 1 s; CTU counts after the reverse pause, and draining starts only after 3 cycles. Spin for 10 s; loss of LevelEmpty during spinning indicates a fault.
- Opening the door during a cycle de-energizes all loads and latches Alarm; opening the door at Done clears Done and returns to Idle. DoorLock is a command only, with no lock feedback or 0-speed confirmation.
- By convention, Stop returns to Idle and DoorLock is OFF during both stop and fault conditions. A real machine requires a safety door lock that remains engaged until inertia has dissipated and the water level is safe; do not use this template as a door safety function.
- Done remains latched until the door is opened or Reset is applied; Stop or loss of protection also clears Done. There is no heating, load balancing, speed monitoring, or automatic draining after a fault.

## Mapping to actual SFC/STL
- FX3U: Idle → S0 (initialized at RUN according to the project design), other steps → S20 onwards; actions under STL Sn, transition with SET of the next step, end the block with RET. STL has its own state transition semantics; do not mechanically copy the M bit SET/RST pair. Source 42ccf0ec3a21 pp.762–765.
- FX5: build step/action/transition in GX Works3 SFC; keep output interlocks and fault monitoring outside the step transition logic. Source 51d7829ad405 p.7.
- S7-1500: GRAPH represents each step and transition, and monitoring can be organized by step. S7-1200 has no GRAPH according to fed04eaddbee p.11; use suitable LAD/FB.
- CODESYS: build an SFC POU with initial step Idle, actions for loads and transitions according to the table; use TON/CTU with separate instances. This is design porting guidance, with the CODESYS editor/runtime not yet verified; 63b123cc9026 p.4 only confirms that the IEC model allows SFC in a program/FB.
- Use native SFC for long sequences with branching/convergence that require step visualization, diagnostics and visual maintenance. Recheck action/transition order, timer reset, counters and stop behavior on the target runtime; do not treat exported LD as SFC.

## File
- `program.ladder.json`: canonical source; edit only the source, then export.
- `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`: generated automatically by ladder_ir.py.
- `testcases.json`: scenarios and end-of-scan invariants for every scan; input values are retained between steps, with a cold start for each case.

Export: `python tools/ladder_ir.py export 30_templates/G03_sequence/washing_machine/program.ladder.json --out 30_templates/G03_sequence/washing_machine`

## Testing
30 cases, 6942 scans per ST/IL model; 69 invariants.

- Three CTU cycles completed; 5/1/5/1 s and 10 s boundaries; Done remains set until the door is opened
- Stop during Fill; hold Start through Stop, release it, then restart
- DoorClosed lost during Fill; the fault remains latched until Reset, and a new Start is required
- OverloadOK lost during Fill; the fault remains latched until Reset, and a new Start is required
- Stop during WashFwd; hold Start through Stop, release it, then restart
- DoorClosed lost during WashFwd; the fault remains latched until Reset, and a new Start is required
- OverloadOK lost during WashFwd; the fault remains latched until Reset, and a new Start is required
- Stop during PauseFwd; hold Start through Stop, release it, then restart
- DoorClosed lost during PauseFwd; the fault remains latched until Reset, and a new Start is required
- OverloadOK lost during PauseFwd; the fault remains latched until Reset, and a new Start is required
- Stop during WashRev; hold Start through Stop, release it, then restart
- DoorClosed lost during WashRev; the fault remains latched until Reset, and a new Start is required
- OverloadOK lost during WashRev; the fault remains latched until Reset, and a new Start is required
- Stop during PauseRev; hold Start through Stop, release it, then restart
- DoorClosed lost during PauseRev; the fault remains latched until Reset, and a new Start is required
- OverloadOK lost during PauseRev; the fault remains latched until Reset, and a new Start is required
- Stop during Drain; hold Start through Stop, release it, then restart
- DoorClosed lost during Drain; the fault remains latched until Reset, and a new Start is required
- OverloadOK is lost during Drain; the fault remains latched until Reset, and a new Start is required
- Stop during Spinning; hold Start through Stop, release it, then restart
- DoorClosed is lost during Spinning; the fault remains latched until Reset, and a new Start is required
- OverloadOK is lost during Spinning; the fault remains latched until Reset, and a new Start is required
- Fill timeout at exactly 30 s; Alarm remains latched
- Fill sensor reaches the threshold exactly at 30 s, taking priority over timeout
- Drain timeout at exactly 30 s; Alarm remains latched
- Drain sensor reaches the threshold exactly at 30 s, taking priority over timeout
- Loss of the empty confirmation while spinning
- Both level sensors are TRUE simultaneously; Reset does not mask the fault
- Start asserted simultaneously with Stop and Reset; priority handling
- Reset during the cycle; the counter is cleared and the new cycle completes three full rounds

Run: `python tools/evaluate_templates.py --group G03_sequence --only washing_machine --no-report`.
PLCopen XSD validation was run separately. Import/compile in GX Works, CODESYS, TIA Portal or operation on a real PLC has not been performed.

## Sources
The following pages were read from `10_processed/text`, with 1-based PDF page numbers:
- `42ccf0ec3a21` pp.97–98: State relay S, initial step and step transition.
- `42ccf0ec3a21` pp.100–100: Standard timers and FX3U time bases.
- `42ccf0ec3a21` pp.216–217: SET/RST, counter C0 edge counting and saturation at preset.
- `42ccf0ec3a21` pp.762–765: State/transition assignment, S0 initialization, STL and RET.
- `51d7829ad405` pp.7–7: FX5 supports the SFC language.
- `fed04eaddbee` pp.11–11: GRAPH on S7-1500; unavailable on S7-1200.
- `63b123cc9026` pp.4–4: IEC: programs and FBs may contain SFC elements; this is not CODESYS API documentation.

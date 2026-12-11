# Gantry-type car wash

`car_wash` · phase 6.3 · S35 stream C · `core_scan_v1` · `software_checked`

## Use cases
Training/test bench template and starting point for engineers. The application logic is an internal design, not a machine program published by the manufacturer.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| StopOK | BOOL | input | X001 |
| OverloadOK | BOOL | input | X002 |
| ResetPB | BOOL | input | X003 |
| CarInPlace | BOOL | input | X004 |
| LimitHome | BOOL | input | X005 |
| LimitEnd | BOOL | input | X006 |
| GantryFwd | BOOL | output | Y000 |
| GantryRev | BOOL | output | Y001 |
| SoapPump | BOOL | output | Y002 |
| RinseWater | BOOL | output | Y003 |
| DryFan | BOOL | output | Y004 |
| Done | BOOL | output | Y005 |
| Alarm | BOOL | output | Y006 |
| Idle | BOOL | internal | M0 |
| SoapFwd | BOOL | internal | M1 |
| Pause1 | BOOL | internal | M2 |
| RinseRev | BOOL | internal | M3 |
| Pause2 | BOOL | internal | M4 |
| DryFwd | BOOL | internal | M5 |
| Pause3 | BOOL | internal | M6 |
| ReturnRev | BOOL | internal | M7 |
| Complete | BOOL | internal | M8 |
| StartPulse | BOOL | internal | M9 |
| StartPrev | BOOL | internal | M10 |
| Active | BOOL | internal | M11 |
| Abort | BOOL | internal | M12 |
| SoapFwdTimer | TON | instance | T0 |
| Pause1Timer | TON | instance | T1 |
| RinseRevTimer | TON | instance | T2 |
| Pause2Timer | TON | instance | T3 |
| DryFwdTimer | TON | instance | T4 |
| Pause3Timer | TON | instance | T5 |
| ReturnRevTimer | TON | instance | T6 |
| Go0 | BOOL | internal | M13 |
| Go1 | BOOL | internal | M14 |
| Go2 | BOOL | internal | M15 |
| Go3 | BOOL | internal | M16 |
| Go4 | BOOL | internal | M17 |
| Go5 | BOOL | internal | M18 |
| Go6 | BOOL | internal | M19 |
| GoStart | BOOL | internal | M20 |

StopOK/OverloadOK = TRUE when healthy. StartPB/ResetPB are NO pushbuttons; DoorClosed/CarInPlace and travel limit/level sensors are confirmation signals that are TRUE when the required condition is met.

## Operation and step diagram

| Step | Transition condition (when no Abort) | Next step |
|---|---|---|
| Idle | `(StartPulse AND LimitHome AND NOT LimitEnd)` | SoapFwd |
| SoapFwd | `LimitEnd` | Pause1 |
| Pause1 | `Pause1Timer.Q` | RinseRev |
| RinseRev | `LimitHome` | Pause2 |
| Pause2 | `Pause2Timer.Q` | DryFwd |
| DryFwd | `LimitEnd` | Pause3 |
| Pause3 | `Pause3Timer.Q` | ReturnRev |
| ReturnRev | `LimitHome` | Complete |
| Any step | Stop/protection/Reset/Alarm | Idle, loads off |
| All step bits OFF | Initialization at scan start | Idle |

Alarm is latched on a fault; Reset clears it only when healthy and Start has been released. Reset does not start the machine. A new Start press is required after Reset. Complete is the step bit; Done is the output lamp.

## Rung (Ladder-IR)

| Rung | Action | Condition/input | Description |
|---|---|---|---|
| r1 | SET Idle | `(NOT Idle AND NOT SoapFwd AND NOT Pause1 AND NOT RinseRev AND NOT Pause2 AND NOT DryFwd AND NOT Pause3 AND NOT ReturnRev AND NOT Complete)` | Initialize Idle when all steps are OFF (cold start). |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Generate the Start edge using the previous scan bit. |
| r3 | NORMAL StartPrev | `StartPB` | Store Start even during Stop or a fault; holding the pushbutton does not restart the machine. |
| r4 | NORMAL Active | `(SoapFwd OR Pause1 OR RinseRev OR Pause2 OR DryFwd OR Pause3 OR ReturnRev)` | Snapshot of the running cycle before step transitions. |
| r5 | TON SoapFwdTimer 20000 | `(SoapFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON SoapFwdTimer: 20000 ms; always called to reset when the enabling condition is lost. |
| r6 | TON Pause1Timer 1000 | `(Pause1 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause1Timer: 1000 ms; always called to reset when the enabling condition is lost. |
| r7 | TON RinseRevTimer 20000 | `(RinseRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON RinseRevTimer: 20000 ms; always called to reset when the enabling condition is lost. |
| r8 | TON Pause2Timer 1000 | `(Pause2 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause2Timer: 1000 ms; always called to reset when the enabling condition is lost. |
| r9 | TON DryFwdTimer 20000 | `(DryFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON DryFwdTimer: 20000 ms; always call to reset when the condition is lost. |
| r10 | TON Pause3Timer 1000 | `(Pause3 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause3Timer: 1000 ms; always call to reset when the condition is lost. |
| r11 | TON ReturnRevTimer 20000 | `(ReturnRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON ReturnRevTimer: 20000 ms; always call to reset when the condition is lost. |
| r12 | NORMAL Alarm | `(((Active AND (NOT CarInPlace OR NOT OverloadOK)) OR (LimitHome AND LimitEnd) OR (SoapFwd AND SoapFwdTimer.Q AND NOT LimitEnd) OR (RinseRev AND RinseRevTimer.Q AND NOT LimitHome) OR (DryFwd AND DryFwdTimer.Q AND NOT LimitEnd) OR (ReturnRev AND ReturnRevTimer.Q AND NOT LimitHome)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT CarInPlace)))` | Fault takes priority over Reset. Alarm latches; clears only when healthy, Reset is applied, and Start has been released. |
| r13 | NORMAL Abort | `(NOT StopOK OR NOT OverloadOK OR NOT CarInPlace OR ResetPB OR Alarm)` | Stop/protection/Reset aborts the cycle and takes priority over all step transitions. |
| r14 | NORMAL GoStart | `(Idle AND (StartPulse AND LimitHome AND NOT LimitEnd) AND NOT Abort)` | Latch the Idle → SoapFwd transition; do not write the step yet. |
| r15 | NORMAL Go0 | `(SoapFwd AND LimitEnd AND NOT Abort)` | Latch the SoapFwd → Pause1 transition; do not write the step yet. |
| r16 | NORMAL Go1 | `(Pause1 AND Pause1Timer.Q AND NOT Abort)` | Latch the Pause1 → RinseRev transition; do not write the step yet. |
| r17 | NORMAL Go2 | `(RinseRev AND LimitHome AND NOT Abort)` | Latch the RinseRev → Pause2 transition; do not write the step yet. |
| r18 | NORMAL Go3 | `(Pause2 AND Pause2Timer.Q AND NOT Abort)` | Latch the Pause2 → DryFwd transition; do not write the step yet. |
| r19 | NORMAL Go4 | `(DryFwd AND LimitEnd AND NOT Abort)` | Latch the DryFwd → Pause3 transition; do not write the step yet. |
| r20 | NORMAL Go5 | `(Pause3 AND Pause3Timer.Q AND NOT Abort)` | Latch the Pause3 → ReturnRev transition; do not write the step yet. |
| r21 | NORMAL Go6 | `(ReturnRev AND LimitHome AND NOT Abort)` | Latch the ReturnRev → Complete transition; do not write the step yet. |
| r22 | SET SoapFwd | `GoStart` | SET the next step SoapFwd when GoStart is TRUE. |
| r23 | RESET Idle | `GoStart` | RST the previous step Idle using the same latched pulse. |
| r24 | SET Pause1 | `Go0` | SET the next step Pause1 when Go0 is TRUE. |
| r25 | RESET SoapFwd | `Go0` | RST the previous step SoapFwd using the same latched pulse. |
| r26 | SET RinseRev | `Go1` | SET the next step RinseRev when Go1 is TRUE. |
| r27 | RESET Pause1 | `Go1` | RST the previous step Pause1 using the same latched pulse. |
| r28 | SET Pause2 | `Go2` | SET the next step Pause2 when Go2 is TRUE. |
| r29 | RESET RinseRev | `Go2` | RST the previous step RinseRev using the same latched pulse. |
| r30 | SET DryFwd | `Go3` | SET the next step DryFwd when Go3 is TRUE. |
| r31 | RESET Pause2 | `Go3` | RST the previous step Pause2 using the same latched pulse. |
| r32 | SET Pause3 | `Go4` | SET the next step Pause3 when Go4 is TRUE. |
| r33 | RESET DryFwd | `Go4` | RST the previous step DryFwd using the same latched pulse. |
| r34 | SET ReturnRev | `Go5` | SET the next step ReturnRev when Go5 is TRUE. |
| r35 | RESET Pause3 | `Go5` | RST the previous step Pause3 using the same latched pulse. |
| r36 | SET Complete | `Go6` | SET the next step Complete when Go6 is TRUE. |
| r37 | RESET ReturnRev | `Go6` | RST the previous step ReturnRev using the same latched pulse. |
| r38 | SET Idle | `Abort` | Abort overrides step transitions: Idle returns to ON. |
| r39 | RESET SoapFwd | `Abort` | Abort overrides step transitions: SoapFwd returns to OFF. |
| r40 | RESET Pause1 | `Abort` | Abort overrides step transitions: Pause1 returns to OFF. |
| r41 | RESET RinseRev | `Abort` | Abort overrides step transitions: RinseRev returns to OFF. |
| r42 | RESET Pause2 | `Abort` | Abort overrides step transitions: Pause2 returns to OFF. |
| r43 | RESET DryFwd | `Abort` | Abort overrides step transitions: DryFwd returns to OFF. |
| r44 | RESET Pause3 | `Abort` | Abort overrides step transitions: Pause3 returns to OFF. |
| r45 | RESET ReturnRev | `Abort` | Abort overrides step transitions: ReturnRev returns to OFF. |
| r46 | RESET Complete | `Abort` | Abort overrides step transitions: Complete returns to OFF. |
| r47 | NORMAL GantryFwd | `((SoapFwd OR DryFwd) AND NOT Abort AND NOT LimitEnd AND NOT GantryRev)` | Decode the GantryFwd output after step transitions, with permissives and cross-interlocks as needed. |
| r48 | NORMAL GantryRev | `((RinseRev OR ReturnRev) AND NOT Abort AND NOT LimitHome AND NOT GantryFwd)` | Decode the GantryRev output after step transitions, with permissives and cross-interlocks as needed. |
| r49 | NORMAL SoapPump | `(SoapFwd AND GantryFwd AND NOT RinseWater)` | Decode the SoapPump output after step transitions, with permissives and cross-interlocks as needed. |
| r50 | NORMAL RinseWater | `(RinseRev AND GantryRev AND NOT SoapPump)` | Decode the RinseWater output after step transitions, with permissives and cross-interlocks as needed. |
| r51 | NORMAL DryFan | `(DryFwd AND GantryFwd)` | Decode the DryFan output after step transitions, with permissives and cross-interlocks as needed. |
| r52 | NORMAL Done | `(Complete AND NOT Abort)` | Decode the Done output after step transitions, with permissives and cross-interlocks as needed. |

## Safety, assumptions and limitations
- Internal application logic design for learning/training rigs and as an engineering starting point; software_checked, not yet tested in an actual IDE/PLC.
- StopOK/OverloadOK TRUE when healthy; Stop takes priority over Start. Reset aborts the cycle. Alarm requires Reset when healthy and Start has been released, followed by a new Start edge.
- Cold start is non-retentive, all BOOL FALSE; the first rung establishes Idle. Start already TRUE at power-up is treated as a rising edge. No step recovery after power loss.
- One-hot is checked at the end of the scan; the SET next step/RST previous step pair has an intermediate interval with two bits ON within the scan. No other task/interrupt reads the step area.
- Each transition is latched before SET/RST, with at most one transition/scan. Timer reads the step at the start of the scan, outputs read the step at the end of the scan: each timer phase lasts preset + 1 scan (100 ms) from step entry.
- Timer preset is fixed; 100 ms model, ET=0 on the first TRUE evaluation. No ET/CV, arithmetic, comparisons, dedicated edge instructions or STL in IR.
- FX3U addresses are illustrative only, X/Y are octal. Configure M/T/C as non-retentive; map I/O and verify on the target CPU before use.
- E-Stop is an independent hardwired safety circuit. Hardwired electrical/mechanical interlocks for reversing contactors and mutually exclusive valves; software does not detect welded contactors.
- Start is accepted only at Home, with CarInPlace TRUE and End FALSE; a gantry away from Home requires a separate manual return procedure, the template does not perform automatic homing.
- Each travel movement has a timeout of 20 s; reaching the destination on the timeout scan takes priority over the timeout. Both limit switches TRUE trigger Alarm; an individual destination sensor stuck TRUE is not fully diagnosed.
- Add three 1 s pause steps between direction reversals (actual model duration 1,1 s). Pump/water discharge/fan are ON only when the corresponding movement is commanded.
- Loss of CarInPlace even during a pause step latches Alarm, turns off all loads and returns to Idle. Restoring vehicle presence does not restart the cycle automatically; Reset followed by a new Start edge at Home is required.
- Done remains ON until Reset, Stop or the vehicle leaves its position. No brushes, personnel detection, collision prevention, contactor feedback or confirmation of zero speed.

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

Export: `python tools/ladder_ir.py export 30_templates/G03_sequence/car_wash/program.ladder.json --out 30_templates/G03_sequence/car_wash`

## Testing
34 cases, 2710 scans per ST/IL model; 65 invariants.

- Complete four travel strokes, three pauses and hold Done until Reset
- Stop at SoapFwd; holding Start does not restart
- CarInPlace lost at SoapFwd; recovery requires Reset/Start
- OverloadOK lost at SoapFwd; recovery requires Reset/Start
- Stop at Pause1; holding Start does not restart
- CarInPlace lost at Pause1; recovery requires Reset/Start
- OverloadOK lost at Pause1; recovery requires Reset/Start
- Stop at RinseRev; holding Start does not restart
- CarInPlace lost at RinseRev; recovery requires Reset/Start
- OverloadOK lost at RinseRev; recovery requires Reset/Start
- Stop at Pause2; holding Start does not restart
- CarInPlace lost at Pause2; recovery requires Reset/Start
- OverloadOK lost at Pause2; recovery requires Reset/Start
- Stop at DryFwd; holding Start does not restart
- CarInPlace lost at DryFwd; recovery requires Reset/Start
- OverloadOK lost at DryFwd; recovery requires Reset/Start
- Stop at Pause3; holding Start does not restart
- CarInPlace lost at Pause3; recovery requires Reset/Start
- OverloadOK lost at Pause3; recovery requires Reset/Start
- Stop at ReturnRev; holding Start does not restart
- CarInPlace lost at ReturnRev; recovery requires Reset/Start
- OverloadOK lost at ReturnRev; recovery requires Reset/Start
- SoapFwd jammed; timeout boundary at 20 s
- SoapFwd target reached exactly at the timeout boundary
- RinseRev jammed; timeout boundary at 20 s
- RinseRev target reached exactly at the timeout boundary
- DryFwd jammed; timeout boundary at 20 s
- DryFwd target reached exactly at the timeout boundary
- ReturnRev jammed; timeout boundary at 20 s
- ReturnRev target reached exactly at the timeout boundary
- No Start outside Home or without a vehicle
- Both limits TRUE simultaneously; fault takes priority over Reset
- Simultaneous Start and Stop or Reset prevents operation
- Done clears when the vehicle leaves its position, with no new fault reported

Run: `python tools/evaluate_templates.py --group G03_sequence --only car_wash --no-report`.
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

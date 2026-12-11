# Drilling station: clamp – drill – dwell – raise – release – count

`drilling_station` · phase 6.3 · S35 stream D · `core_scan_v1` · `software_checked`

## Use cases

Workpiece present and Start at the upper position, with the clamp released: clamp → drill down → dwell 1 s → raise → turn off motor/release clamp → count product → Done. Return to Idle only after removing the workpiece.

Template for learning, training rigs and as a starting point for engineers. Application logic, Stop handling and recovery are internal designs; sources only confirm instructions and programming methods.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example | Description |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Start button, use rising edge after initialization scan |
| ResetPB | BOOL | Input | X001 | Acknowledge fault on rising edge; do not run machine |
| StopOK | BOOL | Input | X002 | TRUE when the stop circuit is healthy |
| OverloadOK | BOOL | Input | X003 | TRUE when motor protection is healthy |
| PartPresent | BOOL | Input | X004 | TRUE when a part is present |
| ClampedSensor | BOOL | Input | X005 | Clamp engaged feedback |
| DepthReached | BOOL | Input | X006 | Target depth reached |
| TopPosition | BOOL | Input | X007 | Drill at the top position |
| CountResetPB | BOOL | Input | X010 | Separate counter Reset, only in Idle/Done with Start released |
| Clamp | BOOL | Output | Y000 | Clamp hold command; does not replace ClampedSensor feedback |
| DrillMotor | BOOL | Output | Y001 | Drill spindle motor command |
| DrillDown | BOOL | Output | Y002 | Downward feed command |
| DrillUp | BOOL | Output | Y003 | Raise command |
| Alarm | BOOL | Output | Y004 | Latched fault, conditional reset |
| Done | BOOL | Output | Y005 | One product completed, held until the part is removed |
| BatchFull | BOOL | Output | Y006 | ProductCount.Q, trial batch of 3 products reached |
| Idle | BOOL | Internal | M0 | Initialization/Start waiting step; does not imply the mechanism is at home |
| StepClamp | BOOL | Internal | M1 | one-hot step bit |
| StepDown | BOOL | Internal | M2 | one-hot step bit |
| StepDwell | BOOL | Internal | M3 | one-hot step bit |
| StepUp | BOOL | Internal | M4 | one-hot step bit |
| StepRelease | BOOL | Internal | M5 | one-hot step bit |
| StepDone | BOOL | Internal | M6 | one-hot step bit |
| StepRecover | BOOL | Internal | M7 | one-hot step bit |
| StartPulse | BOOL | Internal | M8 | See the rung that writes this variable below |
| StartPrev | BOOL | Internal | M9 | See the rung that writes this variable below |
| ResetPulse | BOOL | Internal | M10 | See the rung that writes this variable below |
| ResetPrev | BOOL | Internal | M11 | See the rung that writes this variable below |
| Healthy | BOOL | Internal | M12 | See the rung that writes this variable below |
| StepClampTimer | TON | FB | T0 | 8000 ms |
| StepDownTimer | TON | FB | T1 | 8000 ms |
| StepUpTimer | TON | FB | T2 | 8000 ms |
| StepReleaseTimer | TON | FB | T3 | 8000 ms |
| StepRecoverTimer | TON | FB | T4 | 8000 ms |
| DwellTimer | TON | FB | T5 | 1000 ms |
| Timeout | BOOL | Internal | M13 | See the rung that writes this variable below |
| LostClamp | BOOL | Internal | M14 | See the rung that writes this variable below |
| SensorFault | BOOL | Internal | M15 | See the rung that writes this variable below |
| EnterRecovery | BOOL | Internal | M16 | See the rung that writes this variable below |
| Enabled | BOOL | Internal | M17 | See the rung that writes this variable below |
| Go1 | BOOL | Internal | M18 | See the rung that writes this variable below |
| Go2 | BOOL | Internal | M19 | See the rung that writes this variable below |
| Go3 | BOOL | Internal | M20 | See the rung that writes this variable below |
| Go4 | BOOL | Internal | M21 | See the rung that writes this variable below |
| Go5 | BOOL | Internal | M22 | See the rung that writes this variable below |
| Go6 | BOOL | Internal | M23 | See the rung that writes this variable below |
| Go7 | BOOL | Internal | M24 | See the rung that writes this variable below |
| Go8 | BOOL | Internal | M25 | See the rung that writes this variable below |
| CountPulse | BOOL | Internal | M26 | See the rung that writes this variable below |
| ProductCount | CTU | FB | C0 | CTU K3, saturating; does not inhibit the cycle |
| Abort | BOOL | Internal | M27 | See the rung that writes this variable below |
| Initialized | BOOL | Internal | M28 | See the rung that writes this variable below |

X/Y are octal; M/T/C are decimal. Addresses are examples only, and the two templates are used independently; do not combine them as-is because their addresses overlap. All variables are non-retentive.

## Steps and transitions

All normal transitions require Enabled = Healthy AND NOT Alarm. Reset only inhibits startup (Go1); holding Reset during operation does not stall the step. Latch Go before changing steps; outputs are evaluated after all step transitions/cancellations.

| Step | Additional transition conditions | Next step |
|---|---|---|
| Idle | `(StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached)` | StepClamp |
| StepClamp | `(ClampedSensor AND PartPresent)` | StepDown |
| StepDown | `DepthReached` | StepDwell |
| StepDwell | `DwellTimer.Q` | StepUp |
| StepUp | `TopPosition` | StepRelease |
| StepRelease | `NOT ClampedSensor` | StepDone |
| StepDone | `NOT PartPresent` | Idle |
| StepDown / StepDwell / StepUp | Loss of ClampedSensor; PartPresent and Healthy remain true, with no fault/timeout/sensor conflict | StepRecover, SET Alarm |
| StepRecover | Healthy AND TopPosition; Enabled is not required, independent of Alarm/ResetPB; Abort still takes priority (part loss, overload, Stop, sensor conflict, timeout) | Idle, Alarm remains latched |
| All steps | Stop/protection unhealthy or sequence-aborting fault (see Abort) | Idle |

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Description |
|---|---|---|---|
| r1 | SET Idle | `NOT Initialized` | Initialize the Idle step at cold start. |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev AND Initialized)` | Capture the Start rising edge using the previous scan memory bit. |
| r3 | NORMAL StartPrev | `StartPB` | Update Start memory after edge detection. |
| r4 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev AND Initialized)` | Capture the Reset rising edge using the previous scan memory bit. |
| r5 | NORMAL ResetPrev | `ResetPB` | Update Reset memory after edge detection. |
| r6 | NORMAL Healthy | `(StopOK AND OverloadOK)` | Enable when both stop and protection circuits are healthy. |
| r7 | TON StepClampTimer 8000 ms | `(StepClamp AND Healthy)` | TON StepClampTimer monitors StepClamp; call every scan, including when FALSE. |
| r8 | TON StepDownTimer 8000 ms | `(StepDown AND Healthy)` | TON StepDownTimer monitors StepDown; call every scan, including when FALSE. |
| r9 | TON StepUpTimer 8000 ms | `(StepUp AND Healthy)` | TON StepUpTimer monitors StepUp; call every scan, including when FALSE. |
| r10 | TON StepReleaseTimer 8000 ms | `(StepRelease AND Healthy)` | TON StepReleaseTimer monitors StepRelease; call every scan, including FALSE. |
| r11 | TON StepRecoverTimer 8000 ms | `(StepRecover AND Healthy)` | TON StepRecoverTimer monitors StepRecover; call every scan, including FALSE. |
| r12 | TON DwellTimer 1000 ms | `(StepDwell AND Healthy)` | TON DwellTimer monitors StepDwell; call every scan, including FALSE. |
| r13 | NORMAL Timeout | `(StepClampTimer.Q OR StepDownTimer.Q OR StepUpTimer.Q OR StepReleaseTimer.Q OR StepRecoverTimer.Q)` | Combine the 8 s timeouts of the sensor-wait steps. |
| r14 | NORMAL LostClamp | `((StepDown OR StepDwell OR StepUp) AND NOT ClampedSensor)` | Detect loss of clamping during the drilling/raising phase. |
| r15 | NORMAL SensorFault | `(TopPosition AND DepthReached)` | Top and bottom both TRUE indicate a sensor fault. |
| r16 | NORMAL EnterRecovery | `(LostClamp AND Healthy AND PartPresent AND NOT Alarm AND NOT Timeout AND NOT SensorFault)` | Latch the recovery raising branch before SET Alarm. |
| r17 | RESET Alarm | `(ResetPulse AND Idle AND Healthy AND TopPosition AND NOT ClampedSensor AND NOT DepthReached AND NOT StartPB)` | Reset the fault at the top position, with the clamp released and Start released. |
| r18 | SET Alarm | `(Timeout OR LostClamp OR SensorFault OR NOT OverloadOK OR ((StepClamp OR StepDown OR StepDwell OR StepUp OR StepRecover) AND NOT PartPresent))` | Latch the fault; loss of the part/overload stops operation immediately, while loss of clamping has a recovery branch. |
| r19 | NORMAL Enabled | `(Healthy AND NOT Alarm)` | Allow step transitions when healthy and fault-free (holding Reset during operation does not stall the step). |
| r20 | NORMAL Go1 | `(Idle AND Enabled AND (StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached) AND NOT ResetPB)` | Latch the Idle → StepClamp transition. Do not start while Reset is pressed. |
| r21 | NORMAL Go2 | `(StepClamp AND Enabled AND (ClampedSensor AND PartPresent))` | Latch the StepClamp → StepDown transition. |
| r22 | NORMAL Go3 | `(StepDown AND Enabled AND DepthReached)` | Latch the StepDown → StepDwell transition. |
| r23 | NORMAL Go4 | `(StepDwell AND Enabled AND DwellTimer.Q)` | Latch the StepDwell → StepUp transition. |
| r24 | NORMAL Go5 | `(StepUp AND Enabled AND TopPosition)` | Latch the StepUp → StepRelease transition. |
| r25 | NORMAL Go6 | `(StepRelease AND Enabled AND NOT ClampedSensor)` | Latch the StepRelease → StepDone transition. |
| r26 | NORMAL Go7 | `(StepDone AND Enabled AND NOT PartPresent)` | Latch the StepDone → Idle transition. |
| r27 | NORMAL Go8 | `(StepRecover AND Healthy AND TopPosition)` | Latch the StepRecover → Idle transition. |
| r28 | NORMAL CountPulse | `Go6` | Count only on a successful clamp-release transition to Done. |
| r29 | CTU ProductCount PV=3 | `CU=CountPulse; RESET=(CountResetPB AND (Idle OR StepDone) AND NOT StartPB)` | CTU for a trial batch of 3 products, with separate reset only in Idle/Done and with Start released. |
| r30 | SET StepClamp | `Go1` | SET the next step StepClamp. |
| r31 | RESET Idle | `Go1` | RST the previous step Idle. |
| r32 | SET StepDown | `Go2` | SET the next step StepDown. |
| r33 | RESET StepClamp | `Go2` | RST the previous step StepClamp. |
| r34 | SET StepDwell | `Go3` | SET the next step StepDwell. |
| r35 | RESET StepDown | `Go3` | RST the previous step StepDown. |
| r36 | SET StepUp | `Go4` | SET the next step StepUp. |
| r37 | RESET StepDwell | `Go4` | RST the previous step StepDwell. |
| r38 | SET StepRelease | `Go5` | SET the next step StepRelease. |
| r39 | RESET StepUp | `Go5` | RST the previous step StepUp. |
| r40 | SET StepDone | `Go6` | SET the next step StepDone. |
| r41 | RESET StepRelease | `Go6` | RST the previous step StepRelease. |
| r42 | SET Idle | `Go7` | SET the next step Idle. |
| r43 | RESET StepDone | `Go7` | RST the previous step StepDone. |
| r44 | SET Idle | `Go8` | SET the next step Idle. |
| r45 | RESET StepRecover | `Go8` | RST the previous step StepRecover. |
| r46 | SET StepRecover | `EnterRecovery` | SET the recovery raising step on loss of clamping. |
| r47 | RESET Idle | `EnterRecovery` | Cancel Idle when entering recovery. |
| r48 | RESET StepClamp | `EnterRecovery` | Cancel StepClamp when entering recovery. |
| r49 | RESET StepDown | `EnterRecovery` | Cancel StepDown when entering recovery. |
| r50 | RESET StepDwell | `EnterRecovery` | Cancel StepDwell when entering recovery. |
| r51 | RESET StepUp | `EnterRecovery` | Cancel StepUp when entering recovery. |
| r52 | RESET StepRelease | `EnterRecovery` | Cancel StepRelease when entering recovery. |
| r53 | RESET StepDone | `EnterRecovery` | Cancel StepDone when entering recovery. |
| r54 | NORMAL Abort | `(NOT Healthy OR Timeout OR SensorFault OR (Alarm AND NOT EnterRecovery AND NOT StepRecover) OR (StepRecover AND NOT PartPresent))` | Stop/fault takes priority after all step transitions; loss of the part during recovery raising also aborts operation. |
| r55 | SET Idle | `Abort` | Return to Idle on Abort. |
| r56 | RESET StepClamp | `Abort` | Cancel step StepClamp on Abort. |
| r57 | RESET StepDown | `Abort` | Cancel step StepDown on Abort. |
| r58 | RESET StepDwell | `Abort` | Cancel step StepDwell on Abort. |
| r59 | RESET StepUp | `Abort` | Cancel step StepUp on Abort. |
| r60 | RESET StepRelease | `Abort` | Cancel step StepRelease on Abort. |
| r61 | RESET StepDone | `Abort` | Cancel step StepDone on Abort. |
| r62 | RESET StepRecover | `Abort` | Cancel step StepRecover on Abort. |
| r63 | NORMAL Clamp | `(Healthy AND NOT Alarm AND (StepClamp OR StepDown OR StepDwell OR StepUp))` | Keep the clamp engaged during the normal drilling cycle. |
| r64 | NORMAL DrillMotor | `(Healthy AND NOT Alarm AND ClampedSensor AND (StepDown OR StepDwell OR StepUp))` | Motor runs during normal drilling/dwell/raising; turn off immediately on loss of clamping. |
| r65 | NORMAL DrillDown | `(Healthy AND NOT Alarm AND StepDown AND Clamp AND ClampedSensor AND DrillMotor AND NOT DrillUp)` | Lower the drill bit only with clamping confirmed, motor ON and Up cross-interlocked. |
| r66 | NORMAL DrillUp | `(Healthy AND ((StepUp AND NOT Alarm) OR (StepRecover AND NOT TopPosition)) AND NOT DrillDown)` | Normal or recovery raising, cross-interlocked with Down; reversal may require waiting one scan. |
| r67 | NORMAL Done | `StepDone` | Keep the Done indication active until the part is removed. |
| r68 | NORMAL BatchFull | `ProductCount.Q` | Indicate that 3 products have been reached; no run interlock, CV saturates at 3. |
| r69 | NORMAL Initialized | `(Initialized OR NOT Initialized)` | Mark that the initialization scan has been completed. |

## Wiring, safety, and limitations

- Internal application design for training and demonstration rigs; software_checked, not yet tested in an IDE/on a real PLC.
- StopOK and protective OK signals are TRUE when healthy. Stop clears all commands and returns to Idle in the current scan.
- Cold start is non-retentive; the first scan ignores Start. If Start is held at power-up, release and press it again.
- Start/Reset edges are generated using previous-scan memory bits. Reset is allowed only in Idle, with Start released and the home sensors valid.
- Latch all transition conditions before SET/RST: at most one normal transition per scan. One-hot is checked at the end of the scan, not between the two SET/RST rungs.
- Timer is called before step transitions: it starts in the scan after step entry. The first TRUE observation is t=0; timeout takes priority over the sensor if Q is TRUE in the same scan.
- E-Stop is an independent hardwired safety circuit. Hardwired interlocking and mechanical state verification are mandatory when integrating real loads.
- Dwell 1 s stops tool feed (Down/Up OFF), while the motor continues running and the clamp remains engaged. Normal raising keeps the motor running until TopPosition, then stops the motor/releases the clamp.
- Loss of clamping in Down/Dwell/Up: Alarm latches immediately, the motor stops immediately, the cycle is aborted, and recovery raising is performed for up to 8 s if StopOK/OverloadOK are healthy. This is an internal design; the risk of raising with the workpiece unclamped must be reviewed.
- Stop, overload, loss of the workpiece (including during recovery raising), conflicting sensors, or timeout clear all commands and return to Idle; no automatic raising after Stop. Restore position using a separate procedure before Reset/Start.
- Clamp OFF releases the clamp in the model. Suitable load-holding mechanisms and hardwired interlocks are required on power loss; the template does not demonstrate safe workpiece retention.
- CTU ProductCount PV=3 is fixed for batch demonstration and saturates at 3; BatchFull does not prevent a new cycle. CountResetPB is independent of fault Reset. CV is not read in Ladder-IR.
- Done waits for PartPresent FALSE before returning to Idle. Faulted cycles are not counted. No debounce filtering or verification of all stuck-ON sensors.
- Software interlocking uses the NC contact of the opposing coil. Independent hardwired interlocking is required for opposing coils; one OFF scan is not a validated safe interval.
- When Stop and Start occur simultaneously, Stop takes priority. After Stop, release/press Start; after Alarm, a valid Reset edge followed by a new Start edge is required. Reset together with Start does not clear the fault. Holding Reset does not automatically acknowledge new faults.
- The Profile has no dedicated edge instructions, comparisons, arithmetic, MOV, or STL. Timer presets are fixed; the model scan is 100 ms. Non-retentive limitations also apply to Alarm and the counter.
- One-hot is guaranteed only in a single-task model with a valid initial state; it does not protect against RAM faults, bit forcing from the HMI, or concurrent writes by multiple tasks.

## Mapping to actual SFC/STL

| Platform | Recommended mapping |
|---|---|
| FX3U STL/RET | Idle → S0 (initial S0–S9); working steps → S20 and above; SET the next step, STL for each step, RET at the end. Initialize separately on entry to RUN; see 42ccf0ec3a21 pp.762, 764. Do not copy the STL automatic reset mechanism to the template's M bits. |
| FX5 SFC | Create step/action and transition elements according to the table; separate interlocks and Alarm from the sequence. FX5 supports SFC according to 51d7829ad405 p.7; verify transition and initialization behavior in the target GX Works3. |
| S7-1500 GRAPH | Convert each step into a GRAPH step and each Go into a transition; create monitoring/interlock logic and retain priority handling of Stop and Alarm. fed04eaddbee p.11 confirms GRAPH on S7-1500, not S7-1200. |
| CODESYS SFC | Recommended approach: create an Initial step Idle, non-retentive actions for load commands, transitions according to the table, and a separate recovery branch. IEC 63b123cc9026 p.4 confirms the SFC model in a program/FB; this source does not confirm specific CODESYS syntax/qualifiers. Check the help and runtime for the project version. |

Native SFC is recommended for long sequences requiring alternative/parallel branches, online step diagnostics, or visual maintenance. Conversion requires rechecking scan order, action qualifiers, timer reset, and recovery priority; do not treat SET/RST M as fully equivalent to an SFC runtime. The exported files here are still linear ST/LD/mnemonic files, not vendor SFC projects.

## Files and regeneration

`program.ladder.json` is the source of truth; `testcases.json` is the test oracle. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated by the exporter and must not be edited manually. Siemens provides network instructions, not TIA XML import.

`python tools/ladder_ir.py export 30_templates/G03_sequence/drilling_station/program.ladder.json --out 30_templates/G03_sequence/drilling_station`

## Testing

26 cases, 877 scans per model, 37 invariants per scan. ST and IL compare all BOOL/Q values. One-hot requires at least one active step and no pair of steps simultaneously TRUE.

- Full cycle, dwell of exactly 1 s, Done counts only once
- Stop at StepClamp with no automatic restart
- Stop at StepDown with no automatic restart
- Stop at StepDwell with no automatic restart
- Stop at StepUp with no automatic restart
- Stop at StepRelease with no automatic restart
- Timeout 8 s at StepClamp; Reset followed by a new Start
- Timeout 8 s at StepDown; Reset followed by a new Start
- Timeout 8 s at StepUp; Reset followed by a new Start
- Timeout 8 s at StepRelease; Reset followed by a new Start
- Loss of clamping at StepDown triggers recovery raising and latches Alarm
- Loss of clamping at StepDwell triggers recovery raising and latches Alarm
- Loss of clamping at StepUp triggers recovery raising and latches Alarm
- Recovery raising fails to reach the top position within 8 s
- Stop takes priority even during recovery raising
- Loss of OverloadOK while lowering the drill bit
- Loss of PartPresent while lowering the drill bit
- Loss of the workpiece and clamping in the same scan prevents recovery raising
- Loss of the workpiece during recovery raising: abort and return to Idle, keep Alarm latched, and do not automatically resume raising (S35 addition after review)
- Holding Reset during operation does not stall dwell (S35 addition)
- Reset and Start simultaneously in Idle do not initiate a start (S35 addition)
- Cold start with Start held, workpiece absent, and top position not reached
- Top and bottom positions simultaneously TRUE; reset cannot override the fault
- Clamp sensor activation in the timeout scan still triggers a fault
- Four products: Q at product 3, saturation at 3, reset blocked during operation, reset permitted in Idle
- Stop at Done does not count an additional product

`python tools/evaluate_templates.py --group G03_sequence --only drilling_station --no-report`

`powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\drilling_station -Expected 1 -ReportPath tracking\template_xml_validation_one.json`

XSD and mutation testing are documented in `tracking/s35_review_sample.json`. No import/compilation in GX Works, CODESYS, or TIA Portal, or execution on a real PLC has been performed. The common test evaluator compares only BOOL/Q; additional CV and count checks are in the separate validation script for track D.

## Sources

The text with page markers in `10_processed/text/<group>/<doc_id>.md` has been read; all numbers below refer to 1-based PDF pages.
- `42ccf0ec3a21` p.97: State relay S and STL/SFC step programming.
- `42ccf0ec3a21` p.100: FX3U Timer 100 ms and standard timer reset.
- `42ccf0ec3a21` pp.216–217: SET/RST, rising-edge counting, and counter saturation.
- `42ccf0ec3a21` pp.760–762: Step transitions, step/condition/load mapping, and initialization.
- `42ccf0ec3a21` p.764: Initial state S0–S9, initialization, and RET at the end of the sequence.
- `51d7829ad405` p.7: FX5 supports SFC: step sequences and execution conditions.
- `fed04eaddbee` p.11: GRAPH is available on S7-1500; unavailable on S7-1200.
- `63b123cc9026` p.4: The IEC model allows SFC elements in program/FB; this is not a CODESYS manual.
- `42ccf0ec3a21` p.106: Counter 16-bit, K1–K32767, saturation and RST.

# Two-cylinder sequence A+ B+ B− A−

`pneumatic_sequence` · phase 6.3 · S35 stream D · `core_scan_v1` · `software_checked`

## Use cases

The two cylinders execute A+ → B+ → B− → A−. Start is accepted only at a0 AND b0; CycleMode repeats at the end of the cycle, without automatically starting from Idle.

Template for learning, training rigs and as a starting point for engineers. Application logic, Stop handling and recovery are internal designs; sources only confirm instructions and programming methods.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example | Description |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Start button, use rising edge after initialization scan |
| ResetPB | BOOL | Input | X001 | Acknowledge fault on rising edge; do not run machine |
| StopOK | BOOL | Input | X002 | TRUE when the stop circuit is healthy |
| PressureOK | BOOL | Input | X003 | TRUE when the pressure permissive is healthy |
| CycleMode | BOOL | Input | X004 | TRUE to repeat the cycle, evaluated at the end of A− |
| a0 | BOOL | Input | X005 | Cylinder A at home |
| a1 | BOOL | Input | X006 | Cylinder A fully extended |
| b0 | BOOL | Input | X007 | Cylinder B at home |
| b1 | BOOL | Input | X010 | Cylinder B fully extended |
| A_Ext | BOOL | Output | Y000 | Cylinder A extend valve coil |
| A_Ret | BOOL | Output | Y001 | Cylinder A retract valve coil |
| B_Ext | BOOL | Output | Y002 | Cylinder B extend valve coil |
| B_Ret | BOOL | Output | Y003 | Cylinder B retract valve coil |
| Alarm | BOOL | Output | Y004 | Latched fault, conditional reset |
| Idle | BOOL | Internal | M0 | Initialization/Start waiting step; does not imply the mechanism is at home |
| StepAExt | BOOL | Internal | M1 | one-hot step bit |
| StepBExt | BOOL | Internal | M2 | one-hot step bit |
| StepBRet | BOOL | Internal | M3 | one-hot step bit |
| StepARet | BOOL | Internal | M4 | one-hot step bit |
| StartPulse | BOOL | Internal | M5 | See the rung that writes the variable below |
| StartPrev | BOOL | Internal | M6 | See the rung that writes the variable below |
| ResetPulse | BOOL | Internal | M7 | See the rung that writes the variable below |
| ResetPrev | BOOL | Internal | M8 | See the rung that writes the variable below |
| Healthy | BOOL | Internal | M9 | See the rung that writes the variable below |
| StepAExtTimer | TON | FB | T0 | 5000 ms |
| StepBExtTimer | TON | FB | T1 | 5000 ms |
| StepBRetTimer | TON | FB | T2 | 5000 ms |
| StepARetTimer | TON | FB | T3 | 5000 ms |
| SensorFault | BOOL | Internal | M10 | See the rung that writes the variable below |
| Timeout | BOOL | Internal | M11 | See the rung that writes the variable below |
| Enabled | BOOL | Internal | M12 | See the rung that writes the variable below |
| Go1 | BOOL | Internal | M13 | See the rung that writes the variable below |
| Go2 | BOOL | Internal | M14 | See the rung that writes the variable below |
| Go3 | BOOL | Internal | M15 | See the rung that writes the variable below |
| Go4 | BOOL | Internal | M16 | See the rung that writes the variable below |
| Go5 | BOOL | Internal | M17 | See the rung that writes the variable below |
| Go6 | BOOL | Internal | M18 | See the rung that writes the variable below |
| Abort | BOOL | Internal | M19 | See the rung that writes the variable below |
| Initialized | BOOL | Internal | M20 | See the rung that writes the variable below |

X/Y are octal; M/T/C are decimal. Addresses are examples only, and the two templates are used independently; do not combine them as-is because their addresses overlap. All variables are non-retentive.

## Steps and transitions

All normal transitions require Enabled = Healthy AND NOT Alarm. Reset only inhibits startup (Go1); holding Reset during operation does not stall the step. Latch Go before changing steps; outputs are evaluated after all step transitions/cancellations.

| Step | Additional transition conditions | Next step |
|---|---|---|
| Idle | `(StartPulse AND a0 AND b0)` | StepAExt |
| StepAExt | `a1` | StepBExt |
| StepBExt | `b1` | StepBRet |
| StepBRet | `b0` | StepARet |
| StepARet | `(a0 AND b0 AND CycleMode)` | StepAExt |
| StepARet | `(a0 AND b0 AND NOT CycleMode)` | Idle |
| All steps | Stop/protection unhealthy or sequence-aborting fault (see Abort) | Idle |

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Description |
|---|---|---|---|
| r1 | SET Idle | `NOT Initialized` | Initialize the Idle step at cold start. |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev AND Initialized)` | Capture the Start rising edge using the previous scan memory bit. |
| r3 | NORMAL StartPrev | `StartPB` | Update Start memory after edge detection. |
| r4 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev AND Initialized)` | Capture the Reset rising edge using the previous scan memory bit. |
| r5 | NORMAL ResetPrev | `ResetPB` | Update Reset memory after edge detection. |
| r6 | NORMAL Healthy | `(StopOK AND PressureOK)` | Enable when both stop and protection circuits are healthy. |
| r7 | TON StepAExtTimer 5000 ms | `(StepAExt AND Healthy)` | TON StepAExtTimer monitors StepAExt; called every scan, including FALSE. |
| r8 | TON StepBExtTimer 5000 ms | `(StepBExt AND Healthy)` | TON StepBExtTimer monitors StepBExt; called every scan, including FALSE. |
| r9 | TON StepBRetTimer 5000 ms | `(StepBRet AND Healthy)` | TON StepBRetTimer monitors StepBRet; called every scan, including FALSE. |
| r10 | TON StepARetTimer 5000 ms | `(StepARet AND Healthy)` | TON StepARetTimer monitors StepARet; called every scan, including FALSE. |
| r11 | NORMAL SensorFault | `((a0 AND a1) OR (b0 AND b1))` | Both opposing sensors being TRUE indicates a fault. |
| r12 | NORMAL Timeout | `(StepAExtTimer.Q OR StepBExtTimer.Q OR StepBRetTimer.Q OR StepARetTimer.Q)` | Combine the 5 s timeout conditions for each step. |
| r13 | RESET Alarm | `(ResetPulse AND Idle AND Healthy AND a0 AND b0 AND NOT SensorFault AND NOT StartPB)` | Reset the fault when home positions are confirmed and Start is released. |
| r14 | SET Alarm | `(Timeout OR SensorFault OR NOT PressureOK)` | Latch Alarm; faults take priority over Reset. |
| r15 | NORMAL Enabled | `(Healthy AND NOT Alarm)` | Enable step transitions when healthy and fault-free (holding Reset during operation does not stall the step). |
| r16 | NORMAL Go1 | `(Idle AND Enabled AND (StartPulse AND a0 AND b0) AND NOT ResetPB)` | Latch transition Idle → StepAExt. Do not start while Reset is pressed. |
| r17 | NORMAL Go2 | `(StepAExt AND Enabled AND a1)` | Latch transition StepAExt → StepBExt. |
| r18 | NORMAL Go3 | `(StepBExt AND Enabled AND b1)` | Latch transition StepBExt → StepBRet. |
| r19 | NORMAL Go4 | `(StepBRet AND Enabled AND b0)` | Latch transition StepBRet → StepARet. |
| r20 | NORMAL Go5 | `(StepARet AND Enabled AND (a0 AND b0 AND CycleMode))` | Latch transition StepARet → StepAExt. |
| r21 | NORMAL Go6 | `(StepARet AND Enabled AND (a0 AND b0 AND NOT CycleMode))` | Latch transition StepARet → Idle. |
| r22 | SET StepAExt | `Go1` | SET next step StepAExt. |
| r23 | RESET Idle | `Go1` | RST previous step Idle. |
| r24 | SET StepBExt | `Go2` | SET next step StepBExt. |
| r25 | RESET StepAExt | `Go2` | RST previous step StepAExt. |
| r26 | SET StepBRet | `Go3` | SET next step StepBRet. |
| r27 | RESET StepBExt | `Go3` | RST previous step StepBExt. |
| r28 | SET StepARet | `Go4` | SET next step StepARet. |
| r29 | RESET StepBRet | `Go4` | RST the preceding StepBRet step. |
| r30 | SET StepAExt | `Go5` | SET the step after StepAExt. |
| r31 | RESET StepARet | `Go5` | RST the preceding StepARet step. |
| r32 | SET Idle | `Go6` | SET the step after Idle. |
| r33 | RESET StepARet | `Go6` | RST the preceding StepARet step. |
| r34 | NORMAL Abort | `(NOT Healthy OR Alarm)` | Priority stop/fault after all step transitions. |
| r35 | SET Idle | `Abort` | Return to Idle on Abort. |
| r36 | RESET StepAExt | `Abort` | Cancel StepAExt on Abort. |
| r37 | RESET StepBExt | `Abort` | Cancel StepBExt on Abort. |
| r38 | RESET StepBRet | `Abort` | Cancel StepBRet on Abort. |
| r39 | RESET StepARet | `Abort` | Cancel StepARet on Abort. |
| r40 | NORMAL A_Ext | `(Healthy AND NOT Alarm AND StepAExt AND NOT A_Ret)` | A_Ext command with NC interlock against A_Ret. |
| r41 | NORMAL A_Ret | `(Healthy AND NOT Alarm AND StepARet AND NOT A_Ext)` | A_Ret command with NC interlock against A_Ext. |
| r42 | NORMAL B_Ext | `(Healthy AND NOT Alarm AND StepBExt AND NOT B_Ret)` | B_Ext command with NC interlock against B_Ret. |
| r43 | NORMAL B_Ret | `(Healthy AND NOT Alarm AND StepBRet AND NOT B_Ext)` | B_Ret command with NC interlock against B_Ext. |
| r44 | NORMAL Initialized | `(Initialized OR NOT Initialized)` | Marks completion of the initialization scan. |

## Wiring, safety, and limitations

- Internal application design for training and demonstration rigs; software_checked, not yet tested in an IDE/on a real PLC.
- StopOK and protective OK signals are TRUE when healthy. Stop clears all commands and returns to Idle in the current scan.
- Cold start is non-retentive; the first scan ignores Start. If Start is held at power-up, release and press it again.
- Start/Reset edges are generated using previous-scan memory bits. Reset is allowed only in Idle, with Start released and the home sensors valid.
- Latch all transition conditions before SET/RST: at most one normal transition per scan. One-hot is checked at the end of the scan, not between the two SET/RST rungs.
- Timer is called before step transitions: it starts in the scan after step entry. The first TRUE observation is t=0; timeout takes priority over the sensor if Q is TRUE in the same scan.
- E-Stop is an independent hardwired safety circuit. Hardwired interlocking and mechanical state verification are mandatory when integrating real loads.
- A dual-coil valve must have a suitable neutral state when both coils are OFF. A 5/2 bistable valve may continue moving when coil power is lost. OFF does not prove that it has stopped or returned to home.
- Stop selects immediate stopping, without completing the cycle or automatically retracting the cylinders. Return to a0/b0 using a separate recovery procedure, then press Start. Do not use this template as a safety homing function.
- CycleMode is evaluated only at the end of A− and does not start from Idle. Target sensors are level-based and do not detect every single stuck-ON fault.
- The interlock reads outputs from the previous scan and may create one OFF scan before reversing direction. It does not guarantee the mechanical valve release time.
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

`python tools/ladder_ir.py export 30_templates/G03_sequence/pneumatic_sequence/program.ladder.json --out 30_templates/G03_sequence/pneumatic_sequence`

## Testing

18 cases, 410 scans per model, 17 invariants per scan. ST and IL compare every BOOL/Q. One-hot requires at least one active step and prohibits any pair of steps from being TRUE simultaneously.

- Single cycle A+ B+ B− A−, with the two B coils never ON simultaneously during reversal
- Run two consecutive cycles, then disable CycleMode at the end of the cycle
- Stop at StepAExt and keep Start held through recovery
- StepAExt timeout 5 s at the 4.9/5.0 s boundary
- Stop at StepBExt and keep Start held through recovery
- StepBExt timeout 5 s at the 4.9/5.0 s boundary
- Stop at StepBRet and keep Start held through recovery
- StepBRet timeout 5 s at the 4.9/5.0 s boundary
- Stop at StepARet and keep Start held through recovery
- StepARet timeout 5 s at the 4.9/5.0 s boundary
- Cold start with Start held does not run. Stop takes priority over Start.
- Start without the home position is blocked, and CycleMode does not start automatically.
- Conflicting a1 sensor signals and Reset while the fault remains active
- Conflicting b1 sensor signals and Reset while the fault remains active
- Pressure loss during B+. Holding Reset before the fault does not clear the fault automatically.
- Holding Reset while running does not stall the sequence. Reset+Start at Idle does not start (added S35 after review)
- Target sensor activates on the exact timeout scan. Fault takes priority.
- Stop coincides with a step-transition sensor signal

`python tools/evaluate_templates.py --group G03_sequence --only pneumatic_sequence --no-report`

`powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\pneumatic_sequence -Expected 1 -ReportPath tracking\template_xml_validation_one.json`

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

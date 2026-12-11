# Trash rack screen cleaner

trash_rack_screen_cleaner · phase 6.10 · core_scan_v1 · software_checked

## Use cases

Wastewater treatment training rig controlling a trash rack rake and a debris conveyor. Based on the trash rack example in Lessons In Industrial Instrumentation, PLC Handbook and the jam_watchdog, auto_manual_mode, motor_dol_fault_hmi, pump_station_pid_vfd templates.

## Variables and FX3U mapping + S7-1200

Proposed addresses for the training rig; check against the CPU, modules and memory areas in use.

| Variable | FX3U | S7-1200 | Description |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Emergency stop healthy |
| StopOK | X001 | I0.1 | Stop healthy |
| BeltOverloadOK | X002 | I0.2 | Conveyor overload protection healthy |
| RakeOverloadOK | X003 | I0.3 | Rake overload protection healthy |
| SelHand | X004 | I0.4 | Select Hand |
| SelAuto | X005 | I0.5 | Select Auto |
| ResetPB | X006 | I0.6 | Reset button |
| DiffHigh | X007 | I0.7 | High level or pressure differential |
| BeltFB | X010 | I1.0 | Conveyor running feedback |
| StrokeSensor | X011 | I1.1 | Rake stroke pulse |
| HandBelt | X012 | I1.2 | Conveyor hold-to-run button |
| HandRake | X013 | I1.3 | Rake hold-to-run button |
| BeltCmd | Y000 | Q0.0 | Conveyor contactor command |
| RakeCmd | Y001 | Q0.1 | Rake contactor command |
| Horn | Y002 | Q0.2 | Fault horn |
| FaultLamp | Y003 | Q0.3 | Fault lamp |
| ClogAlarm | Y004 | Q0.4 | Screen clog lamp |
| AutoLamp | Y005 | Q0.5 | Auto selection lamp |
| HandLamp | Y006 | Q0.6 | Hand selection lamp |
| HandMode | M0 | M0.0 | Hand valid |
| AutoMode | M1 | M0.1 | Auto valid |
| Healthy | M2 | M0.2 | Overall protection healthy |
| ResetRise | M3 | M0.3 | Reset edge |
| PrevReset | M4 | M0.4 | Reset memory |
| StrokeRise | M5 | M0.5 | Stroke edge |
| PrevStroke | M6 | M0.6 | Stroke memory |
| FaultCause | M7 | M0.7 | Fault cause |
| ResetAllowed | M8 | M1.0 | Fault reset condition |
| Fault | M9 | M1.1 | Latched fault |
| MasterEnable | M10 | M1.2 | Logic enable |
| Finish | M11 | M1.3 | Cycle completion pulse |
| Clogged | M12 | M1.4 | Clog latch |
| AutoPermit | M13 | M1.5 | Auto enable |
| StartCycle | M14 | M1.6 | Cycle start pulse |
| ToRake | M15 | M1.7 | Transition to raking |
| ToPost | M16 | M2.0 | Transition to discharge |
| PrePhase | M17 | M2.1 | Pre-conveyor phase |
| RakePhase | M18 | M2.2 | Raking phase |
| PostPhase | M19 | M2.3 | Discharge phase |
| HandArmed | M20 | M2.4 | Hand button released |
| PickupTimer | T0 | instance TON | 5 s feedback monitoring |
| NoPulseTimer | T1 | instance TON | 20 s missing-pulse monitoring |
| RakeTimeout | T2 | instance TON | 30 s Auto raking timeout |
| PreTimer | T3 | instance TON | 3 s pre-delay |
| PostTimer | T4 | instance TON | 10 s discharge run |
| DiffTimer | T5 | instance TON | 5 s differential-level filtering |
| IntervalTimer | T6 | instance TON | 30 s test-rig interval timer |
| StrokeCount | C0 | instance CTU | Stroke counter PV=2 |
| ClogCount | C1 | instance CTU | Clog-cycle counter PV=4 |

## Operation

- Off when both selectors are OFF. Both selectors ON also inhibit the logic. The Auto and Hand lamps indicate the valid mode.
- Auto starts when DiffHigh remains ON continuously for 5 s or the idle interval timer reaches 30 s on the test rig. The actual interval is 30 minutes, with a shortening factor of 60. Other timers remain unchanged. The interval timer restarts when idle after a cycle or when the Auto condition is lost.
- Run the conveyor first, wait for BeltFB to remain ON continuously for 3 s, then run the rake. If no feedback is received within 5 s after the conveyor command is issued, Fault is latched.
- CTU counts two rising edges of StrokeSensor during the Auto raking phase. A sensor that remains ON or was already ON before raking does not generate an additional count. When N=2 is reached, stop raking, run the conveyor for discharge for 10 s, then stop it.
- A missing stroke edge for 20 s while raking is commanded, total Auto raking time reaching 30 s, an overload, loss of EStopOK, or loss of BeltFB while raking is running each latches Fault. Timeout takes priority when it coincides with a completion edge. Fault activates the buzzer and fault lamp and cuts power to both loads. Loss of StopOK cuts power without separately latching Fault.
- If DiffHigh remains ON when a cycle completes successfully, the clog counter increments. After the initial cycle and three retries (PV=4), ClogAlarm latches and inhibits Auto. The counter resets when DiffHigh is OFF, Auto is exited, or MasterEnable is lost. The clog alarm is separate from Fault and does not activate the fault buzzer.
- Hand mode requires both buttons to be released while the system is healthy before manual operation is enabled. Hold HandBelt to run the conveyor. Hold HandRake as well, with BeltFB ON, to run the rake. Releasing HandBelt removes both commands. Hand operation is permitted during a clog alarm. All other protections remain active.
- Reset is triggered on a rising edge and is permitted only when both selectors are OFF, EStopOK, StopOK, and both OverloadOK signals are healthy, and BeltFB is OFF. Clog reset additionally requires DiffHigh to be OFF. Holding Reset inhibits MasterEnable. After Stop, Auto can start a new cycle when the timing conditions are met.

## Sequence/states

| Rung | Function |
|---|---|
| r1-r7 | Mode selection, healthy protection signals, Reset and stroke edges |
| r8-r14 | Previous-scan command monitoring, Fault latching, Reset and MCR |
| r15-r20 | Pre/post timers, stroke counting, completion, clog counting and latching |
| r21-r26 | Auto enable, request timing and phase transitions |
| r27-r29 | PrePhase, RakePhase and PostPhase are mutually exclusive. All three OFF indicates Idle |
| r30-r37 | Hand enable, command outputs and indicators |

## Safety

MasterEnable is the logic MCR gate. Emergency stop, energy isolation, overload protection, and mechanical protection must have independent hardwired circuits based on the risk assessment. A standard PLC and contactor feedback are intended for learning, control, and monitoring. Stop has priority. Raking requires both the conveyor command and conveyor feedback. Both motors must run simultaneously during the raking phase. The three Auto phases are mutually exclusive. Loss of a run condition or a mode change cancels the current cycle.

## Design additions beyond the textbook

The book describes PLC sequence control for a self-cleaning screen, motors, level/pressure sensors, manual override, and timer/counter/sequencer functions. The PLC Handbook covers motor starting and overload protection. The book does not provide a complete Ladder program for this template. The rung structure, Off/Hand/Auto modes, 5/3/10/20/30 s presets, shortened interval timer, N=2, three retries, feedback interlock, Reset conditions, latched fault, clog alarm, and indicators are additional design elements based on the assignment and test-rig assumptions.

## Assumptions

- DiffHigh is an independent differential-level/pressure switch or comparator signal. The physical threshold is defined by the designer.
- OK signals are TRUE when healthy. BeltFB indicates the running state independently of the command. StrokeSensor must remain ON and OFF long enough for the PLC to detect edges. It does not replace a high-speed counter.
- Cold start is non-retentive. A missing protection signal at cold start may latch Fault. If the physical selector remains in Auto, an automatic request may start after the preset interval. Provide an anti-restart arrangement outside the PLC if required by the risk assessment.
- Scan test is 100 ms. TON sets t=0 on the first scan in which IN is TRUE. Monitoring timers read the command/phase from the previous scan and may be delayed by one scan at startup or during a phase transition. PreTimer starts timing when PrePhase has BeltFB.
- N=2 and PV=4 are constants in the IR. When N is changed, reassess the timeout and repeat testing. The 30 s total Auto timeout is independent of the 20 s watchdog. Hand mode uses the missing-pulse watchdog and has no limit on the total button hold time.

## Testing

Actual results on the library model, with a 100 ms scan:

| Command | Result |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json --out 30_templates/G10_textbook_projects/trash_rack_screen_cleaner` | EXPORTED; re-export after LF normalization, SHA-256 of all four files unchanged |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only trash_rack_screen_cleaner --no-report` | 42 checks passed, 1 template |
| `python tools/plc_validate.py --template trash_rack_screen_cleaner` | valid=true, ok=true, 21/21 test cases passed |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json` | 0 error, 0 warning, 7 info L011 |
| `python tools/mutate_templates.py --group G10_textbook_projects --only trash_rack_screen_cleaner --all --targets ".*"` | 35/40 mutants killed, 5 equivalent |

31 invariants; 21 test cases cover modes, thresholds and timing, edge counting, overload, feedback loss, timeout, emergency stop, Reset, clog alarm, and boundary-case mode changes.

All 7 info L011 messages are intentional: r4 reads PrevReset before r5; r6 reads PrevStroke before r7 to detect an edge; r8 reads BeltCmd before r31; r9 reads RakeCmd before r32 to monitor the previous scan command; r10 reads RakePhase before r28; r15 reads PrePhase before r27; and r16 reads PostPhase before r29 to time and transition phases based on the previous scan state.

The five remaining mutants are equivalent under scan order (the tool uses 0-based indexing):

| Mutant | Reason |
|---|---|
| 17 Finish -PostPhase (r18) | PostTimer.Q from r16 is TRUE only while PostPhase is TRUE. No rung has written PostPhase before r18. |
| 23 StartCycle -AutoPermit (r24) | DiffTimer.Q and IntervalTimer.Q are updated at r22-r23 with IN dependent on AutoPermit. When AutoPermit is lost, both Q values are FALSE before r24. |
| 24 ToRake -PrePhase (r25) | PreTimer.Q at r15 requires PrePhase to be TRUE. PrePhase has not been written before r25. |
| 24 ToRake -BeltFB (r25) | PreTimer.Q at r15 also requires BeltFB to be TRUE in the same scan. |
| 31 RakeCmd -MasterEnable (r32) | BeltCmd has already been updated at r31 and is TRUE only if MasterEnable is TRUE. |

The mutation tool only considers multi-branch conditions/contacts that can be validly removed within its implementation scope. The 35/40 result does not represent every type of program fault.

## Sources

- 22256a8f4e25, PDF pages 795-796, section 12.1; pages 851-853, 856-857, section 12.4. Lessons In Industrial Instrumentation v2.33, Kuphaldt, CC BY.
- 6a68d631c972, trang PDF 43-45. PLC Handbook, AutomationDirect.
- 42ccf0ec3a21, PDF pages 90-109, 185-204. FX3U devices, timer, counter and logic instructions.
- 2858fe1bb0a9, PDF pages 81-91, 201-211. S7-1200 memory areas, TON, CTU.
- 31932c6bc71b, PDF pages 1382-1383, 1393-1394. FX5 CTU and TON.
- 63b123cc9026, PDF pages 39-41. IEC CTU and TON.

## Limitations

The template has only been tested using the library's ST-subset and FX3U IL-subset models. It has not been imported/compiled in the vendor IDE, run on a real PLC or tested with a motor, water flow, sensors and contactor delays. Before use on a training rig, verify addresses, timings, non-retentive configuration and independent protection circuits.

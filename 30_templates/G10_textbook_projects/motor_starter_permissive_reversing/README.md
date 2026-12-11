# Reversing motor starter with permissive chain and warning

`motor_starter_permissive_reversing` · phase 6.10 · `core_scan_v1` · `software_checked`

## Use cases

Three-phase motor training rig with two reversing contactors. Based on G01 `forward_reverse` and G09 `motor_dol_fault_hmi`, with an added permissive chain, coast-down and warning before issuing the command.

## Variables and FX3U mapping + S7-1200

All addresses are suggestions. Non-retentive BOOL, separate TON instances. X/Y use octal addressing.

| Variable | FX3U | S7-1200 | Description |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Emergency stop healthy |
| StopOK | X001 | I0.1 | Stop healthy |
| OverloadOK | X002 | I0.2 | Overload healthy |
| CBOK | X003 | I0.3 | Circuit breaker closed |
| FwdPB | X004 | I0.4 | Local forward Start |
| RevPB | X005 | I0.5 | Local reverse Start |
| ResetPB | X006 | I0.6 | Fault Reset |
| RemoteSelect | X007 | I0.7 | Select HMI |
| FwdFeedback | X010 | I1.0 | Forward contactor feedback |
| RevFeedback | X011 | I1.1 | Reverse contactor feedback |
| HMI_Fwd | X012 | M10.0 | HMI forward pulse |
| HMI_Rev | X013 | M10.1 | HMI reverse pulse |
| HMI_Stop | X014 | M10.2 | HMI stop pulse |
| KM_Fwd | Y000 | Q0.0 | Forward contactor command |
| KM_Rev | Y001 | Q0.1 | Reverse contactor command |
| Buzzer | Y002 | Q0.2 | Pre-start warning buzzer |
| RunLamp | Y003 | Q0.3 | Confirmed run indicator |
| StopLamp | Y004 | Q0.4 | Contactor released indicator |
| AlarmLamp | Y005 | Q0.5 | Latched fault indicator |
| Released | M0 | M0.0 | All Start commands released |
| StartArmed | M1 | M0.1 | Start release detected |
| SelectedFwd | M2 | M0.2 | Forward command from selected control source |
| SelectedRev | M3 | M0.3 | Reverse command from selected control source |
| FwdPulse | M4 | M0.4 | Forward rising edge |
| RevPulse | M5 | M0.5 | Reverse rising edge |
| ModeChanged | M6 | M0.6 | Control source changed |
| StopRequest | M7 | M0.7 | Stop request |
| Healthy | M8 | M1.0 | Protection healthy |
| ResetAllowed | M9 | M1.1 | Valid Reset edge |
| Fault | M10 | M1.2 | Latched fault |
| MasterEnable | M11 | M1.3 | Logic enable |
| FwdRequest | M12 | M1.4 | Forward run session latch |
| RevRequest | M13 | M1.5 | Reverse run session latch |
| CoastActive | M14 | M1.6 | coast wait interlock while no command is active |
| Ready | M15 | M1.7 | Ready to accept Start |
| PrevFwd | M16 | M2.0 | Previous forward command memory |
| PrevRev | M17 | M2.1 | Previous reverse command memory |
| PrevReset | M18 | M2.2 | Previous Reset memory |
| PrevMode | M19 | M2.3 | Previous control authority memory |
| IdleForStart | M20 | M2.4 | Previous run session ended and coast time elapsed |
| CoastTimer | T0 | Dedicated DB instance | Continuous idle for 5 s |
| FwdPickup | T1 | Dedicated DB instance | Forward pickup monitoring for 1 s |
| RevPickup | T2 | Dedicated DB instance | Reverse pickup monitoring for 1 s |
| FwdDropout | T3 | Dedicated DB instance | Forward dropout monitoring for 1 s |
| RevDropout | T4 | Dedicated DB instance | Reverse dropout monitoring for 1 s |
| AlarmTimer | T5 | Dedicated DB instance | Pre-start warning for 3 s |

## Operation

At power-up, release all Start buttons and wait a full 5 s with both contactor commands and feedback signals OFF. Ready lights up when the conditions are met. Select Local or Remote and generate a forward or reverse Start edge. Simultaneous Start commands are rejected. The request is latched after the button is released. The buzzer turns on for 3 s before the corresponding contactor is energized. RunLamp indicates that the command and feedback are both ON. StopLamp indicates that both the command and feedback are OFF; it does not confirm that the shaft is stationary.

Physical Stop always has priority; HMI Stop is effective in Remote. Changing control authority or Reset cancels the active run session. An opposite-direction command during operation is not queued. To reverse direction, stop, wait for both feedback signals to drop out and the full 5 s to elapse, then generate a new Start edge. If the button is held through the waiting period, release it and press it again.

## Sequence and states

| Rung | Function |
|---|---|
| r01-r07 | Start release, control authority selection, Start edges, control authority change detection |
| r08-r09 | Stop priority and protection chain |
| r10 | 5 s coast TON when both commands and feedback signals are OFF |
| r11-r14 | Four TON timers monitoring pickup/dropout, 1 s per direction |
| r15-r17 | Valid Reset, latched fault, MasterEnable |
| r17a-r19 | Verify that the previous run session has ended and latch exactly one direction |
| r20-r22 | 3 s warning TON, contactor energization and cross-interlocking |
| r23-r28 | Buzzer, run/stop/fault lamps, coast status and Ready |
| r29-r32 | Store edge and control authority states for the next scan |

If feedback is missing 1 s after the command is issued or remains ON 1 s after the command is removed, Fault latches and both loads are de-energized. Both feedback signals ON simultaneously or loss of E-stop/overload/CB protection latches the fault immediately. Reset requires a rising edge, healthy protection, StopOK, all Start buttons released, and both previous-scan commands and feedback signals OFF. After Reset, a new Start command and the full coast interval are still required.

## Safety

This template is intended for training and training rigs only. An independent hardwired circuit must remove control power when an emergency stop or protective device is actuated. The two reversing contactors must have a mechanical interlock and an electrical interlock using the opposite contactor's NC auxiliary contact wired in series with the coil circuit. The OK signals and PLC feedback are used for monitoring; MasterEnable, the coast time and software cross-interlocking are not certified safety functions. Select protection and actual stopping time based on the risk assessment, load characteristics and equipment.

## Design additions beyond the textbook

The textbook describes the principles of contactors, protection, reversing, permissive logic, latching and pre-start warning. The template implements custom 5 s, 3 s and 1 s TON timers to meet the exercise requirements, coast waiting even at cold start, pickup and dropout monitoring, latched faults, Reset conditions, Stop priority, Local/Remote control authority selection, simultaneous-command prevention, automatic restart prevention and status lamps. IdleForStart is calculated before the run session is updated to avoid reusing the warning time from the session just canceled. The template does not attribute these time values to the textbook.

## Assumptions

Ideal test cycle: 100 ms. TON starts on the scan in which its condition becomes TRUE; the watchdog reads the previous-scan command, so command changes are reflected with a maximum delay of one scan in the model. Coast is timed while both commands and feedback signals remain OFF continuously; actual speed is not measured. HMI issues a pulse lasting at least one scan, and only one Start source is selected. X012-X014 are inputs representing the HMI in the training rig IL. All variables and timers are non-retentive across cold start.

## Testing

Run from the repo root, with `P=30_templates/G10_textbook_projects/motor_starter_permissive_reversing` (replace P with the actual path in the commands):

| Command | Actual result |
|---|---|
| `python tools/ladder_ir.py validate P/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export P/program.ladder.json --out P` | EXPORTED; LF normalized and re-exported, SHA-256 unchanged for all 4 files |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only motor_starter_permissive_reversing --no-report` | 56 checks passed, 1 template |
| `python tools/plc_validate.py --template motor_starter_permissive_reversing` | ok true, 35/35 cases passed |
| `python tools/plc_lint.py P/program.ladder.json` | 0 error, 0 warning, 8 info L011 |
| `python tools/mutate_templates.py --group G10_textbook_projects --only motor_starter_permissive_reversing --all --targets ".*"` | 63/70 mutants detected, 7 equivalent |

33 rungs, 35 cases and 29 invariants. Tests run both the ST-subset and FX3U IL-subset models at a 100 ms cycle time. The L011 info messages are intentional: r05-r07 and r15 read the previous-scan edge/control authority memory; r10-r15 and r18-r21 read the contactor command image before it is updated; r17a and r18 read the run session before the requests are updated.

Contacts corresponding to equivalent mutants are retained to explicitly show permissive logic and cross-interlocking. Reasons for each rung, considering states reachable from cold start and removal of only one contact:

| Rung | Removed contact | Reason for equivalence |
|---|---|---|
| r17 | Healthy | r16 latches Fault as soon as any of EStopOK, OverloadOK or CBOK is FALSE; r15 allows Reset only when Healthy is TRUE. Therefore, NOT Fault implies Healthy. |
| r18 | NOT RevRequest | r17a allows a new run session only when both previous requests are OFF; the forward latch branch exists only from a previous forward run session, in which case the reverse run session is OFF. |
| r19 | NOT FwdRequest | r17a blocks a new run session while a previous run session is active; if r18 has just created a forward run session, SelectedRev is OFF, so RevPulse cannot occur simultaneously. A latched reverse run session also prevents r18 from creating a forward run session. |
| r21 | NOT KM_Rev | r18 and r17a prevent a forward run session from being created while the reverse run session remains active or the coast interval has not elapsed; when the forward run session is latched, there is no reverse command from the previous scan. |
| r22 | RevRequest | r20 has Q TRUE only if a run session is active; for a forward run session, r21 has already turned on KM_Fwd, and the NOT KM_Fwd contact blocks r22. If both run sessions are OFF, Q is FALSE. |
| r22 | NOT KM_Fwd | The two requests are mutually exclusive, and r21 executes before r22; RevRequest TRUE implies FwdRequest FALSE and KM_Fwd is already OFF. |
| r28 | StartArmed | Released TRUE is a condition for Ready; r02 has already set StartArmed TRUE in that same scan. |

Mutation only removes contacts from action conditions using the existing tool; it does not cover structural or timer preset mutations. Timing boundary cases test the 5 s, 3 s and 1 s TON timers separately.

## Sources

- `6a68d631c972` PLC Handbook, PDF 43-45: contactor, overload, reversing kit, permissive MOTOR_COASTING/MOTOR_STOP_BTN/REVERSE_ACTIVE/OVERLOAD_STATUS/CB_STATUS, latching, E-stop and warning.
- `22256a8f4e25` Lessons In Industrial Instrumentation v2.33, PDF 747, 757-762, 767-773: section 10.4, protection, on/off, latching, reversing and remote control.
- `42ccf0ec3a21` PDF 90-103, 185-204; `31932c6bc71b` PDF 55-56, 138-139; `2858fe1bb0a9` PDF 81-91, 201-206; `63b123cc9026` PDF 40-41: memory areas, contact/coil and TON. See vendor_project.md.

## Limitations

Import/compile in the IDE, physical PLC, I/O, contactor dropout time and actual mechanical stopping time have not been verified. There is no speed sensor or safety circuit integrity check.

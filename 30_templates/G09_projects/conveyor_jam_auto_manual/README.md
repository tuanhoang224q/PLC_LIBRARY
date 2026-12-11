# Single-zone Auto/Manual conveyor with jam monitoring

`conveyor_jam_auto_manual` · phase 6.9 · `core_scan_v1` · `software_checked`

## Use cases

Learn to program a single-zone conveyor on a training rig. Based on the description and I/O table of Project_01_Conveyor (MIT), G08 template `pump_duty_standby` (monitoring, fault latching), and G03 `step_sequence` (processing sequence).

## Variables and mapping

| Variable | FX3U | S7-1200 | Description |
|---|---|---|---|
| StartPB | X000 | I0.0 | Start NO, hold to run in Manual |
| StopOK | X001 | I0.1 | Stop NC, TRUE when healthy |
| EStopOK | X002 | I0.2 | Emergency stop NC, TRUE when healthy |
| ResetPB | X003 | I0.3 | Fault reset button NO |
| ModeAuto | X004 | I0.4 | TRUE selects Auto |
| EntrySensor | X005 | I0.5 | Incoming item present |
| ExitSensor | X006 | I0.6 | Confirms item exit |
| JamOK | X007 | I0.7 | NC, TRUE when healthy |
| MotorCmd | Y000 | Q0.0 | Motor run command |
| RunLamp | Y001 | Q0.1 | Run command indicator |
| AlarmLamp | Y002 | Q0.2 | Fault/emergency stop indicator |
| AutoLamp | Y003 | Q0.3 | Auto selection indicator |
| MasterEnable | M0 | M0.0 | Control enable |
| RunLatch | M1 | M0.1 | Session latch/seal-in |
| Fault | M2 | M0.2 | Latched aggregate fault |
| AutoRunCmd | M3 | M0.5 | Transfer status |
| ModeChanged | M4 | M2.0 | Mode change |
| PrevModeAuto | M5 | M2.1 | Previous scan mode |
| StartReleased | M6 | M2.2 | Start released |
| ResetReleased | M7 | M2.3 | Reset released |
| StartPulse | M8 | M2.4 | Start edge |
| ResetPulse | M9 | M2.5 | Reset edge |
| ResetAllowed | M10 | M2.6 | Fault clearing condition |
| RunRequest | M11 | M2.7 | Session request |
| AutoDemand | M12 | M3.0 | Transfer request |
| TimeoutFault | M13 | M3.1 | Latched timeout fault |
| EntryConsumed | M14 | M3.2 | Item accepted at entry |
| JamTimer | T0 | DB1 | TON 3 s |
| AutoTimeout | T1 | DB2 | TON 15 s |

## Operation

- MCR logic MasterEnable = StopOK AND EStopOK. A fresh Start press latches the session; Stop, EStop, a fault, a mode change or holding Reset cancels the session.
- Manual: hold Start to run, release Start to stop; the session remains enabled. Press again to run.
- Auto: after Start, an item at EntrySensor initiates transfer if ExitSensor is clear. Running continues after the item leaves EntrySensor. Stop when ExitSensor confirms. If EntrySensor remains active, wait for it to clear before accepting a new item.
- Loss of JamOK for 3 s continuously generates Fault even when stopped. AutoDemand lasting 15 s generates TimeoutFault and Fault. ExitSensor on the boundary scan takes priority to complete the transfer.
- Clear faults with a fresh Reset edge when MCR and JamOK are healthy; a timeout also requires ExitSensor confirmation. Then press Start again. Alarm stays on continuously when Fault is active or EStop is lost; RunLamp follows MotorCmd, AutoLamp follows ModeAuto.

## Sequence/states

| Rung | Processing |
|---|---|
| r01-r05 | MCR, mode change, Start/Reset edges, Reset conditions |
| r06-r09 | Jam monitoring, session and transfer requests, transfer TON |
| r10-r14 | Fault latching, session cancellation on fault, transfer holding, entry detection |
| r15-r18 | Motor and lamp commands |
| r19-r21 | Save states for the next scan |

## Safety

Training template, not a safety PLC program. Emergency stop and overload protection require independent hardwired circuits. MasterEnable is only a logic enable. A mode change cuts MotorCmd in the detection scan and requires Start to be released and pressed again; actual deceleration is handled by suitable hardware. Cold start is non-retentive; held Start/Reset does not generate an edge.

## Differences from the original

- Resolves the Manual hold-button and SET/RST descriptions in the PDF by using a hold-to-run command.
- MCR also checks StopOK; the previous command is not retained on a mode change, emergency stop or fault.
- Loss of JamOK is monitored continuously, not only while the motor is running. Timeout generates a latched fault instead of merely stopping transfer.
- Reset requires healthy conditions and a fresh edge; repeat acceptance is prevented while EntrySensor remains active.
- Removes the auxiliary mode bit and EStopAck from the original; Alarm stays on continuously because there is no independent acknowledgment button.

## Assumptions

Single-zone training rig, one item at a time; no queuing. The exit sensor is TRUE upon confirmation. On timeout, the operator checks and restores the system to the exit confirmation condition before Reset. The timer instances are non-retentive. Simulation scan is 100 ms.

## Testing

Run from the repo root:

| Command | Result |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json --out 30_templates/G09_projects/conveyor_jam_auto_manual` | EXPORTED |
| `python tools/evaluate_templates.py --group G09_projects --only conveyor_jam_auto_manual --no-report` | 32 checks passed |
| `python tools/plc_validate.py --template conveyor_jam_auto_manual` | ok true, 15/15 cases passed |
| `python tools/plc_lint.py 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json` | 0 error, 0 warning, 8 intentional info L011 |
| `python tools/mutate_templates.py --group G09_projects --only conveyor_jam_auto_manual --all --targets ".*"` | 14/14 mutations detected |

17 invariants; 100 ms scan simulation covering Manual, Auto, Stop, EStop, Reset, mode changes, cold start, timeout and timing boundaries. Two exports using the same exporter with LF output policy produced byte-identical results in all 4 files. On Windows, the CLI writes CRLF by default; the exporter was run again with LF newlines, with no manual edits to the exported files.

## Sources

- Project_01_Conveyor: `316d537c3afb`, page 1 (PDF), README in the same source directory, MIT.
- FX3U: `42ccf0ec3a21`, trang 90-103, 185-203.
- FX5: `31932c6bc71b`, trang 138-140.
- S7-1200: `2858fe1bb0a9`, trang 82-89, 201-206.
- IEC: `63b123cc9026`, trang 40-41.

## Limitations

Only the software model has been verified; PLC download, mechanical stopping time, contactor feedback, actual power loss and compilation in GX Works, TIA Portal, CODESYS have yet to be verified.

# Conveyor jam monitoring with an 8 s watchdog

`jam_watchdog` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Products pass the sensor on the conveyor with less than 8 s between edges.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Start pushbutton |
| StopOK | BOOL | Input | X001 | TRUE when healthy |
| PartSensor | BOOL | Input | X002 | Product sensor |
| AckPB | BOOL | Input | X003 | Fault acknowledgement pushbutton |
| ConveyorRun | BOOL | Output | Y000 | Run command |
| JamAlarm | BOOL | Output | Y001 | Latched fault alarm |
| StartPulse | BOOL | Internal | M0 | Start rising edge |
| StartPrev | BOOL | Internal | M1 | Start in the previous scan |
| AckPulse | BOOL | Internal | M2 | Ack rising edge |
| AckPrev | BOOL | Internal | M3 | Ack in the previous scan |
| SensorChanged | BOOL | Internal | M4 | Rising or falling edge |
| SensorPrev | BOOL | Internal | M5 | Sensor state in the previous scan |
| RunRequest | BOOL | Internal | M6 | Command before watchdog |
| Watchdog | TON | Timer | T0 | 8 s |

## Operation
- Start rising edge starts operation and latches the run command; loss of StopOK stops operation. Simultaneous Start and Ack is inhibited; Ack does not stop a healthy running machine.
- Rising or falling edge of PartSensor resets the watchdog. After 8 s, SET JamAlarm and turn off ConveyorRun in the same scan.
- Ack rising edge clears the fault only when stopped, Start is released, and StopOK is healthy.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Start rising edge. |
| r2 | OUT StartPrev | `StartPB` | Store Start. |
| r3 | OUT AckPulse | `(AckPB AND NOT AckPrev)` | Rising edge of Ack. |
| r4 | OUT AckPrev | `AckPB` | Store Ack. |
| r5 | OUT SensorChanged | `((PartSensor AND NOT SensorPrev) OR (NOT PartSensor AND SensorPrev))` | Detect both rising and falling edges. |
| r6 | OUT SensorPrev | `PartSensor` | Store sensor state after edge detection. |
| r7 | RST JamAlarm | `(AckPulse AND NOT ConveyorRun AND StopOK AND NOT StartPB)` | Clear fault when stopped, Start released, and StopOK healthy. |
| r8 | OUT RunRequest | `(StopOK AND NOT JamAlarm AND ((StartPulse AND NOT AckPB) OR ConveyorRun))` | Seal-in command, inhibit Start concurrent with Ack. |
| r9 | TON Watchdog 8000 ms | `(RunRequest AND NOT SensorChanged)` | No edge for a continuous period of 8 s. |
| r10 | SET JamAlarm | `Watchdog.Q` | Latch alarm, SET after RST. |
| r11 | OUT ConveyorRun | `(RunRequest AND NOT JamAlarm)` | Stop in the same scan that detects the fault. |

## Wiring and safety
- Stop NC feeds StopOK; overload protection and safety relay provide hardwired contactor cutoff. E-Stop outside the PLC.
- The sensor must maintain its state long enough for PLC sampling; verify product spacing and mechanical stopping time.

## Assumptions
- Internal design; monitors the run command, with no speed or contactor feedback.
- StopOK is TRUE when healthy. Ack inhibits a new Start but does not stop a healthy running conveyor; only a rising edge of Ack while stopped, with StopOK healthy and Start released, clears the fault. Release and press Start again. Start already TRUE at cold start is treated as a rising edge.
- SensorPrev is updated even when stopped; a sensor TRUE at cold start is treated as a change. Only sampled edges are detected.
- Fixed preset of 8000 ms; with a scan of 100 ms, the first TRUE scan is t=0, Q is TRUE at observation 81 (t=8 s). Alarm is not retained across power loss.
- E-Stop and overload protection use independent hardwired circuits.
- X/Y octal, M/T decimal; check the I/O configuration and CPU memory areas. Profile supports fixed presets only, with no ET/CV reading; account for actual scan and timer tick errors.
- FX3U provides LDP/LDF (42ccf0ec3a21 PDF p. 201). FX5 provides R_TRIG/F_TRIG and TON (31932c6bc71b PDF pp. 1378–1380, 1393–1394); Siemens provides R_TRIG/F_TRIG and IEC TON (2858fe1bb0a9 PDF pp. 200–204). Verify edge state at startup.

## File

| File | Contents |
|---|---|
| program.ladder.json | Source of truth; edit and re-export. |
| program.st | ST CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U cho GX Works |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | LAD networks for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/jam_watchdog/program.ladder.json --out 30_templates/G02_timer_counter/jam_watchdog`

## Testing

5 scenarios, 641 scans per model; invariants for each scan: `NOT (ConveyorRun AND NOT StopOK)`, `NOT (ConveyorRun AND JamAlarm)`.
- jam exactly at the boundary and fault acknowledgment
- rising and falling edges reset the watchdog at the boundary
- stop midway with Start held
- Ack is inhibited when Start is held or StopOK indicates a fault
- Start concurrent with Ack is inhibited; holding Ack through a jam does not automatically clear the fault

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only jam_watchdog --no-report`.
Not yet imported/compiled in GX Works, CODESYS, or TIA Portal, and not yet run on a physical PLC.

## Sources
- Application logic is an internal design; no corresponding example has been found in the repository.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 100–100 – Standard FX3U 100 ms timer, reset when the enabling condition is lost.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 102–102 – Preset K and timer accuracy.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 185–193 – LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 202–203 – ORB and ANB.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 216–217 – SET/RST bit latching and rung order.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 201–201 – LDP/LDF edge detection.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), trang PDF 1378–1380 – FX5 R_TRIG/F_TRIG.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, PDF pp. 200–200 – Siemens edge memory and R_TRIG/F_TRIG.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), PDF pp. 1393–1394 – FX5 TON and TON_10.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, PDF pp. 201–204 – Siemens IEC TON and TP.

# start_count_maintenance – Start counting and maintenance

Ladder-IR 1.1 template, profile `analog_v1`, monitors the **rising edges** of `MotorRunning` feedback. Each edge increments `TotalStarts`, `StartsSinceService` of type DINT and `WindowStarts` of type INT. When `MaxStartsPerHour` is reached within the fixed window, `StartInhibit` turns ON to block **subsequent start requests** via `StartPermit`. `ServiceDue` turns ON at the `ServiceStartInterval` threshold. No CTU/CV, retentive variables or vendor-specific edge detection instructions are used.

## I/O and Mitsubishi FX3U addresses

DINT occupies two consecutive D words, low word first. Addresses are for the training rig; the adapter must verify hardware and word assembly before use.

| Variable | Type, role | FX3U | Description |
| --- | --- | --- | --- |
| `MotorRunning` | BOOL input | X000 | Motor running feedback |
| `StopOK` | BOOL input | X001 | TRUE when the stop chain permits operation |
| `OverloadOK` | BOOL input | X002 | TRUE when no overload is present |
| `ServiceAck` | BOOL input | X003 | Maintenance acknowledge button |
| `FaultAck` | BOOL input | X004 | Acknowledge button for invalid running conditions |
| `AckAuthorized` | BOOL input | X005 | Acknowledge authorization from adapter |
| `RestoreReq` | BOOL input | X006 | Load snapshot on first scan |
| `RestoreTotal` | DINT input | D0–D1 | Saved total start count |
| `RestoreSinceService` | DINT input | D2–D3 | Start count since maintenance |
| `RestoreWindowStarts` | INT input | D4 | Start count in previous window |
| `MaxStartsPerHour` | INT input | D5 | Permitted starts per window |
| `ServiceStartInterval` | DINT input | D6–D7 | Maintenance warning threshold |
| `TotalStarts` | DINT output | D10–D11 | Total start count, saturates at DINT_MAX |
| `StartsSinceService` | DINT output | D12–D13 | Start count since last maintenance |
| `WindowStarts` | INT output | D14 | Start count within window, saturates at INT_MAX |
| `StartInhibit` | BOOL output | Y000 | Start allowance within window exhausted |
| `StartPermit` | BOOL output | Y001 | Permission to accept a **new start request** |
| `ServiceDue` | BOOL output | Y002 | Maintenance threshold reached |
| `Alarm` | BOOL output | Y003 | Running edge with invalid Stop/Overload, configuration fault or active inhibit |
| `ConfigFault` | BOOL output | Y004 | Either threshold is non-positive |
| `RestoreFault` | BOOL output | Y005 | Restore contains a negative value, latched until cold start |
| `Initialized`, `RestoreActive` | BOOL internal | M0–M1 | First-scan flags |
| `WindowOpen`, `WindowDone`, `StartEdge` | BOOL internal | M2–M4 | Window status and edge pulse |
| `ServiceAckPulse`, `FaultAckPulse` | BOOL internal | M5–M6 | Authorized acknowledge pulses |
| `PrevMotorRunning`, `PrevServiceAck`, `PrevFaultAck` | BOOL internal | M7–M9 | Previous-scan signal image |
| `WindowHalf1`, `WindowHalf2` | TON instance | T0–T1 | Two window halves, each 1800000 ms |

## Sequence, priorities and recovery

The first scan sets `Initialized` in the last rung. If `RestoreReq=TRUE`, load the three counts clamped to the non-negative range. Negative values turn ON `RestoreFault`, causing `StartPermit=FALSE`. A high `MotorRunning` signal at cold start **is not treated as a new edge**. Restore requests after the first scan are ignored. When `RestoreWindowStarts > 0`, the window reopens for a full hour from the beginning, retaining the number of starts already used, as a conservative measure when the TON phase cannot be restored. The original window duration may therefore exceed one clock hour.

During operation, the rising edge `MotorRunning AND NOT PrevMotorRunning` increments all three counts, each saturating at its type limit. The window opens on the first edge; `WindowHalf1.Q` triggers `WindowHalf2`. When both halves expire, `WindowDone` clears `WindowStarts`, closes the window and turns OFF `StartInhibit`. A subsequent new edge opens another window. This is a **fixed window starting from the first start**, not a sliding window.

After start number `MaxStartsPerHour`, `StartInhibit=TRUE` and `StartPermit=FALSE` for **new requests**. Because `MotorRunning` is status feedback, if a running edge occurs while inhibited, the template still increments the actual start count and latches `Alarm`. The external controller must check `StartPermit` **before accepting a new request**, retain the state of the accepted start and prioritize Stop/Overload on the load control path. `StartPermit` is not a running contactor hold command. When `StopOK` or `OverloadOK` is FALSE, `StartPermit` is always FALSE. The template does not automatically issue a restart command.

`Alarm` is cleared only by an **edge** of `FaultAck` with `AckAuthorized`, when the motor has stopped, Stop/Overload are healthy, `StartInhibit` has cleared and configuration/restore faults are cleared. Authorized `ServiceAck` clears `StartsSinceService` without clearing `TotalStarts`. If Ack and a MotorRunning edge occur simultaneously, Ack takes priority in clearing the maintenance counter because the clear rung follows the increment rung.

## Simulation assumptions and limitations

- Typical example `MaxStartsPerHour=6`, `ServiceStartInterval=10000`. Valid parameter ranges `MaxStartsPerHour=1..32767`, `ServiceStartInterval=1..2147483647`. DINT counts up to 2147483647 and INT up to 32767. Invalid thresholds turn ON `ConfigFault` and inhibit `StartPermit`.
- `scan_ms=60000` in the test accelerates simulation of long durations; this is a 60-second simulation step, not an actual PLC scan cycle. One FX3U TON uses a preset of 1800000 ms (18000 units of 100 ms). The two consecutive TONs and window reset are subject to scan-step error and a one-scan initialization delay. Do not use this window for precision time measurement.
- The restore interface provides only a snapshot. The adapter must store consistent, validated data outside the profile, then supply `RestoreReq` on the first scan. The snapshot does not retain the TON phase, and starts between saves may be lost on power failure. Select checkpoint frequency based on application requirements and hardware lifetime.
- Run request generation, automatic restart prevention, run command latching after permission, load cutoff on Stop/Overload and interlocking of opposing loads are handled by the external controller. E-Stop and independent hardware safety circuits are outside the library scope.

## Testing and certification level

The files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated **solely** from `program.ladder.json`. Do not manually edit generated files. `vendor_system.md` is authored separately and cites source pages.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/start_count_maintenance/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/start_count_maintenance/program.ladder.json --out 30_templates/G08_system/start_count_maintenance
python tools/evaluate_templates.py --group G08_system --only start_count_maintenance --no-report
python tools/mutate_templates.py --group G08_system --only start_count_maintenance --targets '^(RestoreActive|WindowOpen|WindowDone|StartEdge|Alarm|ServiceAckPulse|FaultAckPulse|StartInhibit|StartPermit|ServiceDue|ConfigFault|RestoreFault)$'
```

Verification level **software_checked**. GX Works, TIA Portal, CODESYS or physical PLC testing has not been performed; verify timing, scan behavior and interlock design on the target system.

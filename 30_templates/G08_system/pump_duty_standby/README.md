# Duty/standby pump alternation – `pump_duty_standby`

The template controls two pumps P1/P2 for a water-supply or pressure-maintenance bench. `DemandRun` is the combined run request from an external level/pressure controller. In normal mode, only the duty pump receives a command; the other pump is on standby. `HighDemand` allows both pumps to run, with an interval of **at least 5 seconds between the two rising edges of the start commands**.

The sole editable source is `program.ladder.json` (IR 1.1, `analog_v1`, `cold_nonretentive`). The files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated from this source by the repository exporter.

## I/O and Mitsubishi FX3U mapping

| Signal | Type | FX3U | Description |
| --- | --- | --- | --- |
| `DemandRun` | BOOL input | `X000` | Run request from level/pressure controller |
| `HighDemand` | BOOL input | `X001` | High demand, allows both pumps to run |
| `StopOK` | BOOL input | `X002` | TRUE when the run-permissive circuit is healthy |
| `Fault1` | BOOL input | `X003` | External P1 pump fault, TRUE when faulted |
| `Fault2` | BOOL input | `X004` | External P2 pump fault, TRUE when faulted |
| `Running1` | BOOL input | `X005` | Actual P1 running feedback from contactor/VFD |
| `Running2` | BOOL input | `X006` | Actual P2 running feedback |
| `Reset` | BOOL input | `X007` | Rising edge acknowledges and clears a fault lock after its cause is gone |
| `Pref1` | BOOL input | `X010` | Force P1 as duty when only this signal is TRUE |
| `Pref2` | BOOL input | `X011` | Force P2 as duty when only this signal is TRUE |
| `Pump1Cmd` | BOOL output | `Y000` | P1 run command |
| `Pump2Cmd` | BOOL output | `Y001` | P2 run command |
| `Alarm1` | BOOL output | `Y002` | Latched P1 alarm |
| `Alarm2` | BOOL output | `Y003` | Latched P2 alarm |
| `AllPumpsFailed` | BOOL output | `Y004` | Both pumps are fault-locked |
| `PrefConflict` | BOOL output | `Y005` | Both `Pref1` and `Pref2` are TRUE |

Internal bits `M0`–`M19` are fully allocated in `bindings.mitsubishi_fx3u`. In particular, `Lock1=M4`, `Lock2=M5`, `RequestActive=M9`, `ActiveDuty2=M10`, `NextDuty2=M11`, `Pump1NewStart=M14`, `Pump2NewStart=M15`. Timers are `Feedback1Timer=T0`, `Feedback2Timer=T1`, `StaggerTimer=T2`. X/Y addresses are written in octal, and M bits in decimal. Do not use the exporter-reserved area from `M7000`/`D7000` onward.

## Scan sequence

1. At cold start, all latches and timers are FALSE or 0. If `Pref1=Pref2=FALSE`, the first valid rising edge of `DemandRun` selects P1. The next valid edge selects P2, then P1, and so on. The Pref modes select only the pump at the start of a cycle and do not increment the Auto alternation count.
2. A cycle is accepted only when `StopOK=TRUE` and there is no Pref conflict. `DemandRun=FALSE`, `StopOK=FALSE`, or `Pref1=Pref2=TRUE` simultaneously cancels the session. After the blocking condition clears, `DemandRun` must go low and then high to request a new session. Releasing Stop does not start the pumps automatically.
3. `Fault1/Fault2` or expiration of 3 seconds after issuing a command without receiving `Running1/Running2` latches `Lock1/Lock2` and `Alarm1/Alarm2` in the detection scan. The affected pump immediately loses its command. If the other pump is healthy, `ActiveDuty2` switches to that pump in the same scan and keeps the standby selection for the rest of the cycle. `AllPumpsFailed` becomes TRUE when both pumps are locked out.
4. Only a **new rising edge** of `Reset` clears the corresponding fault lock, and only when `FaultN=FALSE` and the monitoring timer has cleared the fault indication. Holding Reset continuously while a Fault appears and then clears will not clear the fault. After Reset, the pump is allowed to rejoin according to current demand. In `HighDemand`, a newly unlocked pump may be called after the 5-second lockout interval expires.
5. When `HighDemand=TRUE`, the healthy duty pump is requested to start first. The second pump can start only after the common start lockout timer reaches 5 seconds from the previous command edge. Lowering `HighDemand` immediately turns off the additional pump. If the duty pump faults during this window, duty authority transfers immediately, but **the standby pump start command waits until the 5-second window expires** to avoid two closely spaced starting-current surges.

### Timing and simulation assumptions

| Parameter | Value | Notes |
| --- | --- | --- |
| Simulation cycle | 100 ms | One input image per scan; rungs execute from top to bottom |
| `FeedbackTimeout` P1/P2 | 3.000 ms | Two independent TON timers, started when the command is ON and the corresponding Running signal is FALSE |
| `StartStagger` | 5.000 ms | Shared TON holds after **each** rising edge of the P1/P2 commands |
| TON reset scan | 1 scan after `Q=TRUE` | Set `IN` to FALSE to ensure the counter is reset before the next latch; actual time may therefore exceed 5 seconds by a few scans |
| Value domain | BOOL `FALSE`/`TRUE` | The template has no analog signals or numeric parameters from sensors |

The `RunningN` feedback signal is supplied by the hardware/training rig; the simulation may supply it in advance to represent a stable feedback adapter. Actual timing on the PLC depends on the scan cycle and I/O latency. This example does not infer mechanical status from external feedback.

## Safety invariants

- `Lock1` inhibits `Pump1Cmd`, `Lock2` inhibits `Pump2Cmd`, even when `HighDemand=TRUE`.
- `StopOK=FALSE` always results in `Pump1Cmd=Pump2Cmd=FALSE`; priority changes and faults cannot override the stop.
- When `HighDemand=FALSE`, two run commands are never active simultaneously.
- Two new command edges never occur in the same scan. Every new edge passes through `StartReady`; `StaggerHold` is latched after the new edge and the 5-second timer holds off subsequent edges. The `StaggerGap` bit reserves one scan to reset the timer.
- `Alarm1/Alarm2` follow the fault lockouts, and `AllPumpsFailed=Lock1 AND Lock2`.
- When both Pref signals are TRUE, both run commands are inhibited.

## Implementation limitations

The template has one cyclic task, does not retain cold-start state, and does not support resuming a run after power loss. Level/pressure PID control, welded contactor contact detection, starting current measurement, and fallback mechanisms for failure of both pumps are not implemented. E-Stop, overload protection, dry-run protection, and power interlocking must be implemented using independent safety circuits/hardware, with appropriate fault signals passed to `FaultN`/`StopOK`. Mapping to physical I/O terminals must be checked against the actual CPU/module.

**Verification level:** `software_checked`, simulation and cross-checking of export formats have been performed using repository tools. Import/build in Mitsubishi, Siemens, or CODESYS IDEs and testing on a physical PLC have yet to be performed.

## Generation and verification commands

Run from the repository root using PowerShell, configure UTF-8, and avoid generating bytecode outside the permitted directory:

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py validate 30_templates/G08_system/pump_duty_standby/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/pump_duty_standby/program.ladder.json --out 30_templates/G08_system/pump_duty_standby
python tools/evaluate_templates.py --group G08_system --only pump_duty_standby --no-report
python tools/mutate_templates.py --group G08_system --only pump_duty_standby --targets '^(Pump1Cmd|Pump2Cmd|Alarm1|Alarm2|AllPumpsFailed|Desired1|Desired2|StartReady|Pump1NewStart|Pump2NewStart|PrefConflict|DemandRise|NewCycle|AutoNewCycle|NextDuty2)$'
```

Refer to `vendor_system.md` for vendor-specific implementations and documentation with page references.

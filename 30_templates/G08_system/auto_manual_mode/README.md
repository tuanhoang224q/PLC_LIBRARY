# auto_manual_mode – G08_system – S41 – lane B

## Purpose and principles

Template for selecting **Off / Manual / Auto** using **three pulse pushbuttons** `ModeOffBtn`, `ModeManBtn`, `ModeAutoBtn` (TRUE while held). The `PrevOff`, `PrevMan`, `PrevAuto` bits store the previous scan state for rising-edge detection. When multiple buttons pulse simultaneously, priority is **Off > Manual > Auto**. `ModeOff`, `ModeManual`, `ModeAuto` are always one-hot, including the cold-start scan.

Selecting Auto requires `StopOK=TRUE`, `Alarm=FALSE`, `StopFault=FALSE`, `AllHome=TRUE`. `AutoStart` is also a pulse pushbutton, setting `AutoCycleActive` when in Auto, homed and `CycleDone=FALSE`. During the cycle, `Motor1AutoReq`/`Motor2AutoReq` are level requests from the simulated cycle controller. If both are TRUE, both motors are inhibited. In Manual, holding `Motor1Man`/`Motor2Man` allows jogging each motor; pressing both simultaneously is also inhibited.

When Off/Manual is requested while the Auto cycle is still running, `CycleStop` is held TRUE for the cycle control layer to finish the current product. `CycleDone=TRUE` confirms completion and allows the mode change. If `StopOK` is lost, `Alarm` occurs or the watchdog faults, immediately switch to Off and clear `AutoCycleActive`, `CycleStop`, `Motor1`, `Motor2`. The `StopFault` status is a latched fault indicator and is cleared only by `StopFaultAck` in Off when safe. `ModeOff` is a status indicator and remains TRUE during an interlocked emergency stop.

## I/O and Mitsubishi FX3U addresses

| Variable | Type / direction | FX3U | Meaning |
|---|---|---|---|
| `StopOK` | BOOL input | X000 | TRUE when the application stop circuit is healthy |
| `Alarm` | BOOL input | X001 | TRUE when the external layer reports a fault |
| `AllHome` | BOOL input | X002 | TRUE when all mechanisms are at home |
| `ModeOffBtn` | BOOL input | X003 | Off selection pulse pushbutton |
| `ModeManBtn` | BOOL input | X004 | Manual selection pulse pushbutton |
| `ModeAutoBtn` | BOOL input | X005 | Auto selection pulse pushbutton |
| `AutoStart` | BOOL input | X006 | Auto cycle start pulse pushbutton |
| `CycleDone` | BOOL input | X007 | Level signal indicating the current cycle is complete |
| `Motor1Man` | BOOL input | X010 | Hold to jog motor 1 |
| `Motor2Man` | BOOL input | X011 | Hold to jog motor 2 |
| `Motor1AutoReq` | BOOL input | X012 | Motor 1 request from the Auto cycle |
| `Motor2AutoReq` | BOOL input | X013 | Motor 2 request from the Auto cycle |
| `StopFaultAck` | BOOL input | X014 | Acknowledge and clear the timeout fault after switching to Off |
| `ModeOff` | BOOL output | Y000 | Off status |
| `ModeManual` | BOOL output | Y001 | Manual status |
| `ModeAuto` | BOOL output | Y002 | Auto status |
| `CycleStop` | BOOL output | Y003 | Controlled completion request |
| `AutoCycleActive` | BOOL output | Y004 | Auto cycle running |
| `StopFault` | BOOL output | Y005 | Stop wait timeout fault flag |
| `Motor1` | BOOL output | Y006 | Final run command for motor 1 |
| `Motor2` | BOOL output | Y007 | Final run command for motor 2 |

Internal `PrevOff`–`PrevStart` use M0–M3, `OffRise`–`StartRise` use M4–M7, `SafeOK`–`AutoReady` use M8–M9, `StopRequest`–`Motor2Run` use M10–M20, and `StopWatch` uses T0. Intermediate bits `Motor1Jog`, `Motor2Jog`, `Motor1Run`, `Motor2Run` illustrate mutual exclusion between Manual and Auto sources. Complete Binding for all variables is in `program.ladder.json`; X/Y are example addresses that must be remapped according to the panel wiring diagram.

## Simulation parameters, invariants and limitations

- `scan_ms=100`; `StopWatch` is a TON of 5000 ms. Timeout is checked on every scan; actual tolerance depends on the scan cycle and CPU timer; the setting must be adjusted to the mechanical cycle time.
- All BOOL variables are initialized to FALSE, and `ModeOff` is evaluated as TRUE at the end of the first scan. Mode, cycle and latch states are not retained across a cold start. No arithmetic, division, conversion or REAL variables are used in this template.
- One-hot invariant; `Motor1` and `Motor2` are never active simultaneously; motor commands are never taken from Manual and Auto at the same time; motors run only when `StopOK` is healthy and neither `Alarm` nor `StopFault` is active.
- `StopOK=FALSE` forces Off mode and load control outputs to FALSE in the same scan. After the interlock or fault is restored, the mode must be selected and a new `AutoStart` pulse generated; the cycle does not resume automatically.
- `CycleDone` must be guaranteed by the external cycle layer according to the controlled stop procedure. If not received within 5000 ms, latch `StopFault` and switch to Off immediately. Loss of safety always takes priority for an immediate stop, including while waiting for cycle completion.
- `AllHome` is checked only when entering Auto and at `AutoStart`. Position monitoring during the cycle, individual motor sequencing and confirmation that mechanisms have stopped belong to another control layer; `Motor1AutoReq`/`Motor2AutoReq` may change during the cycle.
- This template is for training/test benches. E-Stop, guard door interlocks, overload protection, STO and safety contactors must use independent hardware. The `Motor1`/`Motor2` commands do not yet include ramp sequencing or actual feedback from drives or mechanisms.

## Files and verification level

`program.ladder.json` is the **single source** for the logic. The files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated by tools and are not edited manually. `vendor_system.md` documents vendor-specific integration guidance with PDF source page numbers. `testcases.json` checks cold-start scans, button edges, priority, Auto inhibition, jog, cycle requests, stop completion, loss of StopOK/Alarm, the 5 s watchdog and fault acknowledgment.

The **software_checked** level means the template has been checked using repository tools and **has not been verified in the vendor IDE or on a real PLC**.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/auto_manual_mode/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/auto_manual_mode/program.ladder.json --out 30_templates/G08_system/auto_manual_mode
python tools/evaluate_templates.py --group G08_system --only auto_manual_mode --no-report
python tools/mutate_templates.py --group G08_system --only auto_manual_mode --targets '^(ModeOff|ModeManual|ModeAuto|CycleStop|AutoCycleActive|StopFault|Motor1|Motor2|Motor1Jog|Motor2Jog|Motor1Run|Motor2Run|SafeOK|AutoReady|StopRequest|StopComplete|ToOff|ToMan|ToAuto|StartPermit|OffRise|ManRise|AutoRise|StartRise)$'
```

# machine_state_lite – G08_system – S41 – lane B

## Function

Simplified operating state template inspired by PackML concepts, for training/test benches. There are seven mutually exclusive states and an INT `StateCode` for the HMI. It uses pulse pushbuttons `Start`, `Stop`, `Reset`, `Hold`, `Unhold`, `Abort`, `Clear`; the `Prev*` bits retain the previous scan image for rising-edge detection. Commands invalid in the current state are ignored. The cold-start state is `Stopped` when `StopOK=TRUE`; if `StopOK=FALSE`, the machine switches to `Aborted` immediately in the first scan.

| State | HMI code | Valid transitions |
|---|---:|---|
| `Stopped` | 0 | `Reset` → `Idle` |
| `Idle` | 1 | `Start` → `Starting` |
| `Starting` | 2 | `StartReady` → `Execute`, `Stop` → `Stopping`, timeout → `Aborted` |
| `Execute` | 3 | `Hold` → `Held`, `Stop` → `Stopping` |
| `Stopping` | 4 | `StopDone` → `Stopped`, timeout → `Aborted` |
| `Aborted` | 5 | `Clear` when `StopOK=TRUE` and `Abort=FALSE` → `Stopped` |
| `Held` | 6 | `Unhold` → `Execute`, `Stop` → `Stopping` |

`Abort` or `StopOK=FALSE` has the highest priority from every state. Next is timeout, then `Stop`, then `Hold`/normal feedback. If `StopDone` or `StartReady` occurs in the same scan as the timer timeout, timeout still takes priority. `Alarm` latches on a `Starting` or `Stopping` timeout and is cleared only by a valid `Clear` from `Aborted`. `RunEnable` is TRUE only in `Execute` when `StopOK` is healthy and `Alarm` is inactive.

## I/O, states and FX3U mapping

| Tag | Direction / type | Address | Role |
|---|---|---|---|
| `StopOK` | input BOOL | X000 | TRUE when the application stop circuit is healthy |
| `Start` | input BOOL | X001 | Start pushbutton |
| `Stop` | input BOOL | X002 | Controlled stop pushbutton |
| `Reset` | input BOOL | X003 | Reset pushbutton from Stopped |
| `Hold` | input BOOL | X004 | Cycle hold pushbutton |
| `Unhold` | input BOOL | X005 | Resume pushbutton from Held |
| `Abort` | input BOOL | X006 | Immediate abort pushbutton |
| `Clear` | input BOOL | X007 | Pushbutton to clear the Aborted state |
| `StartReady` | input BOOL | X010 | Feedback indicating the mechanism is ready to run |
| `StopDone` | input BOOL | X011 | Feedback indicating the mechanism has stopped |
| `Stopped` | output BOOL | Y000 | Stopped |
| `Idle` | output BOOL | Y001 | Reset completed, waiting for Start |
| `Starting` | output BOOL | Y002 | Starting |
| `Execute` | output BOOL | Y003 | Cycle running |
| `Stopping` | output BOOL | Y004 | Controlled stop in progress |
| `Aborted` | output BOOL | Y005 | Aborted/faulted |
| `Held` | output BOOL | Y006 | On hold |
| `Alarm` | output BOOL | Y007 | Latch timeout |
| `RunEnable` | output BOOL | Y010 | Run enabled in Execute |
| `StateCode` | output INT | D0 | HMI code 0–6 |

The `PrevStart`–`PrevClear` bits use M0–M6; `StartRise`–`ClearRise` use M7–M13. `WasStopped`, `StartTimeout`, `StopTimeout`, and the transition bits `To*` use M14–M23. `StartingWatch=T0` and `StoppingWatch=T1`. All bindings are defined in `program.ladder.json`; X/Y addresses are illustrative and must be wired according to the actual hardware module.

## Timing, invariants, and boundaries

- Simulated scan cycle **100 ms**; maximum `Starting` time **3000 ms**, `Stopping` **4000 ms**. These are bench parameters. TON starts counting from the scan after entering the state. The threshold depends on timer implementation and the actual scan cycle.
- `StartReady` and `StopDone` are level signals supplied by the external mechanical logic. `Starting` transitions to `Execute` only when `StartReady` is detected; `Stopping` transitions to `Stopped` only when `StopDone` is detected before the timeout threshold.
- Exactly one of the seven state bits is always TRUE; `StateCode` is within 0–6 and matches the bit that is TRUE; `RunEnable` is active only in `Execute`. Loss of `StopOK` deactivates RunEnable and enters Aborted in the same scan.
- After `Abort`, loss of `StopOK`, or a timeout, the machine does not restart automatically. Restore the conditions, issue new `Clear`, `Reset`, and `Start` pulses, then wait for `StartReady` to enter Execute.
- No state or Alarm is retained on cold start. Held buttons do not generate another edge after a state change; release and press again. All invalid commands are ignored.
- The template does not control ramping, speed, valves, or physical axes; `RunEnable` is a permission signal for the external sequence layer. E-Stop, door protection, contactors, STO, and independent safety circuits are out of scope.
- PackML is used only as a conceptual reference for states. **No source is currently available in the repository** to cite the PackML standard or claim PackML compliance.

## Source of truth, file generation, and verification

`program.ladder.json` is the single source of truth, schema 1.1, profile `analog_v1`, startup `cold_nonretentive`. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are exporter outputs and must not be edited manually. `testcases.json` covers cold start, valid transitions, edges and invalid commands, stop priority, Abort, Hold, timeout, and timing boundaries. See `vendor_system.md` for source-backed porting guidance for each vendor.

The **software_checked** level reflects software testing in the repository only; it has not been built/imported in a vendor IDE or run on a physical PLC.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/machine_state_lite/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/machine_state_lite/program.ladder.json --out 30_templates/G08_system/machine_state_lite
python tools/evaluate_templates.py --group G08_system --only machine_state_lite --no-report
python tools/mutate_templates.py --group G08_system --only machine_state_lite --targets '^(Stopped|RunEnable|WasStopped|ToIdle|ToStarting|ToExecute|ToStopping|ToHeld|ToStopped|ToAborted)$'
```

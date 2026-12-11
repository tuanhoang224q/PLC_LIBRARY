# Motor reversing with interlocking and minimum stop time

`forward_reverse` · phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use cases
Bidirectional motor operation: roller shutters, reversible conveyors, winches.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| FwdPB | BOOL | Input | X000 |  |
| RevPB | BOOL | Input | X001 |  |
| StopOK | BOOL | Input | X002 | TRUE when the Stop button (NC) is not pressed |
| OverloadOK | BOOL | Input | X003 | TRUE when the thermal overload relay has not tripped |
| KM_Fwd | BOOL | Output | Y000 |  |
| KM_Rev | BOOL | Output | Y001 |  |
| IdleTimer | TON | Timer | T0 |  |

## Operation
- FwdPB/RevPB start the corresponding direction; seal-in via the KM for that direction.
- Interlocking: KM_Fwd energizes only when KM_Rev is de-energized, and vice versa. Pressing both buttons simultaneously prevents operation.
- Pressing the opposite direction button during operation has no effect. Stop and wait for IdleTimer 1 s (motor fully stopped) before reversing.
- IdleTimer counts from the time both contactors are de-energized, so operation is also inhibited for the first 1 s after PLC RUN.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON IdleTimer 1000 ms | `(NOT KM_Fwd AND NOT KM_Rev)` | Measures the time the motor has been stopped; permits restart only after 1 s (prevents reversing while the rotor is still rotating). |
| r2 | OUT KM_Fwd | `(StopOK AND OverloadOK AND NOT KM_Rev AND ((FwdPB AND NOT RevPB AND IdleTimer.Q) OR KM_Fwd))` | Forward operation: interlocked by KM_Rev; no start if both buttons are pressed. |
| r3 | OUT KM_Rev | `(StopOK AND OverloadOK AND NOT KM_Fwd AND ((RevPB AND NOT FwdPB AND IdleTimer.Q) OR KM_Rev))` | Reverse operation: interlocked by KM_Fwd (already updated in the preceding rung in the same scan). |

## Wiring and safety
- Hardwired interlocking is MANDATORY: the NC auxiliary contact of KM_Rev is wired in series with the KM_Fwd coil, and vice versa. Mitsubishi requires external interlocking for forward/reverse loads (16bc81d5945a p.187; 9a2f5b0ba897 p.217). Reversing circuit with interlocking: 22256a8f4e25 pp.770–771.
- Reason: contactor drop-out takes longer than the scan cycle; software interlocking alone may cause a phase-to-phase short circuit.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (the NC Stop button is not pressed and the thermal overload relay has not tripped). A broken wire reads as FALSE, causing the machine to stop.
- The emergency stop (E-Stop) circuit must be hardwired or use a safety relay external to the PLC; this template does not replace safety functions.
- FX3U addresses are examples only; X/Y are octal. Check the actual I/O module before use.
- Hardwired interlocking is MANDATORY: the NC auxiliary contact of KM_Rev is wired in series with the KM_Fwd coil, and vice versa (Mitsubishi 16bc81d5945a p.187, 9a2f5b0ba897 p.217). Software interlocking is insufficient because contactor drop-out takes longer than a scan.
- Pressing the opposite direction button while running in one direction has no effect; stop and wait for IdleTimer (1 s) before running in the opposite direction.
- IdleTimer also counts from PLC RUN: operation is inhibited for the first 1 s after startup. Adjust the preset according to load inertia (multiples of 100 ms).

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit this file only, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/forward_reverse/program.ladder.json --out 30_templates/G01_basic/forward_reverse`

## Testing

4 scenarios; invariant checked on every scan: `NOT (KM_Fwd AND KM_Rev)`.
- wait 1 s after RUN, then run forward
- pressing the reverse button while running forward has no effect; stop and wait 1 s before reversing
- pressing both buttons simultaneously prevents operation
- overload trips during reverse operation

Run: `python tools/evaluate_templates.py --group G01_basic` (the ST and IL models must produce identical results for each scan).
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

> Mutation testing: removing the KM interlock contact from the program does not cause the test to fail, because IdleTimer already prevents starting while running. The KM interlock is retained as a second layer of protection and must not be removed.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 16bc81d5945a FX3G User's Manual Hardware, tr.187
- 9a2f5b0ba897 FX5 User's Manual Hardware, tr.217
- 22256a8f4e25 Lessons In Industrial Instrumentation 2.33, tr.770–771

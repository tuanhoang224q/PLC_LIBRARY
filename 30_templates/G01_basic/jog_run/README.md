# Jog and continuous run

`jog_run` ? phase 6.1 basic group ? profile `core_scan_v1` ? status `software_checked`

## Use cases
Positioning conveyors, cutters and winders: jog is required for setup and continuous run for production.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| JogPB | BOOL | Input | X000 |  |
| StartPB | BOOL | Input | X001 |  |
| StopOK | BOOL | Input | X002 | TRUE when the Stop (NC) pushbutton is not pressed |
| OverloadOK | BOOL | Input | X003 | TRUE when the thermal overload relay has not tripped |
| KM | BOOL | Output | Y000 |  |
| RunLatch | BOOL | Internal | M0 |  |

## Operation
- Hold JogPB: the motor runs and stops on release. Jog does not latch.
- Press StartPB: RunLatch seals in and the motor runs continuously.
- Pressing JogPB during continuous run cancels the seal-in: the motor follows the jog pushbutton and stops on release.
- StopOK/OverloadOK take priority over both jog and continuous run.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT RunLatch | `(StopOK AND OverloadOK AND NOT JogPB AND (StartPB OR RunLatch))` | Continuous run seal-in; pressing JogPB cancels seal-in. |
| r2 | OUT KM | `(StopOK AND OverloadOK AND (RunLatch OR JogPB))` | The motor runs when latched or while JogPB is held. |

## Wiring and safety
- If jogging to set up machinery with hazardous areas, consider adding a keyed mode selector and low jog speed (VFD). This is outside the template scope.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (NC Stop pushbutton not pressed, thermal overload relay not tripped). A broken wire reads FALSE, so the machine stops.
- The emergency stop circuit (E-Stop) must be hardwired/use a safety relay outside the PLC; this template does not replace the safety function.
- FX3U addresses are examples only; X/Y are octal. Check the actual I/O modules before use.
- Pressing JogPB during continuous run cancels the seal-in: the motor follows the jog pushbutton and stops on release.
- The PLC has no "contact race" of conventional relay jog circuits because seal-in is recalculated every scan.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit only this file, then re-export. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | FX3U mnemonics (LD/AND/OUT?) for entry in GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/jog_run/program.ladder.json --out 30_templates/G01_basic/jog_run`

## Testing

3 scenarios; invariants checked every scan: `NOT (KM AND NOT StopOK)`, `NOT (RunLatch AND JogPB)`.
- jog runs only while the pushbutton is held
- continuous run and jog cancels seal-in
- stop overrides jog

Run: `python tools/evaluate_templates.py --group G01_basic` (ST and IL models must produce the same results every scan).
Not yet imported/compiled in GX Works, CODESYS, TIA Portal or run on actual PLCs.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193

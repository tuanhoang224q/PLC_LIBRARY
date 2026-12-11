# Blinking using two TON timers (0,5 s off / 0,5 s on)

`blink` · phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use cases
Flashing indicator lamps (faults, warnings), intermittent buzzers.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| Enable | BOOL | Input | X000 |  |
| Lamp | BOOL | Output | Y000 |  |
| CycleDone | BOOL | Internal | M0 |  |
| OffTimer | TON | Timer | T0 |  |
| OnTimer | TON | Timer | T1 |  |

## Operation
- Enable ON: off phase (OffTimer 0,5 s), followed by on phase (OnTimer 0,5 s), then repeat.
- CycleDone (internal bit) indicates the end of the on phase and resets OffTimer on the next scan. The profile does not allow feeding OnTimer.Q back to OffTimer before the call, as in the manual's flicker example.
- Enable OFF: the lamp turns off immediately and both timers reset.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON OffTimer 500 ms | `(Enable AND NOT CycleDone)` | Off phase of 0,5 s; CycleDone (previous scan) resets the cycle. |
| r2 | TON OnTimer 500 ms | `OffTimer.Q` | The 0,5 s on phase begins when the off phase ends. |
| r3 | OUT CycleDone | `OnTimer.Q` | End of on phase: signals an OffTimer reset on the next scan. |
| r4 | OUT Lamp | `OffTimer.Q` | The lamp is on during the on phase. |

## Wiring and safety
- Each phase lasts the preset plus 1 scan. With a 100 ms scan in the test, this is 600 ms; with a scan of a few ms, the deviation is negligible.
- If only a fixed 1 s cycle is needed, FX3U can use clock bit M8013 or the ALT/STMR instructions (42ccf0ec3a21 p.103).

## Assumptions
- The core_scan_v1 profile does not allow reading Q before calling the FB, so use the CycleDone bit (previous scan) instead of feeding OnTimer.Q back to OffTimer as in the manual's flicker example (42ccf0ec3a21 p.103).
- Each phase lasts the preset + 1 scan; with a 100 ms scan in the test: 600 ms off / 600 ms on. With a scan of a few ms, the deviation is small.
- Turning Enable off immediately turns the lamp off and resets both timers.
- FX3U addresses are examples only; X/Y are octal. ALT/STMR or clock bit M8013 (1 s) can be used instead if a custom cycle is not required.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit this file only, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/blink/program.ladder.json --out 30_templates/G01_basic/blink`

## Testing

2 scenarios; invariant checked on every scan: `NOT (Lamp AND NOT Enable)`.
- off/on cycle with a 100 ms scan
- turn Enable off during the on phase

Run: `python tools/evaluate_templates.py --group G01_basic` (the ST and IL models must produce identical results for each scan).
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.103

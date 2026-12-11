# SET/RST latch, reset priority

`latch_set_reset` · phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use cases
Latching with SET/RST instructions instead of an OUT seal-in circuit, e.g. pumps, valves, status flags.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE when the Stop (NC) button is not pressed |
| FaultOK | BOOL | Input | X002 | TRUE when no fault is present |
| Pump | BOOL | Output | Y000 |  |

## Operation
- StartPB → SET Pump. Pump remains ON after the button is released.
- StopOK or FaultOK becomes FALSE → RST Pump.
- RST is placed after SET, giving reset priority: pressing Start and Stop simultaneously keeps Pump OFF. Reversing the order of the two rungs gives set priority (unsafe).

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | SET Pump | `StartPB` | SET when StartPB is pressed. |
| r2 | RST Pump | `(NOT StopOK OR NOT FaultOK)` | RST is placed AFTER SET, so reset wins when both occur simultaneously. |

## Wiring and safety
- Do not write to Pump with OUT elsewhere (duplicate coil). Do not use retentive areas (FX3U M500 and above are retentive by default) for run commands.
- Compared with motor_start_stop: SET/RST is easier to read when set/reset conditions are complex or distributed across multiple locations, but the correct rung order must be maintained.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (the NC Stop button is not pressed and the thermal overload relay has not tripped). A broken wire reads as FALSE, causing the machine to stop.
- The emergency stop (E-Stop) circuit must be hardwired or use a safety relay external to the PLC; this template does not replace safety functions.
- FX3U addresses are examples only; X/Y are octal. Check the actual I/O module before use.
- Rung order determines priority: RST follows SET, giving reset priority. Reversing the order gives set priority.
- Do not use retentive M/Y areas (FX3U M500 and above are retentive by default): Pump must return to OFF after power loss.
- Do not write to Pump with OUT elsewhere (duplicate coil).

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit this file only, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/latch_set_reset/program.ladder.json --out 30_templates/G01_basic/latch_set_reset`

## Testing

2 scenarios; invariants checked on every scan: `NOT (Pump AND NOT StopOK)`, `NOT (Pump AND NOT FaultOK)`.
- set is retained after the button is released
- reset takes priority when both buttons are pressed simultaneously

Run: `python tools/evaluate_templates.py --group G01_basic` (the ST and IL models must produce identical results for each scan).
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.216–217

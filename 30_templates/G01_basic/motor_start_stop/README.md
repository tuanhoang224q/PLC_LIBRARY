# Motor start/stop with seal-in, thermal overload relay and indicator lamps

`motor_start_stop` · phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use cases
Single-direction pumps, fans and conveyors controlled by local Start/Stop buttons.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE when the Stop (NC) button is not pressed |
| OverloadOK | BOOL | Input | X002 | TRUE when the thermal overload relay has not tripped |
| KM | BOOL | Output | Y000 |  |
| RunLamp | BOOL | Output | Y001 |  |
| TripLamp | BOOL | Output | Y002 |  |

## Operation
- Press StartPB: KM energizes and seals in through the KM contact.
- If StopOK or OverloadOK becomes FALSE (Stop pressed, broken wire, thermal overload relay tripped), KM de-energizes immediately. Stop always takes priority over Start.
- TripLamp lights when the thermal overload relay trips. After the relay is reset, the motor does not restart automatically.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT KM | `(StopOK AND OverloadOK AND (StartPB OR KM))` | Seal-in: StartPB or the KM contact maintains the output; loss of StopOK/OverloadOK takes priority and de-energizes it. |
| r2 | OUT RunLamp | `KM` | Run lamp follows the contactor command (use a KM auxiliary contact if actual feedback is required). |
| r3 | OUT TripLamp | `NOT OverloadOK` | Overload indicator lights when the thermal overload relay trips. |

## Wiring and safety
- The Stop button uses an NC contact → X001 (StopOK). Thermal overload relay contact 95-96 (NC) → X002 (OverloadOK).
- An additional thermal overload relay contact should be wired in series with the KM coil outside the PLC to de-energize it even if the PLC fails.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (the NC Stop button is not pressed and the thermal overload relay has not tripped). A broken wire reads as FALSE, causing the machine to stop.
- The emergency stop (E-Stop) circuit must be hardwired or use a safety relay external to the PLC; this template does not replace safety functions.
- FX3U addresses are examples only; X/Y are octal. Check the actual I/O module before use.
- After the thermal overload relay is reset, the motor does NOT restart automatically; StartPB must be pressed.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit this file only, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/motor_start_stop/program.ladder.json --out 30_templates/G01_basic/motor_start_stop`

## Testing

3 scenarios; invariants checked on every scan: `NOT (KM AND NOT StopOK)`, `NOT (KM AND NOT OverloadOK)`.
- start and seal-in
- stop takes priority when both buttons are pressed simultaneously
- overload trips and the motor does not restart automatically

Run: `python tools/evaluate_templates.py --group G01_basic` (the ST and IL models must produce identical results for each scan).
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193

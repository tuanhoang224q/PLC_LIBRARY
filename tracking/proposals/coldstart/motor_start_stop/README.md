# Self-holding motor start/stop with thermal overload relay and indicator lamps

`motor_start_stop` · Phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use case
Unidirectional pumps, fans, and conveyors controlled by local Start/Stop pushbuttons.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE when the Stop button (NC) is not pressed |
| OverloadOK | BOOL | Input | X002 | TRUE when the thermal overload relay has not tripped |
| KM | BOOL | Output | Y000 |  |
| RunLamp | BOOL | Output | Y001 |  |
| TripLamp | BOOL | Output | Y002 |  |
| StartReleasedPrev | BOOL | Internal | M100 | TRUE when StartPB was released in the previous scan; initialized FALSE, non-retentive |

## Operation
- After at least one scan with StartPB=FALSE, pressing StartPB generates a rising edge. KM energizes and seals in through the KM contact. Holding StartPB=TRUE during the first scan after the PLC enters RUN does not energize KM.
- If StopOK or OverloadOK becomes FALSE (Stop pressed, broken wire, or thermal overload relay trip), KM drops out immediately. Stop always has priority over Start.
- TripLamp turns on when the thermal overload relay trips. After resetting the relay, the motor does not restart automatically while StartPB remains held; release and press it again.
- Rung r1 uses StartReleasedPrev before rung r2 updates this bit to NOT StartPB, so a Start edge is accepted only after one scan with the button released.

## Rungs (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT KM | `(StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM))` | Accepts a Start rising edge only after release; loss of StopOK/OverloadOK takes priority and switches off the output. |
| r2 | OUT StartReleasedPrev | `NOT StartPB` | Updates the released state for the next scan (must be after r1). |
| r3 | OUT RunLamp | `KM` | Run lamp follows the contactor command (use an auxiliary KM contact if actual feedback is required). |
| r4 | OUT TripLamp | `NOT OverloadOK` | Overload indicator lamp turns on when the thermal relay trips. |

## Wiring and safety
- The Stop button uses an NC contact → X001 (StopOK). The thermal overload relay contact 95-96 (NC) → X002 (OverloadOK).
- Add a thermal overload relay contact in series with the KM coil outside the PLC so it can interrupt the coil even if the PLC fails.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (the NC Stop button is not pressed and the thermal overload relay has not tripped). A broken wire reads as FALSE and stops the machine.
- The emergency-stop (E-Stop) circuit must be a hardwired circuit/safety relay outside the PLC; this example does not replace a safety function.
- FX3U addresses are examples only; X/Y addresses are octal. Check the actual I/O module before use.
- After the thermal overload relay is reset, the motor does NOT restart automatically; StartPB must be released and pressed again.
- StartReleasedPrev must be non-retentive and initialized FALSE when the CPU enters RUN. Check the M100 memory configuration and output state during CPU STOP/RUN on the target hardware.

## Files

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit only this file, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | FX3U mnemonics (LD/AND/OUT…) for import into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate from the proposal copy: `python tools/ladder_ir.py export tracking/proposals/coldstart/motor_start_stop/program.ladder.json --out tracking/proposals/coldstart/motor_start_stop`

## Testing

4 scenarios; invariants checked every scan: `NOT (KM AND NOT StopOK)`, `NOT (KM AND NOT OverloadOK)`.
- start and seal-in
- stop takes priority when both buttons are pressed simultaneously
- overload trips and the motor does not restart automatically
- cold start, Start=TRUE on the first scan: no run until the button is released and pressed again

Run on the proposal copy: `python tools/plc_validate.py tracking/proposals/coldstart/motor_start_stop/program.ladder.json --testcases tracking/proposals/coldstart/motor_start_stop/testcases.json` (the ST and IL models must produce the same result on every scan).
Not yet imported/compiled in GX Works, CODESYS, or TIA Portal, and not run on a physical PLC.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), pp.185–193

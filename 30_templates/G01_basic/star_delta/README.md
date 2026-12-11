# Star-delta starting with an open-transition gap

`star_delta` · phase 6.1 basic group · profile `core_scan_v1` · status `software_checked`

## Use cases
Reduce the starting current of medium-power three-phase induction motors (motors connected in delta during operation).

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE when the Stop (NC) button is not pressed |
| OverloadOK | BOOL | Input | X002 | TRUE when the thermal overload relay has not tripped |
| KM_Main | BOOL | Output | Y000 |  |
| KM_Star | BOOL | Output | Y001 |  |
| KM_Delta | BOOL | Output | Y002 |  |
| Run | BOOL | Internal | M0 |  |
| StarTimer | TON | Timer | T0 |  |
| GapTimer | TON | Timer | T1 |  |

## Operation
- StartPB generates the Run command (seal-in). KM_Main and KM_Star energize, and the motor runs in star.
- After StarTimer 5 s, KM_Star de-energizes. GapTimer provides a 200 ms gap before KM_Delta energizes.
- Program interlock: KM_Star energizes only when KM_Delta is de-energized, and vice versa. Each restart after a stop begins in star.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT Run | `(StopOK AND OverloadOK AND (StartPB OR Run))` | Sealed-in run command; StopOK/OverloadOK take priority. |
| r2 | TON StarTimer 5000 ms | `Run` | Star running time of 5 s. |
| r3 | TON GapTimer 200 ms | `StarTimer.Q` | 200 ms gap after star disengages, before delta engages. |
| r4 | OUT KM_Star | `(Run AND NOT StarTimer.Q AND NOT KM_Delta)` | Star: only while the star time has not elapsed and delta is disengaged. |
| r5 | OUT KM_Delta | `(Run AND GapTimer.Q AND NOT KM_Star)` | Delta: after the gap and when star has disengaged (KM_Star has been updated in r4). |
| r6 | OUT KM_Main | `Run` | Main contactor remains closed throughout operation. |

## Wiring and safety
- A hardwired interlock between KM_Star and KM_Delta is MANDATORY (cross-wired NC auxiliary contacts).
- This is an open transition (open transition): during the gap the motor loses power and a current surge may occur when delta engages. Adjust the star time according to the actual speed.
- The 200 ms gap is the smallest reasonable multiple of 100 ms for T0–T191. For 50–100 ms, a 10 ms timer is required, outside the core_scan_v1 profile.

## Assumptions
- StopOK and OverloadOK are TRUE when the circuit is healthy (the NC Stop button is not pressed and the thermal overload relay has not tripped). A broken wire reads as FALSE, causing the machine to stop.
- The emergency stop (E-Stop) circuit must be hardwired or use a safety relay external to the PLC; this template does not replace safety functions.
- FX3U addresses are examples only; X/Y are octal. Check the actual I/O module before use.
- Internal design: the library has no star-delta circuit documentation yet; sources are cited only for timers/contacts and the hardwired interlock requirement.
- A hardwired interlock between KM_Star and KM_Delta is MANDATORY (cross-wired NC auxiliary contacts), as in the reversing circuit.
- The 200 ms gap is the smallest reasonable multiple of 100 ms for T0–T191; if 50–100 ms is required, use a 10 ms timer (outside the core_scan_v1 profile).
- The 5 s star time is an example; adjust to suit the load. The template uses open switching (open transition), with no current/speed monitoring.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical source (Ladder-IR 1.0). Edit this file only, then export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G01_basic/star_delta/program.ladder.json --out 30_templates/G01_basic/star_delta`

## Testing

3 scenarios; invariants checked every scan: `NOT (KM_Star AND KM_Delta)`, `NOT (KM_Star AND NOT KM_Main)`, `NOT (KM_Delta AND NOT KM_Main)`.
- star → open → delta sequence
- stop midway and restart from star
- overload during the star phase

Run: `python tools/evaluate_templates.py --group G01_basic` (the ST and IL models must produce identical results for each scan).
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

> Internal design: the repository does not yet contain documentation for star-delta circuits. The cited sources cover only the timer, contacts, and cross-interlock requirements. Mutation testing: removing the KM_Star contact from the delta rung does not cause the test to fail, because GapTimer runs only after the star contactor has released. The cross-interlock is retained as a second layer of protection.

## Sources
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 16bc81d5945a FX3G User's Manual Hardware, tr.187
- 9a2f5b0ba897 FX5 User's Manual Hardware, tr.217

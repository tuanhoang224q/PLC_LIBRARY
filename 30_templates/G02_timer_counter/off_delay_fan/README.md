# Cooling fan with 30-second off-delay controlled by Heater

`off_delay_fan` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
The cooling fan runs with the heater and continues cooling after the heater turns off.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| Heater | BOOL | Input | X000 | TRUE when the heater ON command or feedback is active |
| FanOverloadOK | BOOL | Input | X001 | TRUE when the fan overload relay is healthy |
| Fan | BOOL | Output | Y000 | Fan contactor command |
| OffTimer | TON | Timer | T0 | 30.000 ms = K300 at a 100 ms time base |

## Operation
- Heater TRUE and FanOverloadOK TRUE → fan runs, TON resets.
- Heater FALSE → fan seals in and TON counts 30 s. When Q turns ON, the fan stops; TON resets on the next scan because Fan is FALSE.
- Heater turns ON again during the delay → TON resets, fan runs continuously. Overload stops the fan immediately and cancels the delay.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON OffTimer 30000 ms | `(NOT Heater AND Fan AND FanOverloadOK)` | Count when the heater is off, the fan remains on from the previous scan and protection is healthy. |
| r2 | OUT Fan | `(FanOverloadOK AND (Heater OR (Fan AND NOT OffTimer.Q)))` | Heater on or seal-in during the delay; overload trip has priority. |

## Wiring and safety
- NC overload relay 95–96 → X001, also wire a protective contact in series with the contactor coil outside the PLC.
- E-Stop uses a hardwired safety circuit outside the PLC. If fan loss can cause overheating, use a hardware interlock to switch off the heater, independent overtemperature protection and fan feedback; the template only generates the fan command.
- Verify that restart while Heater remains on is acceptable under the risk assessment; add a separate permissive circuit if manual reset is required.

## Assumptions
- Internal design for fan/heater, based on the FX3 manual off-delay example.
- Non-retentive cold start; if the heater is off, the fan does not run or automatically start a delay.
- Fixed preset 30.000 ms, ET is not read. The ST/IL model treats the first TRUE scan as t=0: Q turns ON at scan 301 (after 300 scan intervals of 100 ms). Actual CPU timing varies with tick and scan cycle.
- An overload cancels the active delay. If protection recovers while Heater remains TRUE, the fan automatically runs on cooling demand; if Heater FALSE, the fan remains off. Review the restart policy.
- Addresses are examples only; verify the timer configuration and I/O module.

### Target PLC-specific instructions
- FX3U provides STMR/FNC65 (42ccf0ec3a21 p.103), reserve the timer and bit group for STMR; or use TON as in the template.
- CODESYS Standard: call the TOF instance every scan with IN = Heater AND FanOverloadOK, PT = T#30s; Siemens S7-1200 uses TOF with an instance DB and Q tag (IEC 63b123cc9026 pp.40–41; Siemens 2858fe1bb0a9 pp.201–206). FX5 provides TOF/TOF_10 (31932c6bc71b pp.1395–1396). To preserve the overload delay cancellation policy, add a seal-in permissive bit set when the heater and protection are healthy, reset when protection is lost or TOF.Q FALSE; gate the fan with this bit, TOF.Q and protection. Do not gate Q with protection alone because recovery during the delay may restart the fan when the heater is already off.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source; edit this file and re-export. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | FX3U mnemonic for entry into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/off_delay_fan/program.ladder.json --out 30_templates/G02_timer_counter/off_delay_fan`

## Tests

4 scenarios, 1359 scans; per-scan invariants: `NOT (Fan AND NOT FanOverloadOK)`, `NOT (Heater AND FanOverloadOK AND NOT Fan)`, `NOT (Fan AND OffTimer.Q)`.
- cold start and exact 30 s boundary
- heater turns on again just before the delay expires and restarts the full 30 s count
- overload during delay, recovery with heater off
- overload priority when heater turns on simultaneously and recovery

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only off_delay_fan --no-report`.
Not yet imported/compiled in GX Works, CODESYS, TIA Portal or run on a physical PLC.

## Sources
- 42ccf0ec3a21, pp.100–102: FX3 timer, time base and accuracy.
- 42ccf0ec3a21, pp.103–103: Off-delay timer and STMR example.
- 42ccf0ec3a21, pp.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 63b123cc9026, pp.40–41: IEC 61131-3 (1996), TOF and timing diagram.
- 2858fe1bb0a9, pp.201–206: S7-1200 TOF, instance DB, update timing.
- 31932c6bc71b, pp.1395–1396: FX5 TOF and TOF_10.

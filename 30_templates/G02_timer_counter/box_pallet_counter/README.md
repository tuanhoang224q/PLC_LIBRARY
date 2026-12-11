# Count 6 products/box and 4 boxes/pallet

`box_pallet_counter` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Pack 6 products/box, 4 boxes/pallet; generate a box-change pulse.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| PartSensor | BOOL | Input | X000 | TRUE when a product is detected |
| ResetPB | BOOL | Input | X001 | Clear both levels |
| BoxFull | BOOL | Output | Y000 | One-scan pulse when the count reaches 6 |
| PalletFull | BOOL | Output | Y001 | Remains TRUE when 4 boxes are counted |
| PartPulse | BOOL | Internal | M0 | Sensor rising-edge pulse |
| PartPrev | BOOL | Internal | M1 | Sensor state from the previous scan |
| BoxCount | CTU | Counter | C0 | CTU K6 |
| PalletCount | CTU | Counter | C1 | CTU K4 |

## Operation
- Each rising edge of PartSensor increments BoxCount; the 6th edge pulses BoxFull for exactly one scan and increments PalletCount.
- The next scan uses the previous BoxFull to reset C0; because the sensor was TRUE in the previous scan, a new valid rising edge cannot occur yet.
- The 4th box (24th product) turns PalletFull ON; further counting is inhibited until ResetPB.
- ResetPB clears both levels, even when coincident with a sensor edge or when the pallet is full.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT PartPulse | `(PartSensor AND NOT PartPrev)` | Generate a rising-edge pulse from the input image. |
| r2 | OUT PartPrev | `PartSensor` | Store the input state every scan, even during reset or when the pallet is full. |
| r3 | CTU BoxCount K6 | CU: `(PartPulse AND NOT BoxFull AND NOT PalletFull AND NOT ResetPB)`; RESET: `(ResetPB OR BoxFull)` | BoxFull from the previous scan automatically resets C0; inhibit counting when the pallet is full. |
| r4 | OUT BoxFull | `BoxCount.Q` | Box-change pulse in the scan of the 6th product. |
| r5 | CTU PalletCount K4 | CU: `(BoxFull AND NOT ResetPB)`; RESET: `ResetPB` | Count the BoxFull edge in the same scan; reset the pallet count on ResetPB. |
| r6 | OUT PalletFull | `PalletCount.Q` | Maintain the full indication until ResetPB. |

## Wiring and safety
- BoxFull is a one-scan logic signal and does not directly control the box-change mechanism; a handshake, position confirmation and interlocks are required on an actual machine.
- PalletFull must be used to stop the product feed through an external control circuit; the template does not control the mechanism.
- E-Stop must use a hardwired circuit/safety relay external to the PLC. If mutually exclusive loads are added, hardwired cross-interlocks are required.
- Check actual signals, noise filtering, response time and minimum pulse width before operating the machine.

## Assumptions
- BoxFull is a one-scan pulse and requires a separate pulse receiver/handshake mechanism. PalletFull remains set until ResetPB.
- C0 automatically resets in the scan immediately after BoxFull. Because the sensor had a rising edge in the full-count scan, the next scan cannot have a new rising edge; the earliest edge is in the following scan, so no observable edge is lost.
- Ignore products when the pallet is full; ResetPB has priority, and a sensor held TRUE through reset release is not counted.
- Cold start is non-retentive; fixed preset; the profile does not read CV or use independent edge detection or arithmetic.
- The sensor must remain stable ON/OFF long enough for the PLC to sample it; pulses shorter than a scan may be missed, and noise may cause extra counts.
- Example addresses; X/Y are octal. Check non-retentive memory areas and actual I/O configuration.
- Ideal test scan of 100 ms; edges are observed at scan intervals, with a delay of up to one scan and possible missed short pulses.
- FX3U: OUT Cn Kpreset and RST Cn; for fast pulses, select a high-speed counter appropriate for the CPU (42ccf0ec3a21 pp.108, 217).
- FX5: R_TRIG (called every scan) and CTU with CU/R/PV/Q/CV pins may be used (31932c6bc71b pp.1378, 1382–1383).
- Siemens S7-1200: use IEC CTU with a separate, non-retentive instance DB; if saturation at PV is required, inhibit CU after Q indicates full and retain reset priority; use HSC if the scan cannot capture all edges (2858fe1bb0a9 pp.210–211). Verify reset behavior and data types on the target CPU.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source; edit and export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | FX3U mnemonic for import into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/box_pallet_counter/program.ladder.json --out 30_templates/G02_timer_counter/box_pallet_counter`

## Testing

5 scenarios / 381 scans; invariants for every scan: `NOT (BoxFull AND ResetPB)`, `NOT (PalletFull AND ResetPB)`, `NOT (BoxFull AND NOT PartPulse)`.
- 24 products at the maximum edge rate, four BoxFull pulses
- Hold the sensor active at the 6th product, automatic reset, no recounting
- Reset takes priority at the 6th edge and clears partial counts
- Reset at the 24th edge, clearing both levels
- Reset after the pallet is full, with counting inhibited until reset

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only box_pallet_counter --no-report`.
Not yet imported/compiled in GX Works, CODESYS, TIA Portal or run on an actual PLC.

## Sources
The application logic is an internal design; a search for product/box/pallet counting terms in the text repository found no matching application example. The documents below confirm instruction semantics and hardware limitations (1-based PDF page numbers).
- 42ccf0ec3a21, pp.105–108: 16-bit Counter C0–C99, edge counting, saturation, scan rate; example K10.
- 42ccf0ec3a21, tr.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21, pp.216–217: RST counter, example C0 K10.
- 31932c6bc71b, p.1378: FX5 R_TRIG generates a one-scan pulse.
- 31932c6bc71b, tr.1382–1383: FX5 CTU, CU/R/PV/Q/CV.
- 2858fe1bb0a9, pp.210–211: S7-1200 CTU, scan rate limitations, instance and state retention.

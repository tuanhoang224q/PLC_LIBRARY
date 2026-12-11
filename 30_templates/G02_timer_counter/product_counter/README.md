# Count products in batches of 10 and stop the conveyor

`product_counter` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
The conveyor counts products in batches of 10, signals completion and stops feeding.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Start pushbutton |
| StopOK | BOOL | Input | X001 | TRUE when the Stop circuit is healthy |
| PartSensor | BOOL | Input | X002 | TRUE when a product is detected |
| ResetPB | BOOL | Input | X003 | Clear batch and stop |
| ConveyorRun | BOOL | Output | Y000 | Conveyor run command |
| BatchDone | BOOL | Output | Y001 | Indicate that 10 products have been counted |
| StartPulse | BOOL | Internal | M0 | Start rising-edge pulse |
| StartPrev | BOOL | Internal | M1 | Start from previous scan |
| PartPulse | BOOL | Internal | M2 | Sensor rising-edge pulse |
| PartPrev | BOOL | Internal | M3 | Sensor state from previous scan |
| BatchCount | CTU | Counter | C0 | CTU K10 |

## Operation
- Press Start when StopOK is healthy to latch the run command; only sensor edges while running are counted.
- The 10th edge turns BatchDone ON and ConveyorRun OFF in the same scan.
- ResetPB clears the batch and stops; a new Start edge is required. Stop retains the count; Start does not clear the batch.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Detect the Start edge before updating memory. |
| r2 | OUT StartPrev | `StartPB` | Update Start memory even during stop/reset. |
| r3 | OUT PartPulse | `(PartSensor AND NOT PartPrev)` | Detect the sensor edge independently of the run condition. |
| r4 | OUT PartPrev | `PartSensor` | Update sensor memory every scan. |
| r5 | CTU BatchCount K10 | CU: `(PartPulse AND ConveyorRun AND StopOK AND NOT ResetPB)`; RESET: `ResetPB` | Count only when running from the previous scan, StopOK is healthy and reset is inactive. |
| r6 | OUT BatchDone | `BatchCount.Q` | Signal batch completion in the scan that counts the 10th product. |
| r7 | OUT ConveyorRun | `(StopOK AND NOT ResetPB AND NOT BatchDone AND (StartPulse OR ConveyorRun))` | Seal-in, with Stop/reset/batch completion taking priority to switch off. |

## Wiring and safety
- NC Stop pushbutton → StopOK TRUE when healthy; connect overload protection to the appropriate control circuit.
- ConveyorRun is only a command; contactor/inverter feedback and conveyor inertia compensation are required to prevent products from exceeding the batch count.
- E-Stop must use a hardwired circuit/safety relay external to the PLC. If mutually exclusive loads are added, hardwired cross-interlocks are required.
- Check actual signals, noise filtering, response time and minimum pulse width before operating the machine.

## Assumptions
- Only ResetPB clears the batch; Start does not clear it. Reset stops the conveyor; release and press Start again.
- Accept sensor edges only when ConveyorRun was TRUE in the previous scan and StopOK is currently TRUE. Edges in the same scan as Start or Stop/reset are ignored; holding the sensor active through restart does not increment the count.
- Stop retains the current count; a new Start resumes the batch if incomplete.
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

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/product_counter/program.ladder.json --out 30_templates/G02_timer_counter/product_counter`

## Testing

5 scenarios / 194 scans; invariants for every scan: `NOT (ConveyorRun AND NOT StopOK)`, `NOT (ConveyorRun AND BatchDone)`, `NOT (ConveyorRun AND ResetPB)`, `NOT (BatchDone AND ResetPB)`.
- Held sensor, exactly 10 edges, lockout after batch completion and Start does not clear the batch
- Reset priority on the 10th edge with simultaneous Start
- Stop priority, holding Start does not cause automatic restart and the count is retained
- Reset after batch completion, sensor held high does not cause false counts
- Sensor edges in the same scan as Start or Stop are ignored

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only product_counter --no-report`.
Not yet imported/compiled in GX Works, CODESYS, TIA Portal or run on an actual PLC.

## Sources
The application logic is an internal design; a search for product/box/pallet counting terms in the text repository found no matching application example. The documents below confirm instruction semantics and hardware limitations (1-based PDF page numbers).
- 42ccf0ec3a21, pp.105–108: 16-bit Counter C0–C99, edge counting, saturation, scan rate; example K10.
- 42ccf0ec3a21, tr.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21, pp.216–217: RST counter, example C0 K10.
- 31932c6bc71b, p.1378: FX5 R_TRIG generates a one-scan pulse.
- 31932c6bc71b, tr.1382–1383: FX5 CTU, CU/R/PV/Q/CV.
- 2858fe1bb0a9, pp.210–211: S7-1200 CTU, scan rate limitations, instance and state retention.

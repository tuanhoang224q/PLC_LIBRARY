# Cyclic single-direction traffic light

`traffic_light` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Simulation, Ladder training, and experimental PLC/training rigs. The application logic is an internal design; the reference documentation only confirms the instructions and sequential programming structure.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| Run | BOOL | Input | X000 | Maintained switch |
| Green | BOOL | Output | Y000 |  |
| Yellow | BOOL | Output | Y001 |  |
| Red | BOOL | Output | Y002 |  |
| CycleDone | BOOL | Internal | M0 | Cycle reset bit for the next scan |
| GreenTimer | TON | Timer | T0 | 10000 ms |
| YellowTimer | TON | Timer | T1 | 3000 ms |
| RedTimer | TON | Timer | T2 | 10000 ms |

## Operation
- Run ON → green 10 s → yellow 3 s → red 10 s → repeat; timers are cascaded via Q, and CycleDone resets the entire chain on the next scan.
- Exactly one light is on in every scan while Run is active. Run OFF turns all three off and resets the timers; when switched on again, the cycle starts with green.
- Nominal preset 10/3/10 s; in the model, initial green 10,0 s, subsequent cycles 10,1 s; yellow 3,0 s; red 10,1 s. No dark scan while Run ON.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON GreenTimer 10000 ms | `(Run AND NOT CycleDone)` | Times the 10 s green phase. |
| r2 | TON YellowTimer 3000 ms | `GreenTimer.Q` | Times the 3 s yellow phase after green ends. |
| r3 | TON RedTimer 10000 ms | `YellowTimer.Q` | Times the 10 s red phase after yellow ends. |
| r4 | OUT CycleDone | `RedTimer.Q` | Ends the cycle; resets the TON chain on the next scan. |
| r5 | OUT Green | `(Run AND NOT GreenTimer.Q)` | Green before the green timer expires. |
| r6 | OUT Yellow | `(Run AND GreenTimer.Q AND NOT YellowTimer.Q)` | Yellow after green, before the yellow timer expires. |
| r7 | OUT Red | `(Run AND NOT Green AND NOT Yellow)` | Red when Run is active and the other two lights are off. |

## Wiring and safety
- Run switch → X000, Y outputs → test lamps of suitable voltage; check the module, power supply and load current.
- Real traffic control requires a dedicated traffic signal controller compliant with local regulations, with independent green-green conflict monitoring (conflict monitor). This template is not a substitute for that equipment.
- Loads that pose a hazard when energized simultaneously require a hardwired interlock external to the PLC. The training rig E-Stop must be a hardwired safety circuit external to the PLC; the template does not handle E-Stop.
- FX3U can represent the phase sequence using STL with state relay S (42ccf0ec3a21 pp.97–98). FX5 has SFC (51d7829ad405 p.7) and FB TON/TON_10 (31932c6bc71b p.1393). Siemens S7-1500 has GRAPH, and S7-1200 uses LAD with IEC TON and a separate instance DB (fed04eaddbee p.11; 2858fe1bb0a9 p.201). These are sequential implementation options for the training rig; timing and mapping must be checked on the target CPU.

## Assumptions
- For educational use, simulation or experimental PLC/training rigs only; internal design.
- Real traffic control requires a dedicated traffic signal controller compliant with local regulations, with independent green-green conflict monitoring (conflict monitor). This template is not a substitute for that equipment.
- Loads that pose a hazard when energized simultaneously require a hardwired interlock external to the PLC. The training rig E-Stop must be a hardwired safety circuit external to the PLC; the template does not handle E-Stop.
- Run is a maintained switch that enables simulation. Octal X/Y addresses are examples only; variables are non-retentive. If StopOK or protection …OK signals are added, TRUE indicates healthy status.
- Fixed presets in multiples of 100 ms; read Q only after the timer call rung, do not use ET/CV, and do not change presets during operation.
- 100 ms model: the first TRUE scan of TON has ET=0, and Q goes high on scan P/100+1 (counting from 1). The timer reset cycle adds up to 1 scan to each adjacent phase; actual timing depends on the CPU, scan and I/O update.
- Run OFF immediately turns all lights off; Run ON again restarts from the beginning of the green phase.
- On the chain reset scan, green is already on and GreenTimer has not started timing; red remains on during the final Q scan of RedTimer. Initial green 100 scans, subsequent green phases 101 scans; yellow 30 scans, red 101 scans in the 100 ms model.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source; edit here and export again. |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | FX3U Mnemonic for import into GX Works |
| program.plcopen.xml | PLCopen LD TC6 2.01 |
| siemens_lad.md | Description of TIA Portal LAD networks |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/traffic_light/program.ladder.json --out 30_templates/G02_timer_counter/traffic_light`

## Testing

4 scenarios, 1222 scans per model; 5 invariants checked on every scan.
- two cycles and TON boundaries
- stop immediately before green ends and restart
- stop during yellow
- cold start with lights off and stop just as the cycle ends

Invariants: `NOT (Green AND Yellow)`, `NOT (Green AND Red)`, `NOT (Yellow AND Red)`, `NOT Run OR (Green OR Yellow OR Red)`, `Run OR NOT (Green OR Yellow OR Red)`.

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only traffic_light --no-report`.
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- 42ccf0ec3a21 pp.97–98 — State relay and STL/SFC for step control; step transition example.
- 42ccf0ec3a21 p.100 — FX3U timer with a 100 ms time base, T0–T199 range; non-retentive timer resets when the enabling condition is lost.
- 42ccf0ec3a21 p.102 — Preset K, 10-second example and accuracy dependent on the coil execution cycle.
- 42ccf0ec3a21 pp.185–188 — LD/LDI and OUT for Y, M, T; timer preset K.
- 42ccf0ec3a21 pp.190–193 — AND/ANI in series, OR/ORI in parallel.
- 51d7829ad405 p.7 — FX5 supports SFC, representing step sequences and execution conditions.
- 31932c6bc71b p.1393 — FX5 TON(_E), TON_10(_E), on-delay FB.
- 2858fe1bb0a9 p.201 — S7-1200 IEC TON, IN/PT/Q/ET and instance DB.
- fed04eaddbee p.11 — GRAPH is available on S7-1500 and unavailable on S7-1200.
- Page references use 1-based PDF page numbers. No traffic light control Ladder example was found in the text corpus using the keywords traffic light/traffic signal; document 22256a8f4e25 p.2674 only covers light maintenance and is not used as a logic source.

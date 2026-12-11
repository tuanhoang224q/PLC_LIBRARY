# Two-direction A/B intersection traffic lights with all-red intervals

`traffic_crossroad` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Simulation, Ladder training, and experimental PLC/training rigs. The application logic is an internal design; the reference documentation only confirms the instructions and sequential programming structure.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| Run | BOOL | Input | X000 | Maintained switch |
| AGreen | BOOL | Output | Y000 |  |
| AYellow | BOOL | Output | Y001 |  |
| ARed | BOOL | Output | Y002 |  |
| BGreen | BOOL | Output | Y003 |  |
| BYellow | BOOL | Output | Y004 |  |
| BRed | BOOL | Output | Y005 |  |
| CycleDone | BOOL | Internal | M0 | Cycle reset bit for the next scan |
| AGreenTimer | TON | Timer | T0 | 10000 ms |
| AYellowTimer | TON | Timer | T1 | 3000 ms |
| ClearABTimer | TON | Timer | T2 | 1000 ms |
| BGreenTimer | TON | Timer | T3 | 10000 ms |
| BYellowTimer | TON | Timer | T4 | 3000 ms |
| ClearBATimer | TON | Timer | T5 | 1000 ms |

## Operation
- Run ON: A green 10 s → A yellow 3 s → all red 1 s → B green 10 s → B yellow 3 s → all red 1 s → repeat.
- Exactly one light is on in each direction. B green/yellow also have A cross-interlock contacts; each direction is red when its green/yellow lights are off.
- Run OFF immediately switches to all red and resets the TON sequence; Run ON restarts from A green. This is a simulation command while the CPU and power supply are still operating.
- In the 100 ms model, the A→B all-red interval lasts 10 scans (1,0 s); B→A lasts 11 scans (1,1 s). A green lasts 10,0 s in the first cycle and 10,1 s after reset. Other phases match their presets.
- Simultaneous Night/FlashYellow in both directions is excluded because it violates the mandatory invariant prohibiting green/yellow in both directions in any scan.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON AGreenTimer 10000 ms | `(Run AND NOT CycleDone)` | Pha A xanh 10 s. |
| r2 | TON AYellowTimer 3000 ms | `AGreenTimer.Q` | A yellow phase for 3 s. |
| r3 | TON ClearABTimer 1000 ms | `AYellowTimer.Q` | All-red interval before switching from A to B: 1 s. |
| r4 | TON BGreenTimer 10000 ms | `ClearABTimer.Q` | Pha B xanh 10 s. |
| r5 | TON BYellowTimer 3000 ms | `BGreenTimer.Q` | B yellow phase for 3 s. |
| r6 | TON ClearBATimer 1000 ms | `BYellowTimer.Q` | All-red interval before switching from B to A: 1 s. |
| r7 | OUT CycleDone | `ClearBATimer.Q` | End of cycle; reset the TON sequence in the next scan. |
| r8 | OUT AGreen | `(Run AND NOT AGreenTimer.Q)` | A green at the start of the cycle. |
| r9 | OUT AYellow | `(Run AND AGreenTimer.Q AND NOT AYellowTimer.Q)` | A yellow before the all-red interval. |
| r10 | OUT ARed | `(NOT AGreen AND NOT AYellow)` | A red if A is neither green nor yellow, including Run OFF. |
| r11 | OUT BGreen | `(Run AND ClearABTimer.Q AND NOT BGreenTimer.Q AND NOT AGreen AND NOT AYellow)` | B green after the all-red interval and when A is neither green nor yellow. |
| r12 | OUT BYellow | `(Run AND BGreenTimer.Q AND NOT BYellowTimer.Q AND NOT AGreen AND NOT AYellow)` | B yellow with cross-interlock against A. |
| r13 | OUT BRed | `(NOT BGreen AND NOT BYellow)` | B red if B is neither green nor yellow, including Run OFF. |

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
- Run OFF: both directions are red in the powered model; switching back on starts with A green. Loss of power does not guarantee red; there is no separate startup all-red interval.
- Night mode with simultaneous flashing of both yellow lights is excluded because it violates the unconditional invariant prohibiting A green/yellow and B green/yellow at the same time.
- 100 ms model: initial A green 100 scans, 101 scans after reset; A yellow 30; A→B all red 10; B green 100; B yellow 30; B→A all red 11 scans. Deviation of +1 scan in the two phases adjacent to the cycle reset.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source; edit here and export again. |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | FX3U Mnemonic for import into GX Works |
| program.plcopen.xml | PLCopen LD TC6 2.01 |
| siemens_lad.md | Description of TIA Portal LAD networks |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/traffic_crossroad/program.ladder.json --out 30_templates/G02_timer_counter/traffic_crossroad`

## Testing

4 scenarios, 1525 scans per model; 10 invariants checked on every scan.
- two cycles, checking the full all-red interval
- stop during B green and restart
- stop on the scan immediately before the A→B all-red interval ends
- all-red cold start and stop as the cycle ends

Invariants: `NOT (AGreen AND AYellow)`, `NOT (AGreen AND ARed)`, `NOT (AYellow AND ARed)`, `NOT (BGreen AND BYellow)`, `NOT (BGreen AND BRed)`, `NOT (BYellow AND BRed)`, `NOT ((AGreen OR AYellow) AND (BGreen OR BYellow))`, `AGreen OR AYellow OR ARed`, `BGreen OR BYellow OR BRed`, `Run OR (ARed AND BRed)`.

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only traffic_crossroad --no-report`.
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

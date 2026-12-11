# Periodic lubrication 60 s wait / 5 s pump

`interval_lubrication` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Periodic lubrication pump for machines with a run signal and pressure permissive.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| MachineRun | BOOL | Input | X000 | Machine run command |
| LubeTestPB | BOOL | Input | X001 | Test pushbutton when the machine is stopped |
| PressureOK | BOOL | Input | X002 | TRUE when pressure permits operation |
| LubePump | BOOL | Output | Y000 | Lubrication pump command |
| CycleDone | BOOL | Internal | M0 | Pumping phase completed in the previous scan |
| IntervalTimer | TON | Timer | T0 | 60 s |
| PumpTimer | TON | Timer | T1 | 5 s |

## Operation
- MachineRun and PressureOK TRUE: wait 60 s, pump for 5 s, then repeat.
- CycleDone records the end of the pumping phase to reset the wait timer in the next scan.
- MachineRun FALSE resets both timers; hold LubeTestPB for manual operation when stopped and PressureOK TRUE. Loss of PressureOK stops the pump immediately.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | TON IntervalTimer 60000 ms | `(MachineRun AND PressureOK AND NOT CycleDone)` | Wait 60 s; CycleDone from the previous scan resets the cycle. |
| r2 | TON PumpTimer 5000 ms | `IntervalTimer.Q` | Time the pumping phase. |
| r3 | OUT CycleDone | `PumpTimer.Q` | End of pumping phase; reset the cycle in the next scan. |
| r4 | OUT LubePump | `(PressureOK AND ((MachineRun AND IntervalTimer.Q) OR (NOT MachineRun AND LubeTestPB)))` | Automatic pumping or manual testing when stopped. |

## Wiring and safety
- Use appropriate motor protection and hardwired pressure interlocks; E-Stop external to the PLC.
- Verify that PressureOK permits operation immediately before the pump starts.

## Assumptions
- Internal design; 60 s is the waiting phase, followed by 5 s of pumping. The interval between consecutive starts is approximately 65 s.
- PressureOK TRUE permits pump startup and continued operation; loss of pressure stops both automatic and manual operation and resets the timers; upon recovery, wait the full 60 s again.
- LubeTestPB is a hold-to-run pushbutton for operation when the machine is stopped. Holding the pushbutton when the machine stops or PressureOK recovers initiates manual operation.
- Fixed preset 60000/5000 ms. A 100 ms scan treats the first TRUE observation as t=0: wait timer Q at observation 601, pump on for 51 scans, interval between starts 652 scans (65,2 s).
- If PressureOK only becomes available after the pump starts, a different interlock design is required. E-Stop and pump protection use hardwired circuits.
- X/Y octal, M/T decimal; check the I/O configuration and CPU memory areas. Profile supports fixed presets only, with no ET/CV reading; account for actual scan and timer tick errors.
- FX3U has STMR (FNC 65) or ALT for flicker (42ccf0ec3a21 PDF p. 103). FX5 has TP/TON (31932c6bc71b PDF pp. 1391–1394); Siemens has TP/TON and self-resetting timers (2858fe1bb0a9 PDF pp. 201–204, 206). If using TP, still inhibit the output and verify reset when the enabling condition is lost.

## File

| File | Contents |
|---|---|
| program.ladder.json | Source of truth; edit and re-export. |
| program.st | ST CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U cho GX Works |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | LAD networks for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/interval_lubrication/program.ladder.json --out 30_templates/G02_timer_counter/interval_lubrication`

## Testing

4 scenarios, 4640 scans per model; invariants for each scan: `NOT (LubePump AND NOT PressureOK)`, `NOT (LubePump AND NOT MachineRun AND NOT LubeTestPB)`.
- two cycles and timer boundaries
- pressure loss during pumping and recovery
- stop during waiting and pumping
- manual operation when stopped and pressure is healthy

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only interval_lubrication --no-report`.
Not yet imported/compiled in GX Works, CODESYS, or TIA Portal, and not yet run on a physical PLC.

## Sources
- Application logic is an internal design; no corresponding example has been found in the repository.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 100–100 – Standard FX3U 100 ms timer, reset when the enabling condition is lost.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 102–102 – Preset K and timer accuracy.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 185–193 – LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 202–203 – ORB and ANB.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), PDF pp. 103–103 – Two-phase flicker example and STMR/ALT.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, PDF pp. 206–206 – Periodic self-resetting timer example.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), PDF pp. 1391–1392 – FX5 TP generates a pulse with a preset width.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), PDF pp. 1393–1394 – FX5 TON and TON_10.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, PDF pp. 201–204 – Siemens IEC TON and TP.

# Tank level, supply pump and drain valve control

`tank_level_pump_valve` · phase 6.9 · `core_scan_v1` · software_checked

## Use cases

Training rig for tank level control using four digital switches, one supply pump, one inlet valve and one drain valve. Based on the pump_duty_standby and tank_mixing samples; functions and I/O reference Project_02_Tank_Level (MIT).

## Variables and mapping

| Variable | FX3U | S7-1200 | Description |
|---|---|---|---|
| StopOK | X000 | I0.0 | NC emergency stop, TRUE when healthy |
| Reset | X001 | I0.1 | Reset button |
| ModeAuto | X002 | I0.2 | TRUE Auto, FALSE Manual |
| LevelLowLow | X003 | I0.3 | Receiving tank empty level |
| LevelLow | X004 | I0.4 | Filling start threshold when level is lost |
| LevelHigh | X005 | I0.5 | Filling stop threshold |
| LevelHighHigh | X006 | I0.6 | Overflow level |
| ManDrain | X007 | I0.7 | Hold-to-drain button |
| ManFill | X010 | I1.0 | Hold-to-fill button (additional) |
| SupplyLowOK | X011 | I1.1 | Sufficient suction source level (additional) |
| OverloadOK | X012 | I1.2 | Overload protection contact (additional) |
| PumpCmd | Y000 | Q0.0 | Supply pump |
| FillValve | Y001 | Q0.1 | Fill valve |
| DrainValve | Y002 | Q0.2 | Drain valve |
| RunLamp | Y003 | Q0.3 | Pump indicator |
| AlarmLamp | Y004 | Q0.4 | Fault indicator |
| DrainLamp | Y005 | Q0.5 | Drain indicator |
| ResetRise | M0 | M1.4 | Internal bit |
| PrevReset | M1 | M1.5 | Internal bit |
| SensorInvalid | M2 | M1.6 | Internal bit |
| Healthy | M3 | M1.7 | Internal bit |
| ResetOK | M4 | M2.0 | Internal bit |
| Permit | M5 | M2.1 | Internal bit |
| ManualReady | M6 | M2.2 | Internal bit |
| AutoDemand | M7 | M2.3 | Internal bit |
| FillRequest | M8 | M2.4 | Internal bit |
| DrainRequest | M9 | M2.5 | Internal bit |
| FaultOverflow | M10 | M0.1 | Internal bit |
| FaultDryRun | M11 | M0.2 | Internal bit |
| FaultSensor | M12 | M2.6 | Internal bit |
| FaultOverload | M13 | M2.7 | Internal bit |
| FaultFillTimeout | M14 | M1.2 | Internal bit |
| FaultDrainTimeout | M15 | M1.3 | Internal bit |
| FaultAny | M16 | M0.3 | Internal bit |
| MasterEnable | M17 | M0.0 | Internal bit |
| AutoMode | M18 | M0.4 | Internal bit |
| ManualMode | M19 | M0.5 | Internal bit |
| FillActive | M20 | M0.6 | Internal bit |
| DrainActive | M21 | M0.7 | Internal bit |
| TankEmpty | M22 | M1.0 | Internal bit |
| TankFull | M23 | M1.1 | Internal bit |
| FillTimer | T0 | DB_FillTimer | TON 120 s |
| DrainTimer | T1 | DB_DrainTimer | TON 180 s |

## Operation

- Auto: the pump and fill valve turn on when Low FALSE; seal in when Low TRUE, and stop when High TRUE. When High is no longer active but Low remains TRUE, the pump remains stopped.
- Manual: hold ManFill to fill up to High, and hold ManDrain to drain until LowLow FALSE. If both buttons are active, both loads stop. Both buttons must be released upon entering Manual.
- HighHigh overflow, loss of supply water, overload, inconsistent levels or timeout all latch the fault and turn off MCR and all loads. The alarm indicator remains continuously lit.
- Reset on the rising edge when conditions are healthy and the manual buttons are released; holding Reset inhibits the loads. Auto can run when Reset is released.

## Sequence/states

R1-R5 detect edges and confirm conditions. R6-R10 establish the permit, Auto demand, Manual operation and interlocking based on the previous scan load image. R11-R12 provide continuous monitoring with TON. R13-R19 latch and combine faults; R20 MCR. R21-R32 write loads and statuses. Direct transition from filling to draining or vice versa includes at least one scan with both loads off.

## Safety

StopOK FALSE stops immediately within the scan, as do loss of supply water and overload. Levels must satisfy HighHigh implies High, High implies Low, and Low implies LowLow. No automatic restart after emergency stop/fault until a valid Reset edge occurs. E-stop, overload protection, overflow protection, supply dry-run protection and interlocking must have independent hardwired circuits according to the equipment design.

## Differences from the original

The original uses the receiving tank LowLow for 5 s dry-run monitoring. When the receiving tank is empty, this can prevent valid filling. The template uses a separate SupplyLowOK at the suction source, with an immediate trip on loss of level; the receiving tank LowLow only limits draining. Retains the original I/Q/M addresses and adds ManFill, SupplyLowOK, OverloadOK and auxiliary bits. Adds switch sequence checks, edge-triggered reset, interlocking, Manual button-release conditions, fill/drain timeout monitoring and a continuous alarm indication. Independently designed Ladder-IR; no copying of the printed Ladder.

## Assumptions

Receiving tank switches are TRUE when submerged. StopOK, SupplyLowOK, OverloadOK are TRUE when healthy. Fill timeout of 120 s and drain timeout of 180 s are training rig parameters. TON is called every scan, with ET=0 on the first IN TRUE; loss of the condition exactly at the boundary takes priority in stopping the timer. All bits are non-retentive on cold start. Load commands represent running status; contactor/valve feedback is not implemented.

## Testing

- `python tools/ladder_ir.py validate 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json`: VALID.
- `python tools/ladder_ir.py export 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json --out 30_templates/G09_projects/tank_level_pump_valve`: EXPORTED; re-export is byte-identical. On Windows, set newline LF in the export process to comply with repo conventions.
- `python tools/evaluate_templates.py --group G09_projects --only tank_level_pump_valve --no-report`: 34 checks passed.
- `python tools/plc_validate.py --template tank_level_pump_valve`: ok true, 16/16 cases passed.
- `python tools/plc_lint.py 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json`: 0 error, 0 warning, 4 info L011 due to intentional reading of the previous scan image.
- `python tools/mutate_templates.py --group G09_projects --only tank_level_pump_valve --all --targets ".*"`: 38/40; the two equivalent mutations are removal of /DrainValve at r21 (r9 already inhibits it) and /PumpCmd at r23 (r7-r10 make fill/drain requests mutually exclusive). Retain both redundant contacts directly at the load coil.

## Sources

- f68fdb80e0e9, pp. 1-2: Project_02_Tank_Level, I/O table and requirements (MIT).
- 42ccf0ec3a21, pp. 90-103, 185-193, 202-204: memory areas, timer, contacts/OUT, FX3U ANB/ORB.
- 31932c6bc71b, pp. 54-55: contacts, OUT, OUT T FX5U.
- 2858fe1bb0a9, pp. 81-95, 201-206: memory areas and TON S7-1200.
- 63b123cc9026, trang 40-41: TON IEC.

## Limitations

For learning and training rigs only; not a safety program. Does not detect sensors stuck in a valid combination, loss of flow while the pump command remains on, stuck valves, or contactor feedback. Not yet tested on an actual IDE/PLC.

# G09_projects – Integrated sample projects (phase 6.9, S43)

5 complete training rig projects. Each project combines multiple G01–G08 blocks: latch/seal-in, edge detection, Auto/Manual, one-hot steps, timeout, latched alarm, MCR logic, analog scaling, PI, VFD adapter. Functions and I/O tables are taken from five MIT projects in `00_raw/21_PROJECTS/` (Project_01…05). Ladder-IR is **redesigned**, without copying the original Ladder. Differences from the original are documented in the "Differences from the original" section of each sample README.

The verification level is **software_checked**: ST + FX3U IL models, PLCopen TC6 2.01 XSD and systematic mutation testing. Import or build in GX Works/TIA/CODESYS and execution on actual PLC hardware have not been performed. This is not a safety program.

## Template list

| Sample | Source (doc_id) | Profile | Rungs / cases | Main features |
|---|---|---|---|---|
| [conveyor_jam_auto_manual](conveyor_jam_auto_manual/README.md) | Project_01_Conveyor (`316d537c3afb` p.1) | core_scan_v1 | 21 / 15 | Single-zone conveyor: Auto/Manual, jam monitoring using entry/exit sensor timeout, latched alarm, mode changes require stopping and pressing Start again |
| [tank_level_pump_valve](tank_level_pump_valve/README.md) | Project_02_Tank_Level (`f68fdb80e0e9` pp.1–2) | core_scan_v1 | 32 / 16 | Tank level using 4 switches, supply pump + inlet valve + drain valve: switch sequence check, dry-run protection (SupplyLowOK), 120 s filling timeout and 180 s draining timeout, pump/drain valve interlock |
| [motor_dol_fault_hmi](motor_dol_fault_hmi/README.md) | Project_03_Motor_Control (`aa1f01fc1069` pp.1–2) | analog_v1 | 29 / 18 | Direct-on-line starting: Local/Remote HMI, latched E-Stop/overload/thermal faults, bidirectional contactor feedback monitoring of 1 s, start count |
| [pneumatic_pick_place_station](pneumatic_pick_place_station/README.md) | Project_04 Pick and Place (`6c11a7ce365e` pp.1–8) | analog_v1 | 116 / 81 | 14 one-hot steps, 10 step timeouts, valve interlocks, Single/Auto, good/reject sorting, DINT product counting |
| [pump_station_pid_vfd](pump_station_pid_vfd/README.md) | Project_05 Pump Station (`9d6386c3bf57` pp.1–12) | analog_v1 | 44 / 19 | One VFD pump: pressure scaling 0..27648 → 0..16 bar, PI, frequency ramp, latched high/low pressure trips and sensor faults, automatic restart prevention |

## General conventions

- StopOK/EStopOK/OverloadOK are TRUE when healthy. Stop has priority; after a fault, a Reset edge followed by Start is required, with no automatic restart. E-Stop and the safety circuit are independent hardware.
- Mutually exclusive loads are interlocked directly at the load coil, even when preceding conditions already exclude each other. Therefore, some mutations are intentionally equivalent.
- Each sample has a handwritten `vendor_project.md`: FX3U/FX5/S7-1200 address mapping and how to replace adapters (HMI, VFD, analog) with actual instructions, including doc_id + page references.
- The I/O table inherits the original where possible. Additional internal addresses are suggestions; check for conflicts in the target project.
- Edit only `program.ladder.json`, then run `python tools/ladder_ir.py export <json> --out <folder>`.

## Verification

```
python tools/evaluate_templates.py --group G09_projects
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G09_projects -Expected 5 -ReportPath tracking\template_xml_validation_g09.json
python tools/mutate_templates.py --group G09_projects --all --targets ".*"
python tools/plc_lint.py --all-templates
```

S43 results (remeasured by Claude):

- evaluate: 273 checks passed.
- XSD: 5/5.
- lint: 0 error, 0 warning.
- Mutations: conveyor_jam_auto_manual 14/14, tank_level_pump_valve 38/40, motor_dol_fault_hmi 28/34, pump_station_pid_vfd 29/30, pneumatic_pick_place_station 154/172.
- The equivalence rationale for each surviving mutation is documented in the sample README and `tracking/s43_review_sample.json`.

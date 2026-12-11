# G10_textbook_projects – Textbook-based sample projects (phase 6.10, S44)

5 training rig projects inspired by textbooks in `00_raw/20_TEXTBOOKS/`: AutomationDirect PLC Handbook (`6a68d631c972` pp.36–45) and Lessons In Industrial Instrumentation v2.33 (`22256a8f4e25` pp.747, 795–796, 851–857, 2533–2551; CC BY). The books only describe concepts and brief examples, without Ladder programs. Each template is a new design following repo conventions. The "Additional design beyond the textbook" section in each template README documents design additions not covered by the books (thresholds, timing, interlocks, error codes).

Verification level is **software_checked**: ST + FX3U IL models, PLCopen TC6 2.01 XSD and systematic mutation testing. Not yet imported or built in GX Works/TIA/CODESYS or run on actual PLCs. Not a safety program.

## Template list

| Template | Source (doc_id, PDF pages) | Profile | Rungs / cases | Main content |
|---|---|---|---|---|
| [motor_starter_permissive_reversing](motor_starter_permissive_reversing/README.md) | Handbook `6a68d631c972` pp.43–45; Lessons `22256a8f4e25` p.747 | core_scan_v1 | 33 / 35 | Reversing motor starter following the textbook permissive sequence: E-stop, Stop, overload, circuit breaker, opposite direction, coast-down 5 s, warning horn 3 s before running, contactor feedback monitoring 1 s |
| [ultrasonic_hopper_level_station](ultrasonic_hopper_level_station/README.md) | Handbook `6a68d631c972` pp.36–42 | analog_v1 | 38 / 26 | Hopper level measurement using a 4–20 mA ultrasonic sensor: scale distance → fill %, filtering, delayed low/high alarms, overfill trip, signal loss, Auto/Manual feeding |
| [trash_rack_screen_cleaner](trash_rack_screen_cleaner/README.md) | Lessons `22256a8f4e25` pp.795–796 (12.1), 851–857 (12.4) | core_scan_v1 | 37 / 21 | Wastewater trash rack cleaning: Off/Hand/Auto, start on level differential or timer, conveyor before rake, count stroke pulses, jam monitoring, retry up to 3 times before issuing a clog alarm |
| [cascade_temp_flow_control](cascade_temp_flow_control/README.md) | Lessons `22256a8f4e25` pp.2533–2541 (31.2) | analog_v1 | 56 / 25 | Temperature (master) → flow (slave) Cascade: two PI controllers with separate Ts, Local/Cascade/Manual, bumpless mode transfer, anti-windup, sensor fault, high-high trip |
| [ratio_blending_control](ratio_blending_control/README.md) | Lessons `22256a8f4e25` pp.2541–2551 (31.3–31.4) | analog_v1 | 33 / 20 | Pigment/base ratio control: SP pigment = ratio × measured base flow, limit clamping, run only when base is stable, ratio deviation alarm, sensor fault |

## General conventions

- StopOK/EStopOK/OverloadOK TRUE when healthy. Stop takes priority; after a fault, Reset on an edge and then Start again. E-Stop and the safety circuit are independent hardware.
- Analog templates: all DIV operations have EN to prevent a denominator of 0; no REAL EQ/NE. Effective PI sampling time is documented in README. PI is an educational example; actual equipment uses PID_Compact / FNC88.
- Cross-interlocks and MasterEnable are repeated directly at the load coil according to repo conventions. Therefore, some surviving mutations are intentionally equivalent; the reason for each is documented in the template README and `tracking/s44_review_sample.json`.
- Raw ranges, measurement scales and I/O addresses are assumptions or proposals, as specified in each template README.
- Edit only `program.ladder.json`, then run `python tools/ladder_ir.py export <json> --out <folder>`. `vendor_project.md` is written manually.

## Verification

```
python tools/evaluate_templates.py --group G10_textbook_projects
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G10_textbook_projects -Expected 5 -ReportPath tracking\template_xml_validation_g10.json
python tools/mutate_templates.py --group G10_textbook_projects --all --targets ".*"
python tools/plc_lint.py --all-templates
```

S44 results (independently remeasured by Claude):

- evaluate: 244 checks passed.
- XSD: 5/5.
- lint: 0 error; 1 warning L003 (the `Initialized` initialization flag of ultrasonic_hopper_level_station, intentional).
- Mutations: motor_starter_permissive_reversing 63/70, ultrasonic_hopper_level_station 30/31, trash_rack_screen_cleaner 35/40, cascade_temp_flow_control 27/28, ratio_blending_control 25/26.

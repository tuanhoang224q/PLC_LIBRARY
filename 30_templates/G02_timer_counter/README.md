# phase 6.2 – Application timer/counter templates (G02_timer_counter)

Each template is a Ladder-IR program (`program.ladder.json`, profile `core_scan_v1`). ST (CODESYS), FX3U mnemonics, PLCopen XML and LAD descriptions for Siemens are generated from this file. Each template has scan test cases. General conventions are the same as [G01_basic](../G01_basic/README.md).

| Template | Function | Timer/counter | Main invariant |
|---|---|---|---|
| [traffic_light](traffic_light/README.md) | Single-direction traffic light | 3 TON: 10 s / 3 s / 10 s | Run ON: exactly one light on; Run OFF: all lights off |
| [traffic_crossroad](traffic_crossroad/README.md) | Two-direction intersection with all-red phase transitions | 6 TON: 10/3/1/10/3/1 s | No simultaneous green/yellow in both directions; exactly one light per direction |
| [product_counter](product_counter/README.md) | Count products in batches and stop the conveyor when the batch is complete | C0 CTU K10 | ConveyorRun only when StopOK and the batch is incomplete; reset takes priority |
| [box_pallet_counter](box_pallet_counter/README.md) | Count products/box and boxes/pallet | C0 CTU K6, C1 CTU K4 | BoxFull lasts one scan; PalletFull remains set until reset and inhibits counting |
| [off_delay_fan](off_delay_fan/README.md) | Cooling fan with a 30-second off-delay controlled by Heater | OffTimer 30000 ms | `NOT (Fan AND NOT FanOverloadOK)` |
| [one_shot_toggle](one_shot_toggle/README.md) | Single pushbutton toggles the light state (one-shot toggle) | — | `NOT (Pulse AND NOT PushPB)` |
| [sequential_start](sequential_start/README.md) | Start M3 → M2 → M1; overload stops the upstream line | 2 TON × 5000 ms | Motor1 → Motor2 → Motor3 |
| [sequential_stop](sequential_stop/README.md) | Normal stop M1 → M2 → M3; protection stops all three | 4 TON × 5000 ms (2 start, 2 stop) | Motor1 → Motor2 → Motor3; any fault stops all motors |
| [jam_watchdog](jam_watchdog/README.md) | Monitor unchanged sensor state, latch the fault and stop the conveyor | TON 8 s | ConveyorRun ⇒ StopOK and no JamAlarm |
| [interval_lubrication](interval_lubrication/README.md) | Wait 60 s, pump for 5 s; manual test while stopped | 2 TON 60 s / 5 s | LubePump ⇒ PressureOK |

## Group-specific notes
- Profile has no edge contacts. The rising edge is implemented using a previous-scan memory bit: `Pulse := In AND NOT InPrev`, then in the next rung `InPrev := In`. On a real CPU, PLS/LDP (FX3U), R_TRIG (IEC/FX5, Siemens) can be used.
- TOF is unavailable. Off-delay is implemented using TON. On CODESYS/FX5/S7-1200, use the standard TOF (see README off_delay_fan).
- Preset timer/counter values are fixed in the program (profile does not yet support comparisons/arithmetic or reading ET/CV). To adjust presets from the HMI, Ladder-IR must be extended.
- The test model uses the first scan with input TRUE as t=0: TON preset P ms gives Q=TRUE on scan P/100 + 1 (100 ms scan). Each phase transition via an internal bit may take 1 additional scan.
- Traffic lights are for training, simulation and demonstration models only. Actual traffic control requires dedicated standards-compliant signal controllers with independent conflict monitoring. Nighttime flashing yellow mode has not been implemented.
- Application logic is designed internally, except for sequential start/stop, which has an example in the FX3 manual (42ccf0ec3a21 p.782). Sources cited in each template confirm timer/counter instructions and behavior.

## Verification
```
python tools/evaluate_templates.py --group G02_timer_counter
powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G02_timer_counter -Expected 10 -ReportPath tracking\template_xml_validation_g02.json
```
Verification level `software_checked`: schema, Ladder-IR semantics, stable export, PLCopen XSD, test cases on ST and IL models (ideal 100 ms scan), mutation testing with 27/27 mutants caught by tests. Not yet imported/compiled in the vendor IDE or run on a real PLC. Review of each flow: `tracking/s34_review_sample.json`.

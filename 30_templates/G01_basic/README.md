# Phase 6.1 ? Basic templates (G01_basic)

Each template is a Ladder-IR program (`program.ladder.json`). This file generates ST (CODESYS), FX3U mnemonics, PLCopen XML and a LAD description for Siemens. Each template has scan test cases.

| Template | Function | Timer | Main invariant |
|---|---|---|---|
| [motor_start_stop](motor_start_stop/README.md) | Motor start/stop with seal-in, thermal overload relay and indicator lamp | ? | `NOT (KM AND NOT StopOK)` |
| [forward_reverse](forward_reverse/README.md) | Motor reversing with interlock and minimum stop time | IdleTimer 1000 ms | `NOT (KM_Fwd AND KM_Rev)` |
| [star_delta](star_delta/README.md) | Star-delta starting with transition gap | StarTimer 5000 ms, GapTimer 200 ms | `NOT (KM_Star AND KM_Delta)` |
| [jog_run](jog_run/README.md) | Jog and continuous run | ? | `NOT (KM AND NOT StopOK)` |
| [latch_set_reset](latch_set_reset/README.md) | SET/RST latching with reset priority | ? | `NOT (Pump AND NOT StopOK)` |
| [blink](blink/README.md) | Blinking with two TONs (0.5 s off / 0.5 s on) | OffTimer 500 ms, OnTimer 500 ms | `NOT (Lamp AND NOT Enable)` |

## General conventions
- Stop/protection signals use "OK = TRUE when healthy" logic (NC Stop pushbutton, NC thermal overload relay). A broken wire reads FALSE, so the machine stops.
- Stop/protection always takes priority over Start. After protection trips, the machine does not restart automatically.
- Loads that are hazardous when energized simultaneously (forward/reverse, star/delta) require hardwired interlocks outside the PLC, in addition to program interlocks.
- E-Stop must be a hardwired safety circuit and must not be replaced by these templates.
- FX3U addresses are examples only. For FX5, Siemens or CODESYS, use actual project tags and addresses; look up memory areas with MCP `map_address`.

## Verification
```
python tools/evaluate_templates.py --group G01_basic
powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G01_basic -Expected 6 -ReportPath tracking\template_xml_validation.json
```
The verification level is `software_checked`: schema, Ladder-IR semantics, stable export, PLCopen XSD, test cases on ST and IL models (ideal 100 ms scan). Not yet imported/compiled in vendor IDEs or run on actual PLCs.

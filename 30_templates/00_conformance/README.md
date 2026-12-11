# Three phase 4 conformance examples

These examples check the representation contract and are not yet the phase 6 production template set.

| Directory | Function | FX3U mapping |
|---|---|---|
| start_stop | Seal-in with StopOK and Fault priority | Start X000, StopOK X001, Fault X002, Run Y000 |
| on_delay | 2-second on-delay; loss of Enable resets immediately | Enable X000, Delay T0, Done Y000 |
| count_three | Count three rising edges; reset priority | Pulse X000, Reset X001, Count C0, Reached Y000 |

Each example includes `program.ladder.json`, `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`. The examples are independent; do not combine their addresses as-is.

From the PLC_LIBRARY root directory:

```powershell
python tools/ladder_ir.py validate 30_templates/00_conformance/start_stop/program.ladder.json
python tools/ladder_ir.py export 30_templates/00_conformance/start_stop/program.ladder.json --out 30_templates/00_conformance/start_stop
python tools/evaluate_ladder.py
powershell -File tools/evaluate_ladder_xml.ps1
```

Before testing in the IDE, read the `assumptions` in the JSON and `20_structured/schemas/CONVERSION_RULES.md`. The checklist status is software_checked, not target_tested.

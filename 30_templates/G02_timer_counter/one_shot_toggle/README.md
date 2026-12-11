# Single pushbutton light state toggle (one-shot toggle)

`one_shot_toggle` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Lighting, indicator lamps, or non-hazardous loads controlled by a single pushbutton.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| PushPB | BOOL | Input | X000 | NO pushbutton |
| Pulse | BOOL | Internal | M0 | One-scan pulse on rising edge |
| InPrev | BOOL | Internal | M1 | Observed input value |
| Light | BOOL | Output | Y000 | Light command |

## Operation
- A FALSE → TRUE edge generates Pulse for exactly one scan before updating InPrev.
- Pulse TRUE → toggle Light; Pulse FALSE → retain state. Releasing the button only enables detection of a new edge and does not toggle Light.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT Pulse | `(PushPB AND NOT InPrev)` | Detect rising edge using the current input and previous-scan memory bit. |
| r2 | OUT InPrev | `PushPB` | Update memory after evaluating Pulse. |
| r3 | OUT Light | `((Pulse AND NOT Light) OR (NOT Pulse AND Light))` | Toggle Light if Pulse is active; retain Light if Pulse is inactive. |

## Wiring and safety
- NO pushbutton → X000; Y000 powers the lamp through a switching device suitable for the voltage and current.
- Do not use the toggle template as an E-Stop function or to enable automatic startup of hazardous machinery. E-Stop must use an independent hardwired safety circuit.

## Assumptions
- Internal design based on the ALT and auxiliary bit example in the FX3 manual.
- At Cold start, Light, InPrev and Pulse are all FALSE. If the button is already held in the first scan, treat it as a press.
- Profile has no dedicated edge instruction or XOR; use a memory bit and two series/parallel branches, with a single normal coil for Light.
- No contact bounce filtering. The edge must be observed by the PLC; short pulses between two scans may be missed. Use appropriate input filtering or debounce when implementing.
- No timer/counter is used; state is not retained across power loss.

### Dedicated instructions on the target PLC
- FX3U: use ALTP Y000 directly on the rising edge of X000 or PLS M0 followed by ALT Y000 with M0 as the condition. Continuous ALT will toggle every scan if the button is held (42ccf0ec3a21 pp.213–214, 413–414). FX5 supports PLS and ALTP (31932c6bc71b pp.158–159, 163–164).
- IEC/CODESYS uses R_TRIG(CLK := PushPB), then toggles Light when Q is TRUE; Siemens uses R_TRIG with a separate instance DB (63b123cc9026 pp.38–39; 2858fe1bb0a9 pp.199–200). Call every scan, verify initialization/retention.

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source; edit this file and export again. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | FX3U Mnemonic for import into GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | LAD network description for implementation in TIA Portal |
| testcases.json | Scan scenarios and invariants |

Regenerate after editing: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/one_shot_toggle/program.ladder.json --out 30_templates/G02_timer_counter/one_shot_toggle`

## Testing

3 scenarios, 83 scans; invariants for each scan: `NOT (Pulse AND NOT PushPB)`, `NOT (PushPB AND NOT InPrev)`, `NOT (InPrev AND NOT PushPB)`.
- hold the button for 20 scans with only one toggle, release and press again
- cold start with no press and three consecutive edges
- new cold start with the button held, release without toggling

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only one_shot_toggle --no-report`.
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- 42ccf0ec3a21, pp.185–193: NO/NC contacts and OUT coil.
- 42ccf0ec3a21, pp.213–214: PLS generates a one-scan pulse on the rising edge.
- 42ccf0ec3a21, pp.413–414: ALT/ALTP and an example of toggling the state using an M bit and a pushbutton.
- 63b123cc9026, pp.38–39: IEC R_TRIG with Q := CLK AND NOT M, then M := CLK.
- 2858fe1bb0a9, pp.199–200: Siemens R_TRIG, edge memory in DB.
- 31932c6bc71b, tr.158–159: FX5 PLS.
- 31932c6bc71b, tr.163–164: FX5 ALT/ALTP.

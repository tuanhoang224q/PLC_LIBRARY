# First-order IIR low-pass filter using a TON pulse

`low_pass_filter` - phase 6.4 - S37 workstream B - `analog_v1` - `software_checked`

## Use cases
Filter a REAL signal using a first-order IIR, rapidly initialize the state on Init/Reset. Used to examine step response on a training rig.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Reset | BOOL | input | X001 |
| SignalValid | BOOL | input | X002 |
| X | REAL | input | D0 |
| AlphaRequest | REAL | input | D2 |
| Y | REAL | output | D4 |
| Alpha | REAL | internal | D6 |
| Delta | REAL | internal | D8 |
| WeightedDelta | REAL | internal | D10 |
| Initialized | BOOL | internal | M0 |
| InitNow | BOOL | internal | M1 |
| TimerDone | BOOL | internal | M2 |
| SamplePulse | BOOL | internal | M3 |
| SampleTimer | TON | instance | T0 |

**Assumed module and RAW range.** FX3U-4AD input mode 4, 4-20 mA current corresponds to digital raw 0..4000 according to manual PDF page 98. Input mode 3 with the same 4-20 mA current has raw 0..16000; verify mode, wiring and wire break on the device. This template accepts X as a REAL already converted from raw to engineering units at the I/O layer. D0 in the mapping is only an example register for the processed REAL; D0 does not update automatically from the module buffer memory. SignalValid is a flag from the raw/wire-break preprocessing layer, FALSE inhibits pulses, holds the sample and holds the result.

## Formula and rungs
`Y := Y + Alpha * (X - Y)` on the SamplePulse pulse. Accept only `0 < Alpha <= 1`; `Alpha` is REAL internal initial 0.5, using the REAL input request `AlphaRequest` to test Alpha=1. Reset or the cold-start scan assigns Y := X; Y is held between pulses.

| Rung | Action |
|---|---|
| r1 | TON 100 ms, self-resets one scan after Q rises. |
| r2 | Save TON Q for the next scan. |
| r3 | One-scan sampling pulse. |
| r4 | Reset or not initialized. |
| r5 | Reinitialize Y with X when signal quality is good. |
| r6 | Copy the configured coefficient to internal Alpha. |
| r7 | Delta = X - Y on pulse and valid Alpha. |
| r8 | Alpha * Delta. |
| r9 | Y = Y + Alpha * (X - Y). |
| r10 | Mark initialized when signal is valid. |

## Safety, assumptions and limitations
Reset has initialization priority when SignalValid TRUE; if quality is poor, hold Y. Enable FALSE or SignalValid FALSE resets TON and holds Y. If AlphaRequest is outside (0,1], do not update Y; report a parameter error at the integration layer.
The sampling point uses TON T0 preset 100 ms called each scan, with the previous-scan TimerDone bit interrupting IN for one scan when Q rises. In the ideal 100 ms scan model, pulses occur at scans 2, 5, 8, ... so **effective Ts = 300 ms**. Actual scan rate, jitter and hardware timers must be measured and redesigned for real use.
Application logic is an internal educational design. Invalid X, signal loss, overrange or wire break must be diagnosed in preprocessing and SignalValid set FALSE; do not use the template result as a safety function.

## Vendor-specific mapping
- FX3U uses REAL D pairs and DEADD/DESUB/DEMUL, timer T0 100 ms. FX5 uses REAL arithmetic, TON in GX Works3 with appropriate variable areas.
- S7-1200 normalizes the input using NORM_X/SCALE_X when the module provides raw, then uses REAL SUB/MUL/ADD and TON.
- CODESYS uses Standard TON and REAL ST arithmetic, preserving scan order and EN conditions.

## Files and regeneration
`program.ladder.json` is the canonical source; `testcases.json` describes cases/invariants. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated automatically by the exporter.
`python tools/ladder_ir.py export 30_templates/G04_analog/low_pass_filter/program.ladder.json --out 30_templates/G04_analog/low_pass_filter`

## Tests
Test step response, 4 convergence iterations, Alpha=1, Reset, Enable FALSE, SignalValid FALSE simulating out-of-range raw/wire break, Alpha=0 and out-of-range Alpha; REAL values have absolute tolerance.
`python tools/ladder_ir.py validate 30_templates/G04_analog/low_pass_filter/program.ladder.json`
`python tools/evaluate_templates.py --group G04_analog --only low_pass_filter --no-report`
XSD TC6 2.01 is checked using `tools/evaluate_ladder_xml.ps1`. Only software_checked on the ST/IL model, not yet on an actual IDE or PLC.

## Sources (doc_id + 1-based PDF pages read)
- `42ccf0ec3a21`, pp.100-101: FX3 TON, tick and reset.
- `42ccf0ec3a21`, pp.507-510: REAL arithmetic EADD/ESUB/EMUL/EDIV.
- `0c230f03bb59`, p.98: FX3U-4AD input mode 4, 4-20 mA corresponds to raw 0..4000.
- `22256a8f4e25`, pp.1296–1298 (section 18.4 Damping adjustments): transmitter damping is a first-order low-pass filter; the digital version uses an algorithm with an adjustable time constant; excessive damping delays the signal. Not a PLC formula. (S37: Claude replaced page 439, which describes an electrical LR filter circuit, with this section.)

The discrete equation, 4-sample window, timing and Reset handling were designed internally by the team.

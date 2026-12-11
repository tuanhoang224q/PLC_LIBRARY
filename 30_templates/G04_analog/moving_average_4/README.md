# Four-sample REAL moving average

`moving_average_4` - phase 6.4 - S37 flow B - `analog_v1` - `software_checked`

## Use cases
4-sample moving average for REAL values without an array, implemented on a small PLC using memory registers and a 4-pulse counter.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Reset | BOOL | input | X001 |
| SignalValid | BOOL | input | X002 |
| X | REAL | input | D0 |
| Avg | REAL | output | D2 |
| Ready | BOOL | output | Y000 |
| S0 | REAL | internal | D4 |
| S1 | REAL | internal | D6 |
| S2 | REAL | internal | D8 |
| S3 | REAL | internal | D10 |
| Pair01 | REAL | internal | D12 |
| Pair23 | REAL | internal | D14 |
| Sum4 | REAL | internal | D16 |
| TimerDone | BOOL | internal | M0 |
| SamplePulse | BOOL | internal | M1 |
| SampleTimer | TON | instance | T0 |
| SampleCount | CTU | instance | C0 |

**Assumed module and RAW range.** FX3U-4AD input mode 4, 4-20 mA corresponds to digital raw 0..4000 according to the PDF manual, p. 98. Input mode 3 with the same 4-20 mA signal instead has raw 0..16000. Confirm the mode, wiring, and wire-break condition on the device. This template accepts X as a REAL value converted from raw to engineering units in the I/O layer. D0 in the map is only an example register for the processed REAL value. D0 is not automatically updated from the module buffer memory. SignalValid is a flag from the raw/wire-break preprocessing layer. FALSE blocks the pulse, retains the sample, and retains the result.

## Formula and rung
On each SamplePulse, use the **exact rung order** `S3:=S2; S2:=S1; S1:=S0; S0:=X`, then `Avg := ((S0+S1)+(S2+S3))/4.0`. Reversing the shift direction overwrites historical values. When CTU C0 reaches 4 pulses, Ready becomes TRUE. Before Ready, cells without samples remain 0 (zero padding). Do not divide by the number of samples currently available.

| Rung | Action |
|---|---|
| r1 | TON 100 ms, resets itself one scan after Q turns on. |
| r2 | Stores the TON Q value for the next scan. |
| r3 | One-scan sampling pulse. |
| r4 | CTU counts pulse edges. Ready becomes TRUE after 4 pulses. |
| r5 | Shift S3 := S2 in rung order. |
| r6 | Shift S2 := S1 in rung order. |
| r7 | Shift S1 := S0 in rung order. |
| r8 | Shift S0 := X in rung order. |
| r9 | Reset S0 to 0. |
| r10 | Reset S1 to 0. |
| r11 | Reset S2 to 0. |
| r12 | Reset S3 to 0. |
| r13 | Add the two newest samples. |
| r14 | Add the two oldest samples. |
| r15 | Total of the four-sample window. |
| r16 | Divide by the constant 4.0, which differs from 0. |
| r17 | Reset Avg to 0. |
| r18 | Ready after four rising edges, reset by the CTU. |

## Safety, assumptions and limitations
Reset clears S0..S3, Avg, and the CTU. When Enable is FALSE or SignalValid is FALSE, the samples are retained. The DIV operation uses a constant divisor of 4.0 > 0, so division by 0 cannot occur. This is a uniform FIR filter. It introduces delay and does not diagnose abnormal analog values.
The sampling trigger uses TON T0 with a 100 ms preset, called every scan. The TimerDone bit from the previous scan disables IN for one scan when Q turns on. In an ideal 100 ms scan model, pulses occur on scans 2, 5, 8, ... so **effective Ts = 300 ms**. Actual scan time, jitter, and hardware timer behavior must be measured and redesigned for real use.
The application logic is an in-house design for educational use. Invalid X values, signal loss, overrange, or wire break must be diagnosed in preprocessing and SignalValid set to FALSE. Do not use the sample result as a safety function.

## Vendor-specific mapping
- FX3U uses 4 pairs of D registers for REAL values and DEMOV/DEADD/DEDIV, TON T0, and CTU C0. FX5 uses MOV/ADD/DIV REAL and timers/counters in GX Works3.
- S7-1200 reads raw values through NORM_X/SCALE_X according to the module, using REAL tags and TON/CTU.
- CODESYS uses Standard TON and CTU, REAL arithmetic, and preserves the shift order and scan sequence.

## Files and regeneration
`program.ladder.json` is the source of truth. `testcases.json` describes cases/invariants. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated automatically by the exporter.
`python tools/ladder_ir.py export 30_templates/G04_analog/moving_average_4/program.ladder.json --out 30_templates/G04_analog/moving_average_4`

## Testing
Test all 4 pulses, Ready, the 5th moving-average value, negative values, retention when Enable is FALSE or SignalValid is FALSE (simulating out-of-range raw values or a wire break), Reset, and recounting. Use absolute tolerance for REAL values.
`python tools/ladder_ir.py validate 30_templates/G04_analog/moving_average_4/program.ladder.json`
`python tools/evaluate_templates.py --group G04_analog --only moving_average_4 --no-report`
XSD TC6 2.01 is run with `tools/evaluate_ladder_xml.ps1`. The ST/IL model is marked software_checked only. It has not yet been checked in an IDE or on a real PLC.

## Sources (doc_id + 1-based PDF pages read)
- `42ccf0ec3a21`, pp.100-101: FX3 TON, tick, and reset.
- `42ccf0ec3a21`, pp.507-510: REAL arithmetic EADD/ESUB/EMUL/EDIV.
- `0c230f03bb59`, p.98: FX3U-4AD input mode 4, 4-20 mA corresponds to raw 0..4000.
- `22256a8f4e25`, pp.1296–1298 (section 18.4 Damping adjustments): transmitter damping is a first-order low-pass filter. The digital version uses an algorithm with an adjustable time constant. Excessive damping delays the signal. This is not a PLC formula. (S37: Claude replaced page 439, which was an LR electrical filter circuit, with this section.)

The discrete equation, 4-sample window, timing, and Reset handling were designed by the team.

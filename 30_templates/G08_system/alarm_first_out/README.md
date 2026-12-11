# Four trip sources with a first-out annunciator

## Function

The four sources Src1–Src4 latch Active1–Active4 as soon as they occur. If no FirstOut is latched, the rungs in the order 1, 2, 3, 4 latch exactly one FirstOut. If multiple sources occur in the same scan, priority is Src1 > Src2 > Src3 > Src4; later sources latch Active only. FirstOutCode is an INT 0..4 for the HMI, updated in the same scan from the FirstOut bits.

Reset clears all Active and FirstOut bits only on a rising edge and when all four physical inputs are low. Holding Reset does not repeat the reset; release it before triggering again. TripOK is FALSE if any Active bit is set. MachineRun is interrupted by TripOK or StopOK and requires a new StartBtn activation to restart. This template has no TON filter or timeout; the inputs are assumed to have been noise-filtered.

## I/O table and FX3U addresses

| Role | Variable | Address | Description |
|---|---|---|---|
| Input | Src1–Src4 | X000–X003 | Trip sources |
| Input | Reset, StartBtn, StopOK | X004–X006 | Reset, Start and stop |
| Output | Active1–Active4 | Y000–Y003 | Latched trip for each source |
| Output | FirstOut1–FirstOut4 | Y004–Y007 | First-occurring source flags |
| Output | TripOK, MachineRun | Y010–Y011 | Permissive and run command |
| Output INT | FirstOutCode | D0 | HMI code 0..4 |
| Internal | ResetPulse, StartPulse, PrevReset, PrevStart | M0–M3 | Rising edges and scan memory |
| Internal | AllClear, AnyTrip | M4–M5 | All sources cleared and aggregate trip |

## Assumptions and safety invariants

Training/bench template, scan_ms 100 ms, inputs read each scan. Bits and timers are non-retentive according to cold_nonretentive. StopOK is TRUE when healthy. The E-Stop circuit and independent safety protection are out of scope. MachineRun may be TRUE only when StopOK and TripOK are TRUE, with no automatic restart after a trip. Rising-edge pushbuttons are assumed to have been debounced in hardware/HMI.

## Limitations and verification level

software_checked. Ladder-IR schema, ST export, FX3U IL, PLCopen XML, Siemens LAD description, scan model and mutation have been checked. Compilation in the IDE, operation on a real PLC and verification of connected devices have not been performed. Addresses are for bench use only.

## Verification commands

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/alarm_first_out/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/alarm_first_out/program.ladder.json --out 30_templates/G08_system/alarm_first_out
python tools/evaluate_templates.py --group G08_system --only alarm_first_out --no-report
python tools/mutate_templates.py --group G08_system --only alarm_first_out --targets "^(Active[1-4]|FirstOut[1-4]|TripOK|MachineRun|AnyTrip|AllClear|ResetPulse|StartPulse)$"
```

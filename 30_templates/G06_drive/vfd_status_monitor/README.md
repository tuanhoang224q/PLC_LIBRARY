# vfd_status_monitor - phase 6.6 - S39 flow A - analog_v1 - software_checked

## Use cases
Monitors speed, current, speed deviation, and conveyor/pump jam warnings. Training sample for a bench setup and a 100 ms scan model.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `CommOK` | BOOL | input | `X002` |
| `DrvRunning` | BOOL | input | `X003` |
| `DrvFault` | BOOL | input | `X004` |
| `FreqOut` | INT | input | `D0` |
| `CurrentOut` | INT | input | `D1` |
| `FreqRef` | INT | input | `D2` |
| `Ack` | BOOL | input | `X005` |
| `FreqOutHz` | REAL | output | `D4` |
| `CurrentAmp` | REAL | output | `D6` |
| `AtSpeed` | BOOL | output | `Y000` |
| `StallAlarm` | BOOL | output | `Y001` |
| `OverCurrentWarn` | BOOL | output | `Y002` |
| `Always` | BOOL | internal | `M0` |
| `Healthy` | BOOL | internal | `M1` |
| `FreqOutD` | DINT | internal | `D8` |
| `FreqRefD` | DINT | internal | `D10` |
| `Diff` | DINT | internal | `D12` |
| `AbsDiff` | DINT | internal | `D14` |
| `FreqRefReal` | REAL | internal | `D16` |
| `StallLimit` | REAL | internal | `D18` |
| `StallCondition` | BOOL | internal | `M2` |
| `OverCondition` | BOOL | internal | `M3` |
| `AckEdge` | BOOL | internal | `M4` |
| `PrevAck` | BOOL | internal | `M5` |
| `AtSpeedTimer` | TON | instance | `T0` |
| `StallTimer` | TON | instance | `T1` |
| `CurrentTimer` | TON | instance | `T2` |

## Abstract inverter interface
The `FreqOut`, `CurrentOut`, and `FreqRef` inputs are snapshots of values normalized by the adapter and marked fresh by CommOK. The monitoring sample receives `DrvRunning`, `DrvFault`, `FreqOut`, `FreqRef` (INT, 0.01 Hz), `CurrentOut` (INT, 0.01 A), and `CommOK` from the adapter. It outputs `FreqOutHz`, `CurrentAmp`, `AtSpeed`, `StallAlarm`, and `OverCurrentWarn`. It does not issue run commands. There are no direct communication transactions in Ladder-IR.

Driver contract: Operating Req is a **continuously held level** `DrvRun`/`DrvRev`, and the setpoint is updated every scan. Do not use Done/Error pulses at the application layer. `FaultReset` is a **one-scan pulse** on the reset button's rising edge. The adapter must buffer transactions, synchronize the status image at the start of each scan, and update at least every 100 ms according to the test-bench configuration. On timeout, it must deassert `CommOK`. Writes to the VFD may take multiple scans, so the adapter must sequence stop → stop confirmation → direction reversal. Status must not be treated as fresh when CommOK is FALSE. Do not assume an IVDR command completes in one scan. `DrvRunning` reflects only a validated status and must not be inferred from `DrvRun`.

## Logic theo rung
Convert INT to REAL and divide by 100. Use DINT for frequency difference to avoid INT overflow. AtSpeed is TRUE when the absolute deviation is <50 (0.5 Hz) continuously for 1 s. StallCondition is TRUE when DrvRunning and FreqOut < 20% of FreqRef, FreqRef > 0, for 5 s. OverCurrentWarn is TRUE when current >10.00 A for 2 s. The warning remains latched until an Ack edge occurs after the condition has cleared.

## Safety, assumptions and limitations
The 10 A, 20%, and 0.5 Hz thresholds are application assumptions for training and must be configured for the motor and load. Warnings remain latched through communication loss until the condition has cleared and an Ack is received. StopOK is TRUE when healthy. Loss of Enable/StopOK/CommOK or DrvFault TRUE forces run off and cancels the direction-reversal request. The system does not restart automatically after recovery. Emergency stop/STO is independent hardware outside this model. The adapter requires a watchdog independent of the polling cycle. Issuing a VFD stop command on connection loss must be confirmed in the actual integration. FX addresses are suggestions in the D0–D6999/M0–M6999 ranges. Input REAL values must be finite, with a recommended range of −100..100 Hz, and clamped to 0..50 before conversion to INT. Do not use REAL EQ/NE. Cold start is nonretentive.

## Vendor-specific mapping
See `vendor_drive.md` and sources `42ccf0ec3a21` pp.687–698, `59d55abddfe3` pp.349–353, `2858fe1bb0a9` pp.922–925, `e01b21f7169d` pp.580–581, `8d9225e42bea` pp.200–201, and `40ed6fcc29a3` p.39. VFD run/frequency code tables must be checked against the model and operating parameters before deployment.

## Files and regeneration
`program.ladder.json` is the source of truth, and `testcases.json` contains the tests. Generate only `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` using:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_status_monitor/program.ladder.json --out 30_templates/G06_drive/vfd_status_monitor
```

## Testing
`python tools/evaluate_templates.py --group G06_drive --only vfd_status_monitor --no-report`. Checks scan behavior, invariants, XSD, and mutations recorded in `tracking/s39_review_sample.json`. `software_checked` does not include an IDE build or testing on a real PLC/VFD.

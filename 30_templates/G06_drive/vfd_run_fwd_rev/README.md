# vfd_run_fwd_rev - phase 6.6 - S39 flow A - analog_v1 - software_checked

## Use cases
Forward/reverse start and priority stop, with direction reversal allowed only after speed ≤0.5 Hz is confirmed and TON 1 s has elapsed. Training template for a test bench and a 100 ms scan model.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `StartFwd` | BOOL | input | `X002` |
| `StartRev` | BOOL | input | `X003` |
| `StopPB` | BOOL | input | `X004` |
| `ResetPB` | BOOL | input | `X005` |
| `DrvRunning` | BOOL | input | `X006` |
| `DrvFault` | BOOL | input | `X007` |
| `CommOK` | BOOL | input | `X010` |
| `SpeedHz` | REAL | input | `D0` |
| `FreqOut` | INT | input | `D2` |
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FreqRef` | INT | output | `D3` |
| `FaultReset` | BOOL | output | `Y002` |
| `Always` | BOOL | internal | `M0` |
| `Healthy` | BOOL | internal | `M1` |
| `FwdEdge` | BOOL | internal | `M2` |
| `RevEdge` | BOOL | internal | `M3` |
| `ResetEdge` | BOOL | internal | `M4` |
| `PrevFwd` | BOOL | internal | `M5` |
| `PrevRev` | BOOL | internal | `M6` |
| `PrevReset` | BOOL | internal | `M7` |
| `RunFwd` | BOOL | internal | `M8` |
| `RunRev` | BOOL | internal | `M9` |
| `PendingFwd` | BOOL | internal | `M10` |
| `PendingRev` | BOOL | internal | `M11` |
| `SwitchReq` | BOOL | internal | `M12` |
| `ZeroSpeed` | BOOL | internal | `M13` |
| `SpeedSafe` | REAL | internal | `D4` |
| `SpeedScaled` | REAL | internal | `D6` |
| `WaitZero` | TON | instance | `T0` |

## Abstract inverter interface
StartFwd/StartRev/StopPB/ResetPB inputs are simulated buttons. REAL SpeedHz is supplied by the simulated HMI. The control template outputs `DrvRun`, `DrvRev`, `FreqRef` (INT, 0.01 Hz), and `FaultReset` (pulse). It receives `DrvRunning`, `DrvFault`, `FreqOut` (INT, 0.01 Hz), and `CommOK` from the adapter. No direct communication transaction is implemented in Ladder-IR.

Driver contract: Operating Req is a **continuously held level** `DrvRun`/`DrvRev`, and the setpoint is updated every scan. Do not use Done/Error pulses at the application layer. `FaultReset` is a **one-scan pulse** on the reset button's rising edge. The adapter must buffer transactions, synchronize the status image at the start of each scan, and update at least every 100 ms according to the test-bench configuration. On timeout, it must deassert `CommOK`. Writes to the VFD may take multiple scans, so the adapter must sequence stop → stop confirmation → direction reversal. Status must not be treated as fresh when CommOK is FALSE. Do not assume an IVDR command completes in one scan. `DrvRunning` reflects only a validated status and must not be inferred from `DrvRun`.

## Logic theo rung
Detect the Start edge to prevent restarting when the button is held through a fault. Latch Pending when an opposite-direction request is received, deassert the current Run, wait until ZeroSpeed remains true continuously for one second, and only then latch the new direction. Clamp SpeedHz, multiply by 100, and truncate to obtain 0.01 Hz. Allow FaultReset only when stopped and communication is available.

## Safety, assumptions and limitations
Two simultaneous Start commands in the idle state can create competing requests. The program must check this case through invariants before deployment. StopOK is TRUE when healthy. Loss of Enable/StopOK/CommOK or DrvFault becoming TRUE must deassert Run and cancel the reversal request. Do not restart automatically after recovery. Emergency stop/STO is independent hardware outside this model. The adapter needs a watchdog independent of the polling cycle. Issuing a VFD stop command on connection loss must be validated with the actual integration. FX addresses are suggestions within the D0–D6999/M0–M6999 ranges. REAL inputs must be finite, with a recommended range of −100..100 Hz, and clamped to 0..50 before conversion to INT. Do not use REAL EQ/NE. Cold start is nonretentive.

## Vendor-specific mapping
See `vendor_drive.md` and sources `42ccf0ec3a21` pp.687–698, `59d55abddfe3` pp.349–353, `2858fe1bb0a9` pp.922–925, `e01b21f7169d` pp.580–581, `8d9225e42bea` pp.200–201, and `40ed6fcc29a3` p.39. VFD run/frequency code tables must be checked against the model and operating parameters before deployment.

## Files and regeneration
`program.ladder.json` is the source of truth, and `testcases.json` contains the tests. Generate only `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` using:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_run_fwd_rev/program.ladder.json --out 30_templates/G06_drive/vfd_run_fwd_rev
```

## Testing
`python tools/evaluate_templates.py --group G06_drive --only vfd_run_fwd_rev --no-report`. Check scan behavior, invariants, XSD, and write mutations in `tracking/s39_review_sample.json`. `software_checked` has not been built in an IDE or tested on a real PLC/VFD.

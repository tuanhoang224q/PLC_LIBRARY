# vfd_comm_loss_fallback - phase 6.6 - S39 flow C - analog_v1 - software_checked

## Use cases

Monitor CommOK from the adapter heartbeat/status. If communication is lost while running, deassert DrvRun immediately. After 1 s of continuous loss, latch CommLoss/CommAlarm. After recovery, the Start signal must be released and a new Start edge generated.

## Variables and FX3U mapping

Illustrative mapping for the application layer. `X` is a logical input, `Y` is a logical output, `M` is a state, `D` stores a 16-bit INT, `T` is TON, and `C` is CTU. The inverter communication adapter connects through the PLC I/O image.

| Variable | Type | Role | FX3U |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `RunCmd` | BOOL | input | `X002` |
| `RevCmd` | BOOL | input | `X003` |
| `DrvRunning` | BOOL | input | `X004` |
| `DrvFault` | BOOL | input | `X005` |
| `CommOK` | BOOL | input | `X006` |
| `FreqCmd` | INT | input | `D0` |
| `FreqCeiling` | INT | input | `D1` |
| `FreqOut` | INT | input | `D2` |
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FaultReset` | BOOL | output | `Y002` |
| `FreqRef` | INT | output | `D3` |
| `CommLoss` | BOOL | output | `Y003` |
| `CommAlarm` | BOOL | output | `Y004` |
| `PrevRunCmd` | BOOL | internal | `M0` |
| `StartPermit` | BOOL | internal | `M1` |
| `LatchedRev` | BOOL | internal | `M2` |
| `WasRunning` | BOOL | internal | `M3` |
| `LossWatch` | BOOL | internal | `M4` |
| `LossTimer` | TON | instance | `T0` |

`FreqCmd`, `FreqCeiling`, `FreqRef`, `FreqOut` use INT 0,01 Hz. Configure `FreqCeiling` in the 0..32767 range. Digital inputs from the adapter are normalized data. Do not assign the module's raw analog range by default.

## Abstract inverter interface

`DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` are output at the end of each scan. `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` are status images at the beginning of the scan, updated **every scan** by the adapter, with their own watchdog/data-freshness handling. `DrvRun` is a **level**, `FaultReset` is a **one-scan pulse**. The adapter serializes transactions, does not retain `DrvRun` after link loss, normalizes status, and asserts `CommOK` only when the status is sufficiently fresh. There are no application-level Done/Error signals because the interface uses status levels. An actual driver may use one-scan Done/Error signals and a multi-scan BUSY status. `Adapter derives CommOK from a valid response and heartbeat timeout; the internal detection time is added to the 1 s alarm TON.`

## Logic theo rung

WasRunning captures the running state at the end of the previous scan, and LossWatch holds the condition for the TON throughout the link-loss interval. CommLoss latches until CommOK is restored and RunCmd is released. StartPermit is cleared immediately when CommOK goes low. FaultReset is always FALSE.

## Safety, assumptions and limitations

`StopOK=TRUE` when healthy. `Enable=FALSE`, `StopOK=FALSE`, `DrvFault=TRUE`, or `CommOK=FALSE` cancels the run command within the scan. `DrvRev` is latched on the Start edge while stopped. The application requires RunCmd to be released and waits for the drive to stop (`DrvRunning=FALSE`, with the adapter verifying `FreqOut≈0`) before changing direction. `FreqRef` is clamped to 0..`FreqCeiling` (the maximum must be ≥0). `FaultReset` must not be active at the same time as `DrvRun`. Emergency stop/STO is implemented independently by hardware outside the scope of this template. A stop caused by link loss on the PLC side does not prove that the drive has actually stopped. Configuring the inverter communication timeout is a mandatory integration requirement.

The simulation scan is 100 ms, and TON/CTU are non-retentive. A cold start does not retain faults or counts. Driver status fields must be consistent within each scan. The adapter must filter readings after a fault. This is a training/bench template and has not been tested on a real PLC or drive.

## Vendor-specific mapping

See `vendor_drive.md` for FX3U/FX5 IVCK/IVDR/IVRD, S7-1200 USS, S7-200 SMART USS_CTRL, VC PLC Modbus, and Easy320/MD800. Register/word/scaling details depend on the inverter manual for the exact model and firmware. Repository sources `42ccf0ec3a21` pp.687–694, `31932c6bc71b` pp.1101–1104, `59d55abddfe3` pp.343–360, p.831, `2858fe1bb0a9` pp.922–929, `e01b21f7169d` pp.580–582, `8d9225e42bea` pp.200–201, p.377, `40ed6fcc29a3` p.39.

## Files and regeneration

The source of truth is `program.ladder.json` and `testcases.json`. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the command

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_comm_loss_fallback/program.ladder.json --out 30_templates/G06_drive/vfd_comm_loss_fallback
```

## Testing

6 test sequences covering run/stop/Enable, link loss while running, link loss while idle, fault, frequency clamping, and heartbeat flapping.

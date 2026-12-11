# vfd_fault_auto_reset - phase 6.6 - S39 flow C - analog_v1 - software_checked

## Use cases

VFD fault handling: latch FaultLatched; allow at most three reset pulses within a 60 s window, only after no fault has been present continuously for 5 s. A fourth fault event within the same window triggers Lockout, which requires ResetPB while RunCmd=FALSE. AutoRestart defaults to FALSE. When set to TRUE, the drive may restart immediately after reset if RunCmd remains asserted, creating a risk of unexpected motion.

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
| `ResetPB` | BOOL | input | `X007` |
| `AutoRestart` | BOOL | input | `X010` |
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FaultReset` | BOOL | output | `Y002` |
| `FreqRef` | INT | output | `D3` |
| `FaultLatched` | BOOL | output | `Y003` |
| `Lockout` | BOOL | output | `Y004` |
| `PrevFault` | BOOL | internal | `M0` |
| `FaultRise` | BOOL | internal | `M1` |
| `PendingReset` | BOOL | internal | `M2` |
| `WindowActive` | BOOL | internal | `M3` |
| `PrevRunCmd` | BOOL | internal | `M4` |
| `StartPermit` | BOOL | internal | `M5` |
| `LatchedRev` | BOOL | internal | `M6` |
| `ManualClear` | BOOL | internal | `M7` |
| `AttemptLimit` | BOOL | internal | `M8` |
| `WindowTimer` | TON | instance | `T0` |
| `ClearTimer` | TON | instance | `T1` |
| `Attempts` | CTU | instance | `C0` |

`FreqCmd`, `FreqCeiling`, `FreqRef`, `FreqOut` use INT 0,01 Hz. Configure `FreqCeiling` in the 0..32767 range. Digital inputs from the adapter are normalized data. Do not assign the module's raw analog range by default.

## Abstract inverter interface

`DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` are output at the end of each scan. `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` are the start-of-scan status image, updated **every scan** by the adapter, with separate watchdog/data-freshness handling. `DrvRun` is a **level**, `FaultReset` is a **one-scan pulse**. The adapter serializes transactions, does not hold `DrvRun` across link loss, normalizes status, and asserts `CommOK` only when the status is sufficiently fresh. There are no application-level Done/Error terminals because the interface uses status levels. The actual driver may use a one-scan Done/Error signal and a BUSY status lasting multiple scans. `FaultReset must be converted by the adapter into a reset-acknowledge pulse at the drive and must not be repeated before the drive accepts it.`

## Logic theo rung

The Attempts counter increments only on FaultReset and saturates at 3. The window starts at the first fault. When 60 s expires, the counter is automatically cleared while Lockout remains latched. FaultLatched is cleared after the reset pulse. StartPermit is revoked on a fault and is restored only after a new RunCmd edge or when AutoRestart=TRUE at the correct reset timing.

## Safety, assumptions and limitations

`StopOK=TRUE` when healthy. `Enable=FALSE`, `StopOK=FALSE`, `DrvFault=TRUE`, or `CommOK=FALSE` cancels the run command within the scan. `DrvRev` is latched on the Start edge while stopped. The application requires RunCmd to be released and waits for the drive to stop (`DrvRunning=FALSE`, with the adapter verifying `FreqOut≈0`) before changing direction. `FreqRef` is clamped to 0..`FreqCeiling` (the maximum must be ≥0). `FaultReset` must not be active at the same time as `DrvRun`. Emergency stop/STO is implemented independently by hardware outside the scope of this template. A stop caused by link loss on the PLC side does not prove that the drive has actually stopped. Configuring the inverter communication timeout is a mandatory integration requirement.

The simulation scan is 100 ms, and TON/CTU are non-retentive. A cold start does not retain faults or counts. Driver status fields must be consistent within each scan. The adapter must filter readings after a fault. This is a training/bench template and has not been tested on a real PLC or drive.

## Vendor-specific mapping

See `vendor_drive.md` for FX3U/FX5 IVCK/IVDR/IVRD, S7-1200 USS, S7-200 SMART USS_CTRL, VC PLC Modbus, and Easy320/MD800. Register/word/scaling details depend on the inverter manual for the exact model and firmware. Repository sources `42ccf0ec3a21` pp.687–694, `31932c6bc71b` pp.1101–1104, `59d55abddfe3` pp.343–360, p.831, `2858fe1bb0a9` pp.922–929, `e01b21f7169d` pp.580–582, `8d9225e42bea` pp.200–201, p.377, `40ed6fcc29a3` p.39.

## Files and regeneration

The source of truth is `program.ladder.json` and `testcases.json`. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the command

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_fault_auto_reset/program.ladder.json --out 30_templates/G06_drive/vfd_fault_auto_reset
```

## Testing

6 test sequences cover start/stop, fault and 5 s delay, default no-restart behavior, AutoRestart, lockout after more than 3 attempts, link loss, frequency clamping, and direction.

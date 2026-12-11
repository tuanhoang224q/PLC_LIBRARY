# vfd_setpoint_ramp - phase 6.6 - S39 flow E - analog_v1 - software_checked

## Use cases
Generate a frequency ramp in the PLC for a conveyor/pump/fan on the test bench. `SetpointHz` (REAL Hz) is clamped, then moves toward the target by no more than `AccelRate × Ts` or `DecelRate × Ts` per step. `RampOut` is REAL Hz. `FreqRef` is INT in 0.01 Hz units. Forward operation only. StopReq is a latched soft stop, while loss of healthy conditions triggers an immediate coast stop under the adapter contract.

## Variables and FX3U mapping

| Name | Type, role | FX3U | Description |
|---|---|---|---|
| Enable, StopOK, StopReq, StartReq | BOOL input | X000–X003 | Enable, healthy contact, soft stop, run request |
| ResetReq, CommOK, DrvFault, DrvRunning | BOOL input | X004–X007 | Reset, channel status, fault, run feedback |
| SetpointHz, AccelRate, DecelRate, FreqMax | REAL input | D0–D7 (D0, D2, D4, D6 pairs) | Hz, Hz/s, Hz/s, Hz |
| FreqOut | INT input | D8 | 0.01 Hz feedback |
| DrvRun, DrvRev, FaultReset | BOOL output | Y000–Y002 | Run, reverse (always FALSE), fault reset |
| FreqRef, RampOut | INT / REAL output | D9 / D10–D11 | 0.01 Hz / Hz |
| Healthy, Arm, Active, TimerDone, SamplePulse, Stopping | BOOL internal | M0–M5 | Interlock, re-arm, Run latch, timer and stop |
| Target, MaxSafe, AccelSafe, DecelSafe | REAL internal | D12–D19 | Clamped values |
| UpStep, DownStep, Delta, Scaled, DownLimit | REAL internal | D20–D29 | Acceleration step, deceleration step, delta, scaled value, negative deceleration step |
| SampleTimer | TON instance | T0 | TON with automatic reset |

D0–D29 are within the FX3U range. DINT/REAL occupy two words. REAL inputs are normalized engineering values from the HMI/application logic, with no assumption about raw analog-module values. Do not use D7000–D7999 or M7000–M7679 from the exporter.

## Abstract inverter interface

`DrvRun`, `DrvRev`, and `FreqRef` are **continuously held levels** captured at the end of each scan (there is no transaction-based `DrvReq`). `FaultReset` follows the `ResetReq` level. The adapter generates a **single rising edge** for the native command, prevents retriggering while the button is held, and issues it only when `DrvRun` is FALSE and StartReq is FALSE. The adapter updates `DrvRunning`, `DrvFault`, `FreqOut`, and `CommOK` at the start of each scan from the latest status message. `CommOK` is TRUE only while the status remains fresh within the adapter's monitoring timeout, not merely when the port is connected. The sample interface has no `Done/Error`, because each frequency write is best-effort and implicitly confirmed through fresh status and the watchdog. An error/timeout must deassert `CommOK` or assert `DrvFault` before the next scan. The adapter must prioritize sending a STOP command when `DrvRun` goes low and configure the drive to handle communication loss autonomously. Native polling/writes are asynchronous and execution rates are vendor-specific. Do not assume each scan is a new serial transaction. `FreqOut` and `DrvRunning` are for monitoring only and do not control the stop point in this template.

## Logic theo rung

`Healthy = Enable AND StopOK AND CommOK AND NOT DrvFault`. Release both StartReq/StopReq to set `Arm` only when Healthy is TRUE. Pressing StartReq consumes Arm and sets `Active`. `StopReq` sets `Stopping` and keeps it latched after the button is released. While Stopping, Target = 0. `DrvRun` remains TRUE until `RampOut ≤ 0.01 Hz`, after which Active is reset on the next scan. A Healthy FALSE trip resets Active immediately and clears RampOut/FreqRef to 0 in the same scan. `FaultReset` is allowed only when ResetReq is pressed, StartReq has been released, and DrvRun is FALSE.

TON `SampleTimer` PT=100 ms, called every scan with `NOT TimerDone`. Q is written back to TimerDone and generates SamplePulse. Under the 100 ms scan model, the pulse occurs on scans 2, 5, 8… so **effective Ts = 300 ms**. Each pulse calculates `UpStep = AccelSafe × 0.3`, `DownStep = DecelSafe × 0.3`, and `Delta = Target - RampOut`. If Delta exceeds UpStep, increase by one step. If it is below -DownStep, decrease by one step. Otherwise, set it to Target. Clamp RampOut to [0, MaxSafe], multiply by 100, and use `REAL_TO_INT` to truncate toward 0. Clamp FreqMax to [0,300] Hz, AccelRate to [0,100] Hz/s, and DecelRate to [0.1,100] Hz/s. FreqRef is always [0,30000], below the INT conversion limit of 32767.

## Safety, assumptions and limitations

StopReq takes priority over SetpointHz and StartReq. A soft stop requires `DecelRate ≥ 0.1` to ramp down to 0. A fault, CommOK FALSE, StopOK FALSE, or Enable FALSE causes coast and immediately clears the ramp. After recovery, StartReq must be released and pressed again before running. Fault reset cannot be issued while a run command is active. Forward operation only, so no direction change is possible while running. The ramp is a PLC command value and does not replace the load's actual deceleration limits, thermal/overcurrent monitoring, or hardware STO. REAL values must be finite, not NaN/Inf/subnormal. Actual scan time and jitter must be measured again. A ramp from 0 to 0.01 may be truncated to FreqRef 0 while DrvRun remains TRUE. Do not operate real equipment.

## Vendor-specific mapping

See `vendor_drive.md` for Mitsubishi FR (`42ccf0ec3a21` pp.687–698; `59d55abddfe3` pp.349–353), Siemens USS (`2858fe1bb0a9` pp.922–925, `e01b21f7169d` pp.580–581), Veichi PLC VC (`8d9225e42bea` pp.200–201,377), and Inovance Easy320 (`40ed6fcc29a3` p.39). Veichi/Inovance/G120 drive parameters require the inverter manual, which is not yet in the repository.

## Files and regeneration

The source of truth is `program.ladder.json`; tests use `testcases.json`; `vendor_drive.md` is maintained manually. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by:

```powershell
$env:PYTHONIOENCODING='utf-8'; $env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_setpoint_ramp/program.ladder.json --out 30_templates/G06_drive/vfd_setpoint_ramp
```

## Testing

Cases cover acceleration, deceleration and Stop latching, fault/coast, communication loss/recovery, StopOK/Enable, setpoint/rate ranges, and FaultReset. Each-scan invariants check that DrvRun is not active with a fault, loss of CommOK, loss of StopOK, or Disable, that FaultReset does not overlap DrvRun, that direction is forward, and that frequency is within range. `software_checked` means only that the ST/IL model and XSD were checked in software. The IDE has not been used for compilation, and no drive has been tested.
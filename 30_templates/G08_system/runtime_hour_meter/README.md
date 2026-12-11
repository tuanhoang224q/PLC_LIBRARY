# runtime_hour_meter – Runtime hour counting and maintenance

The Ladder-IR 1.1 `analog_v1` template counts time when `MotorRunning` feedback is TRUE, increments INT `Seconds`, converts every 3600 seconds into DINT `Hours`, calculates `Minutes` for display and asserts `ServiceDue` when `HoursSinceService >= ServiceInterval`. The template only **monitors** the motor and does not issue load start or stop commands.

## I/O and Mitsubishi FX3U mapping

The addresses below are for simulation. DINT uses two consecutive D words, low word first. All variables, including internal variables and timers, are fully mapped in `program.ladder.json`.

| Variable | Role / type | FX3U | Description |
| --- | --- | --- | --- |
| `MotorRunning` | Input BOOL | X000 | Motor running feedback |
| `ServiceAck` | Input BOOL | X001 | Maintenance acknowledgment button |
| `AckAuthorized` | Input BOOL | X002 | Acknowledgment authorization granted by the adapter |
| `RestoreReq` | Input BOOL | X003 | Restore request in the first scan |
| `RestoreHours` | Input DINT | D0–D1 | Total hours from the saved snapshot |
| `RestoreSinceService` | Input DINT | D2–D3 | Hours since the last maintenance |
| `ServiceInterval` | Input DINT | D4–D5 | Maintenance threshold in hours |
| `RestoreSeconds` | Input INT | D6 | Remaining seconds 0–3599 from the saved snapshot |
| `Hours` | Output DINT | D10–D11 | Total hours, saturating at 2147483647 |
| `HoursSinceService` | Output DINT | D12–D13 | Hours since maintenance acknowledgment |
| `Seconds` | Output INT | D14 | Remaining seconds within the hour, 0–3599 |
| `Minutes` | Output INT | D15 | Remaining minutes, `Seconds DIV 60` |
| `ServiceDue` | Output BOOL | Y000 | Maintenance threshold reached |
| `ConfigFault` | Output BOOL | Y001 | `ServiceInterval <= 0` |
| `RestoreFault` | Output BOOL | Y002 | Out-of-range restore data in the first scan, latched until cold start |
| `Initialized`, `RestoreActive` | Internal BOOL | M0, M1 | First-scan interlock |
| `Tick`, `Rollover`, `AckPulse` | Internal BOOL | M2–M4 | Single-scan pulses for calculations |
| `PrevServiceAck` | Internal BOOL | M5 | Acknowledgment button state from the previous scan |
| `SecondTimer` | TON | T0 | Non-retentive Timer, preset to 1000 ms |

## Sequence and priority

In the first scan of a cold start, `RestoreReq=TRUE` loads `RestoreHours`, `RestoreSinceService`, and `RestoreSeconds`. Negative data or seconds outside 0–3599 are clamped to the valid range, and `RestoreFault` is latched. Without restore, the counter starts at 0. Any `RestoreReq` appearing after the first scan is ignored. `Initialized` is latched in the final rung, so the timer and `ServiceAck` cannot trigger counting or acknowledgment in the initialization scan.

`SecondTimer` runs when `MotorRunning AND Initialized AND NOT Tick`. When Q goes high, `Tick` is true for one scan, and the timer is reset in the next scan. `Seconds` increments by 1 on each tick, or returns to 0 at 3599 and adds 1 to both hour counters if they have not reached `DINT_MAX`. `HoursSinceService` is cleared on the rising edge of `ServiceAck` when `AckAuthorized=TRUE` and initialization is complete. **Ack takes priority over hour rollover in the same scan**. Holding the button does not acknowledge again. `ServiceDue` compares the threshold after Ack has been processed. `ConfigFault` ensures an invalid threshold is reported immediately, and with nonnegative hours, `ServiceDue` is TRUE when the threshold is nonpositive.

## Assumptions, safety, and limitations

- Typical simulation parameters use `ServiceInterval=100` hours. Numeric inputs are signed integers, with `Hours` and `HoursSinceService` in 0–2147483647 and remaining seconds in 0–3599. `DIV` divides only by the INT constant 60, which is not 0, and is inhibited by EN until initialization.
- The Test uses an ideal scan of 100 ms. The Timer of 1000 ms requires 11 consecutive calls after starting, followed by one scan to reset Q, so the `Tick` period is **approximately 1,2 seconds** in the model. This is an example for learning the self-resetting TON structure rather than a precise real-time clock. Long-term accumulation is subject to scan error and PLC clock error. Accurate hour measurement requires the target timebase/RTC and a dedicated design.
- There are no retentive variables in the profile. The Adapter must separately save a consistent snapshot of `Hours`, `HoursSinceService`, `Seconds` in retained storage with a validity marker, then supply it again through the restore inputs **in the first scan**. Saving on each tick, checkpoint timing, integrity checks, and power-loss management are the responsibility of the adapter. Runtime between the last checkpoint and power loss may be lost.
- `ServiceDue` uses the current threshold. When `ServiceInterval` changes, the result updates immediately. Maintenance acknowledgment clears only the hours since maintenance and preserves total hours. `RestoreFault` can be cleared only by a valid cold start. At the DINT limit, the hour counters saturate, while seconds/minutes continue to update.
- This is monitoring logic. `MotorRunning` is actual feedback, even when the StopOK/OverloadOK circuit is deactivated. Stop priority and restart prevention are the responsibility of the load controller. E-Stop and the independent hardware safety circuit are outside the template scope.

## Code generation and verification

`program.ladder.json` is the single source. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated files. `vendor_system.md` contains manually written adapter instructions with documentation sources.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/runtime_hour_meter/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/runtime_hour_meter/program.ladder.json --out 30_templates/G08_system/runtime_hour_meter
python tools/evaluate_templates.py --group G08_system --only runtime_hour_meter --no-report
python tools/mutate_templates.py --group G08_system --only runtime_hour_meter --targets '^(RestoreActive|Tick|Rollover|AckPulse|ServiceDue|ConfigFault|RestoreFault)$'
```

Verification level **software_checked** using schema, deterministic code generation, and the ST/FX3U IL model. Compilation in GX Works, TIA Portal, or CODESYS and verification on real PLC hardware have not been performed.

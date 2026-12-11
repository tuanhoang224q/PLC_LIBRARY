# Shared communication error diagnostics

`comm_error_diagnostics` - phase 6.5 - S38 flow E - `analog_v1` - `software_checked`

## Use cases

Statistics and alarms for Modbus transaction results normalized by the driver on the training bench. Ladder-IR handles application events only and has no Modbus send/receive instructions. This template does not control real equipment.

## Variables and FX3U mapping

| Variable | Type, role | FX3U example | Description |
|---|---|---|---|
| Enable, DrvDone, DrvError, ResetPB | BOOL, input | X000, X001, X002, X003 | Enable, success, error, reset |
| ErrClass, AlarmN | INT, input | D0, D1 | Normalized error class, error threshold |
| TotalErrors, ExceptionCount, TimeoutCount | INT, output | D2, D3, D4 | Total errors, exceptions 01-04, timeouts |
| FrameCount, ConfigCount, UnknownCount | INT, output | D5, D6, D7 | CRC/frame, configuration, other |
| ConsecErr, LastErrClass | INT, output | D8, D9 | Consecutive errors, last error class |
| ClampedN | INT, internal | D10 | Clamped threshold 1..10 |
| CommAlarm, ConfigAlarm | BOOL, output | Y004, Y005 | Consecutive-error threshold, latched configuration error |
| ErrorPrev, DonePrev, ResetPrev | BOOL, internal | M6, M7, M8 | Previous-scan snapshots |
| ErrorRise, DoneRise, ResetRise | BOOL, internal | M9, M10, M11 | One-scan rising-edge pulses |
| CountEvent, SuccessEvent | BOOL, internal | M12, M13 | Accepted error and success events |
| IsException, IsTimeout, IsFrame, IsConfig, IsUnknown | BOOL, internal | M14..M18 | Mutually exclusive classification |

Addresses are examples in the D0..D10, M6..M18 ranges. They do not overlap and are within the permitted FX3U ranges. The dedicated driver must map I/O to input variables. Do not use physical X inputs when signals originate from an FB.

## Driver contract

- `DrvDone` and `DrvError` are **one-scan pulses** at the end of each transaction. Only one request may be active at a time, and Done/Error must not be asserted simultaneously. If both are asserted due to an integration fault, Done takes priority and no error is recorded in that scan.
- `ErrClass` is stable during the `DrvError` scan. Code 0 = no error, 1..4 = Modbus exceptions 01..04, 10 = timeout, 11 = CRC/parity/frame, 20 = configuration/parameter error, and any other value (including 0 with DrvError) = unknown. This is a **normalized application code**, not the vendor's original code. See exception reference `f80d0d7132fd`, pp.47-48.
- `Enable=FALSE` ignores all Done/Error events while still sampling edge-memory bits to prevent replay when Enable is turned on. Counters, alarms, and LastErrClass retain their values. `ClampedN` continues to update.
- A rising edge on ResetPB has end-of-scan priority. It clears all counters, LastErrClass, CommAlarm, and ConfigAlarm. Holding ResetPB does not repeatedly clear them. Release ResetPB and press it again to generate a new reset.
- The driver layer must **prevent retries** after a configuration error (ErrClass=20) and wait for the configuration to be corrected/appropriately acknowledged. The diagnostic template does not issue request commands or retry automatically.

## Logic theo rung

Rungs 1..6 capture the ResetPB/DrvError/DrvDone edges before updating the memory bits. Rungs 7..8 generate CountEvent/SuccessEvent with Enable and reset-priority interlocks. CountEvent also requires `NOT DrvDone`. Rungs 9..11 clamp AlarmN to 1..10. Rungs 12..16 perform mutually exclusive classification by ErrClass. Rungs 17..22 increment six saturating counters, only when the value is < 32767. Rung 23 saturating-increments ConsecErr. Rung 24 stores the last error class. Rung 25 clears ConsecErr on Done. Rung 26 turns on CommAlarm at the threshold. Rung 27 clears it on Done. Rung 28 latches ConfigAlarm immediately on a configuration error. Rungs 29..38 reset counters and alarms on a ResetPB rising edge.

`CommAlarm` latches when N consecutive errors are reached and clears after a valid Done or ResetPB. `ConfigAlarm` remains latched until ResetPB and does not clear on Done. All INT counters saturate at 32767. `LastErrClass` retains the most recent error class, including after Done, until reset.

## Safety, assumptions and limitations

Only errors reported by the driver are counted. The driver detects timeouts. The template does not measure time, so timeout/retry behavior must be configured at the driver layer. Done/Error inputs must be captured in the correct scan. Edge detection uses the previous-scan state, so if the driver holds `DrvError=TRUE` for multiple scans, it is counted only once. Internal/output variables are 0/FALSE on cold start. Values are not retained through power loss. Warm restart and multiple tasks have not been tested.

INT counters saturate instead of wrapping. Exception codes 05 and above are classified as Unknown if the driver passes through the original value, because this contract classifies only 01..04. For ConfigAlarm, the request-issuing layer must block resubmission, including after Done for another request. Review the alarm-reset procedure against the system process before using this on a training bench.

## Vendor-specific mapping

See [vendor_comm.md](vendor_comm.md) for connecting FX3U ADPRW, FX5 RTU/ADPRW or TCP FBs, Siemens MB_MASTER/MB_CLIENT, and the codes already reviewed. No CODESYS Modbus manual is available in the repository. Verify the FB and pin names for the specific implementation. Exporting Ladder-IR does not create a communication-driver program.

## Files and regeneration

`program.ladder.json` is the source of truth. `testcases.json` performs scan-based tests. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated automatically using the single command

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/comm_error_diagnostics/program.ladder.json --out 30_templates/G05_comm/comm_error_diagnostics
```

## Testing

Test successful/Done cases, exceptions 01..04, timeout, CRC, latched configuration errors, unknown errors, ResetPB rising edge, threshold N at both boundaries, Enable FALSE, simultaneous events, and Error held across multiple scans. Check these invariants on every scan. Counters are non-negative and do not exceed 32767, category counts do not exceed the total, ConsecErr does not exceed the total, and alarms are active only when ConsecErr ≥ ClampedN. The `software_checked` level confirms software checks only. It has not been built with the vendor IDE.

## Sources reviewed (PDF pages, 1-based)

`f80d0d7132fd` pp.47-48; `2276624772d5` pp.726-729; `59d55abddfe3` pp.865-866; `2858fe1bb0a9` pp.1053-1054, 1073-1078; `e01b21f7169d` p.528; `42ccf0ec3a21` pp.251-253. Classification, saturation, latching, and priority rules are internal application design.

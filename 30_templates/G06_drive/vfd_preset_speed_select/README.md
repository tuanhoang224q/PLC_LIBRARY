# vfd_preset_speed_select - phase 6.6 - S39 flow D - analog_v1 - software_checked

## Use cases

Test bench application template for selecting one of four preset speeds for a conveyor/pump/fan drive. `Sel` is INT 1..4. When a valid `Sel` changes during operation, `FreqRef` is updated immediately but is always clamped within `[FreqMin, FreqMax]`. An out-of-range `Sel` sets `SelFault` and retains the previously selected preset. Physical VFD acceleration/deceleration times are not simulated.

## Variables and FX3U mapping

All addresses are example application memory locations, not actual drive terminals.

| Variable | Type, direction | FX3U | Meaning |
|---|---|---|---|
| Enable | BOOL input | X000 | Enable logic |
| StopOK | BOOL input | X001 | TRUE when the normal stop circuit is healthy |
| OverloadOK | BOOL input | X002 | TRUE when overload protection is healthy |
| RunRequest | BOOL input | X003 | Level-based run request |
| ResetReq | BOOL input | X004 | Level-based fault reset request |
| DrvRunning | BOOL input | X005 | VFD running feedback, monitoring only |
| DrvFault | BOOL input | X006 | VFD fault feedback |
| CommOK | BOOL input | X007 | Valid communication status |
| DrvRun | BOOL output | Y000 | Level-based run command |
| DrvRev | BOOL output | Y001 | Reverse command, always FALSE in the unidirectional template |
| FaultReset | BOOL output | Y002 | Level-based reset request, driver generates an edge |
| SelFault | BOOL output | Y003 | `Sel` outside 1..4 |
| ConfigFault | BOOL output | Y004 | Invalid configuration limits |
| SelValid | BOOL internal | M0 | Valid selection |
| BoundsOK | BOOL internal | M1 | Valid configuration range |
| Safe | BOOL internal | M2 | Software run conditions |
| Armed | BOOL internal | M3 | RunRequest FALSE observed under safe conditions |
| Sel | INT input | D0 | 1..4 |
| FreqMin | REAL input | D2–D3 | Hz, lower limit |
| FreqMax | REAL input | D4–D5 | Hz, upper limit |
| Preset1 | REAL input | D6–D7 | Hz |
| Preset2 | REAL input | D8–D9 | Hz |
| Preset3 | REAL input | D10–D11 | Hz |
| Preset4 | REAL input | D12–D13 | Hz |
| FreqOut | INT input | D14 | Frequency feedback 0.01 Hz, monitoring only |
| FreqRef | INT output | D15 | Frequency command 0.01 Hz |
| SelectedHz | REAL internal | D16–D17 | Preset latched after valid Sel |
| ClampedHz | REAL internal | D18–D19 | Preset clamped within range |
| HundredHz | REAL internal | D20–D21 | Intermediate value Hz × 100 |

`Preset1..4`, `FreqMin`, `FreqMax` are REAL parameters loaded by the simulated HMI/recipe **before the scan**. Do not default to values such as the motor rated frequency. Valid configuration range: `0 ≤ FreqMin ≤ FreqMax ≤ 300 Hz`. `FreqRef` is always 0..30000. The REAL→INT contract **truncates the fractional part toward 0**, e.g. 20.125 Hz → 2012 units of 0.01 Hz. Actual REAL precision is float32. NaN/Inf is not accepted under the profile. FX3U REAL occupies two consecutive D registers, while INT occupies one D register.

## Abstract inverter interface

Driver receives `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` each scan after application processing, then updates `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` as a consistent image **at the start of the next scan**. These are **level values**, with no Req/Done/Error for communication commands in Ladder-IR. The vendor adapter schedules command writes, prevents repetition, checks responses, reports timeout and keeps `CommOK` FALSE until valid status returns. Periodic polling is possible, but the application input image is updated every scan (retaining the latest value between two poll cycles). `FaultReset` is a request level; the adapter generates **one reset edge/pulse** each time ResetReq transitions FALSE→TRUE, without sending repeated resets indefinitely while the button is held. There is no setpoint write acknowledgment at the application layer: `FreqRef` is the requested value, while `FreqOut` is the feedback.

## Logic theo rung

R1–R5 check `Sel`, `FreqMin/FreqMax` and safety conditions. R6–R7 SET `Armed` when `RunRequest=FALSE` and safety conditions are healthy, then RESET `Armed` when any condition is unhealthy; reset takes priority. R8–R11 latch `Preset1..4` into `SelectedHz` according to valid `Sel`, one rung per selection. R12–R14 clamp the selected REAL to `[FreqMin, FreqMax]`. R15 multiplies by 100, R16 truncates REAL to INT. R17 forces `FreqRef=0` when the limit configuration is invalid. R18 energizes `DrvRun` when Safe, Armed and RunRequest are all TRUE. R19 keeps `DrvRev=FALSE`. R20 energizes `FaultReset` when ResetReq, RunRequest FALSE, CommOK, Enable and StopOK are all TRUE. Rung order ensures Stop always takes priority in the same scan.

## Safety, assumptions and limitations

`StopOK` and `OverloadOK` are TRUE when healthy. `DrvFault=TRUE`, `CommOK=FALSE`, `StopOK=FALSE`, `OverloadOK=FALSE`, `Enable=FALSE` or invalid limits drop `DrvRun` in the current scan. To restart after a condition is lost, release `RunRequest` for at least one scan while Safe is TRUE, then request it again. Communication loss does not cause automatic restart upon recovery. Invalid `Sel` only retains the latched preset and reports a selection error, without automatically stopping. When limits change, the previously stored preset must also be clamped again. With invalid limits, FreqRef returns to 0 and Run is disabled. When `Sel` changes while `RunRequest` is TRUE, the new speed is applied directly through the adapter for the VFD to execute its ramp according to its configuration.

The template runs **in the forward direction only**, so there is no reversing branch. If extended for reverse operation, drop DrvRun, verify FreqOut is near 0 or wait for TON before issuing DrvRev, then require rearming. `DrvRunning` and `FreqOut` are monitoring data, not used as interlocks because the template has no reversing operation. `FaultReset` is available only when `RunRequest=FALSE`; while DrvFault remains TRUE, reset can be sent to clear a resolved fault. E-Stop/STO is independent hardware outside the model. Cold start nonretentive, one ideal 100 ms scan task. Ensuring reset and stopping on the physical drive requires checking the adapter, VFD configuration and electrical circuit.

## Vendor-specific mapping

See `vendor_drive.md` for Mitsubishi FR (FX3U/FX5 IVDR, HED/HEE), Siemens S7-1200 `USS_Drive_Control` and S7-200 SMART `USS_CTRL`, Veichi VC `MODRW`, and Inovance Easy320/MD800. Veichi/Inovance VFD register addresses and control bits, as well as specific G120 configuration, **require the inverter manual – not yet in the repository**. There is no evidence confirming RH/RM/RL for a specific FR model, so they are listed only as an option requiring verification.

## Files and regeneration

`program.ladder.json` is the canonical source; `testcases.json`, `README.md`, `vendor_drive.md` are handwritten. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the following command.

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_preset_speed_select/program.ladder.json --out 30_templates/G06_drive/vfd_preset_speed_select
```

## Testing

`testcases.json` includes 4 sequences covering selection 1..4, Sel=0/5, speed changes while running, 0/300 Hz limits, changing and invalid min/max ranges, stopping, VFD faults, communication, Enable/Overload, reset and restart requests after recovery. Invariants check `DrvRun` during faults/stops and `FreqRef` limits, and reset when there is no RunRequest. The `software_checked` level covers schema, ST/IL model, XSD and mutation checks; real PLC/IDE execution has not been performed.

Sources opened and read directly (1-based PDF page numbers): `42ccf0ec3a21` pp.689–691; `59d55abddfe3` pp.343, 352–353; `2858fe1bb0a9` pp.923–924; `e01b21f7169d` pp.580–581; `8d9225e42bea` pp.200–201; `40ed6fcc29a3` p.39. Clamp, arm and automatic restart prevention rules are application design choices.

# VFD frequency-ramp interface adapter

The code below is integration pseudocode. The application interface `DrvRun`/`DrvRev`/`FreqRef` uses levels, not transactions. `DrvFault`, `DrvRunning`, `FreqOut`, `CommOK` must be read and normalized at the polling interval. `FaultReset` is issued natively on a rising edge only when stopped. Each adapter must ensure a fresh watchdog and STOP priority.

## Mitsubishi FR

| Interface | FX3U/FX5 and meaning | Source |
|---|---|---|
| `DrvRun`, `DrvRev` | IVDR (FNC271) writes the operation command, for example code `HFA` is the run command according to the FX5 table; the actual running bit requires the FR model manual | `42ccf0ec3a21` pp.689–690, `59d55abddfe3` p.350 |
| `FreqRef` | IVDR with `HED` writes the set frequency to RAM. The scale must be confirmed for each drive model | `59d55abddfe3` p.350 |
| `DrvRunning`, `DrvFault` | IVCK (FNC270) reads `H7A` status and `H74` fault. Decode bits according to the FR manual | `42ccf0ec3a21` pp.687–688, `59d55abddfe3` p.349 |
| `FreqOut` | IVCK `H6F` output frequency/speed, scale theo manual FR | `59d55abddfe3` tr.349 |
| `FaultReset` | IVDR `HFD` resets the drive when requested. Verify the model and stopped state. | `59d55abddfe3` pp.350,353 |
| Diagnostics/configuration | IVRD (FNC272), IVWR (FNC273), IVBWR (FNC274), IVMC (FNC275) | `42ccf0ec3a21` pp.691–698 |

```text
EVERY application scan: cache DrvRun, FreqRef (0.01 Hz), FaultReset
ON native channel available: prioritize stop command if DrvRun=FALSE
ELSE send HFA run command or HED frequency command per configured schedule
ON fresh IVCK H7A/H74/H6F: decode status, update CommOK and feedback
ON error/stale watchdog: CommOK := FALSE
```

FX5 `IVMC` writes two values (run and frequency) and reads two data values simultaneously (`42ccf0ec3a21` p.697; `59d55abddfe3` p.351). FX5 `HED` writes to RAM, while `HEE` writes to EEPROM. Select RAM for continuously changing setpoints to avoid EEPROM writes (`59d55abddfe3` p.350). Page 350 also requires `HFF=0` immediately before writing frequency on some models, and page 349 requires the corresponding setting when reading. Obtain the specific FR manual to identify the run bit, scale, and acceleration/deceleration parameters. **The FR ramp parameter number could not be confirmed from the pages reviewed**, so no arbitrary number is assigned.

**Update rate:** `59d55abddfe3` p.351 confirms one exchange per IVDR/IVCK/IVMC command; p.352 gives the formula `Tinv=T1+T2+T3`, which depends on scan, baud rate, and data-check time. Page 353 states that HFA IVDR is 15 characters, HED belongs to another 17-character group, and the data-check time for setting frequency in RAM is <12 ms under the described configuration. Therefore, **there is no fixed maximum write frequency**. Schedule native commands based on command completion time and the watchdog. A 300 ms ramp interval does not guarantee that IVDR will complete within 300 ms.

## Siemens G120

| Interface | Siemens USS PLC | Source |
|---|---|---|
| `DrvRun` | S7-1200 `USS_Drive_Control.RUN`; SMART `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923–925, `e01b21f7169d` tr.580–581 |
| `DrvRev` | `DIR`; the sample keeps forward direction. Verify polarity at the drive | `2858fe1bb0a9` p.925, `e01b21f7169d` p.581 |
| `FreqRef` | `SPEED_SP` REAL, which must be converted from 0.01 Hz to USS units according to the PLC/drive. SMART uses a percentage of full speed | `2858fe1bb0a9` pp.924–925, `e01b21f7169d` p.581 |
| `DrvRunning`, `DrvFault`, `FreqOut` | Status/Speed/Fault from USS, normalized to 0.01 Hz | `2858fe1bb0a9` pp.923–925, `e01b21f7169d` pp.580–581 |
| `CommOK` | Monitor `USS_Port_Scan`, timeout, and returned messages. Do not derive it from RUN | `2858fe1bb0a9` pp.922–925,929 |
| `FaultReset` | `F_ACK` on a rising edge | `2858fe1bb0a9` p.924, `e01b21f7169d` pp.580–581 |

```scl
// Pseudocode. Configure USS scaling for the drive.
SpeedSetpoint := INT_TO_REAL(FreqRef) * DriveUnitPerCentiHz;
USS_Drive_Control(RUN := DrvRun, F_ACK := ResetEdge,
                  DIR := ForwardDir, SPEED_SP := SpeedSetpoint);
// Call USS_Port_Scan according to the library contract to exchange data.
```

`USS_Drive_Control` only prepares outgoing data and interprets the previous response. `USS_Port_Scan` performs the actual transmission (`2858fe1bb0a9` p.925). `USS_CTRL` SMART also places data in the buffer, and `Resp_R` is set one scan after the response (`e01b21f7169d` pp.580–581). The polling rate depends on the port, baud rate, number of drives, and configuration. There is no guaranteed per-scan timing. **The G120 internal ramp-function generator and PROFINET telegram parameters require the G120 manual, which is not yet in the repository.** When using a PLC ramp, coordinate it with the native ramp to avoid cumulative delays.

## Veichi

| Interface | VC PLC | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | The Modbus master layer uses `MODRW` or serial transactions. Refer to the VFD register addresses, control word, and scaling | `8d9225e42bea` pp.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Poll status and use a watchdog. VC PLC supports RTU master on PORT1/PORT2 | `8d9225e42bea` pp.377–378 |

```text
IF serial_idle THEN send next configured write/read transaction END_IF
IF response_valid THEN normalize drive status and refresh watchdog END_IF
IF watchdog_expired THEN CommOK := FALSE END_IF
```

**The Veichi inverter manual is required and is not yet in the repository** for register addresses, control word, status bits, Hz scaling, reset, and ramp. `veichi_vc_modbus.json` describes PLC commands and cannot replace the drive manual. Do not enter assumed register values.

## Inovance

| Interface | Easy320/MD800 | Source |
|---|---|---|
| Run, direction, setpoint, and reset | MD800 protocol adapter via GE20-485/CAN. The drive manual is required | `40ed6fcc29a3` p.39 |
| Running/fault/frequency/CommOK | Read the response using the verified protocol, with a separate watchdog | `40ed6fcc29a3` p.39 |

```text
ON configured native bus update: convert held DrvRun and FreqRef to drive units
ON verified drive response: update DrvRunning, DrvFault, FreqOut, CommOK
ON timeout: CommOK := FALSE
```

`40ed6fcc29a3` p.39 only confirms that Easy320 uses GE20-485/CAN to connect to MD800. **The Inovance MD/MD800 inverter manual is required and is not yet in the repository** for the control word, addresses, scaling, timing, and ramp parameters. Do not infer the protocol or addresses.

## Two ramp stages and limits

The 300 ms PLC ramp changes the command value, while the drive may apply its own physical ramp. If both stages apply significant ramping, the actual acceleration/deceleration time will be longer than the PLC ramp target. The native ramp configuration, stop timeout, and stopping characteristics must be verified using the manual for the exact model and bench testing. When communication or healthy conditions are lost, the PLC immediately deasserts `DrvRun`. The actual coast behavior depends on the drive control configuration and must be checked on the target.
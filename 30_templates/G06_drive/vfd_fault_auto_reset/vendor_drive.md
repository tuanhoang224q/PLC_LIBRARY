# Abstract VFD adapter - vfd_fault_auto_reset

The code snippets are pseudo-ST at the PLC/adapter boundary. The driver maintains status reflected in the inputs on every scan. Level commands are sent cyclically or on change according to the vendor mechanism. The reset command accepts only a pulse edge. The adapter must enforce a status-freshness limit, limit the number of writes, and revoke run permission when the link fails. Do not infer register addresses from this template.

## Mitsubishi FR

| Abstract signal | PLC FX3U / FX5 | Source notes |
|---|---|---|
| `DrvRun`, `DrvRev` | FX3U `IVDR` FNC271; FX5 `IVDR(EN,s1,s2,s3,n,d)` | `42ccf0ec3a21` tr.689–690; `31932c6bc71b` tr.1103–1104 |
| `FreqRef` | The adapter writes the setpoint value using a command supported by the drive, possibly `IVDR`/`IVMC` | `42ccf0ec3a21` pp.689,697; check native units in the drive manual |
| `DrvRunning`, `FreqOut`, `DrvFault` | `IVCK` FNC270 / FX5 `IVCK` reads monitor values | `42ccf0ec3a21` pp.687–688; `31932c6bc71b` pp.1101–1102 |
| `FaultReset` | Control transaction corresponding to the drive reset | The reset command/code and confirmation conditions require the manual for the specific FR inverter |
| `CommOK` | TRUE only after successful transactions with fresh status | FX5 has three command status bits in parameter `d`/`d2`; `31932c6bc71b` pp.1101–1104 |

```st
(* Pseudo-ST: adapter FX3U/FX5 coordinates transactions *)
IF NOT CommOK OR NOT StopOK THEN NativeRun := FALSE;
ELSE NativeRun := DrvRun; END_IF;
IF ResetEdge AND NOT DrvRun THEN QueueDriveReset := TRUE; END_IF;
(* Send only the command code, mode, and native units verified in the FR manual. *)
```

`IVRD` FNC272 reads parameters and `IVWR` FNC273 writes parameters (`42ccf0ec3a21` pp.691–694). `IVMC` FNC275 sends the command and sets frequency while receiving two monitor values (`42ccf0ec3a21` p.697). FX5 uses separate channels and status bits. The adapter must handle BUSY/completion/error before updating `CommOK`. `59d55abddfe3` p.831 describes checking the permitted communication interval, cable, and termination resistor when a communication alarm occurs. **No timeout parameter number is confirmed on this page**. Codes H7B/H6F/H70/H74/HFA/HED and their corresponding values may be used only after cross-checking pp.350–360 and the manual for the exact drive.

## Siemens G120

| Abstract signal | S7-1200 USS / S7-200 SMART | Source |
|---|---|---|
| `DrvRun` | `USS_Drive_Control.RUN` / `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923–925; `e01b21f7169d` tr.580–581 |
| `DrvRev` | `DIR`, synchronize the sign with `SPEED_SP` | `2858fe1bb0a9` p.925; `e01b21f7169d` p.581 |
| `FreqRef` | Convert 0,01 Hz to `SPEED_SP` using the drive's reference speed | A G120 manual is required to select the scaling |
| `FaultReset` | Rising edge on `F_ACK` in `USS_CTRL` | `e01b21f7169d` p.581; check the specific S7-1200 parameters |
| `DrvRunning`, `DrvFault`, `FreqOut` | `STATUS1`, `SPEED`; SMART `Run_EN`, `Fault`, `Speed` | `2858fe1bb0a9` tr.923–925; `e01b21f7169d` tr.580–582 |
| `CommOK` | `USS_Port_Scan.ERROR`, `STATUS`, and valid response time | `2858fe1bb0a9` pp.922,928–929 |

```scl
(* S7-1200 USS_Drive_Control is called every cycle; call Port_Scan frequently enough. *)
USS_RUN := DrvRun AND CommOK;
USS_DIR := NOT DrvRev;  // check the direction convention on p.925
USS_F_ACK := FaultReset;
(* SPEED_SP and STATUS1 must be normalized for the specific drive. *)
```

`USS_Drive_Control` only updates the buffer. `USS_Port_Scan` performs the actual transmission and reception and must be called frequently enough to avoid timeouts (`2858fe1bb0a9` pp.922,925). Code `16#818B` means the drive does not respond after retries and is reported only by `USS_Port_Scan`. `16#8184` indicates an incorrect checksum, and `16#8180` indicates an incorrect response length (`2858fe1bb0a9` pp.928–929). Capture the ERROR/STATUS pulse in the correct scan and latch it in the adapter. Consult the G120 manual to configure telegram-loss/timeout handling. The G120 manual is not yet available in the repository.

## Veichi

| Abstract signal | VC PLC / MODRW | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Modbus write packet to the slave according to the VFD manual | VC PLC `MODRW` parameters `S1` channel, `S2` slave, `S3` function, `S4` address, `S5` count, `D1` buffer; `8d9225e42bea` pp.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Modbus read packet and response/timeout validation | `8d9225e42bea` pp.201,377 |

```st
(* PLC VC - pseudo driver *)
IF SendSlotReady THEN
    MODRW_Request := BuildFromVerifiedVfdManual(DrvRun, DrvRev, FreqRef, FaultReset);
END_IF;
CommOK := FreshValidResponse AND NOT PortError;
```

**Inverter manual required – not available in the repository** for Veichi register addresses, control word, fault reset, Hz scaling, timeout, and error codes. Appendix F p.377 describes the VC PLC Modbus slave, not the VFD register map.

## Inovance

| Abstract signal | Easy320 / MD800 | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Adapter via GE20-485 or CAN. Select commands after obtaining the VFD manual | `40ed6fcc29a3` p.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Valid feedback from the drive and watchdog | `40ed6fcc29a3` p.39 confirms the connection only |

```st
(* Pseudo-ST: select the frame after obtaining the MD800 manual *)
AdapterRun := DrvRun AND CommOK;
IF FaultReset AND NOT DrvRun THEN AdapterResetPulse := TRUE; END_IF;
```

**VFD manual required - not available in the repository** for register addresses, control bits/words, frequency scaling, timeout, and MD/MD800 fault codes. `40ed6fcc29a3` p.39 only confirms the GE20-485/CAN connection between Easy320 and MD800.

## Contract differences

A one-scan reset pulse is issued only after DrvFault has remained absent continuously for 5 s. The adapter must ensure that the reset is written only once and that the status is fresh. After three pulses within 60 s, the next fault locks out the system until ResetPB. The drive must also be prevented from restarting automatically when AutoRestart=FALSE.

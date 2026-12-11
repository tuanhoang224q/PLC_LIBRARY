# VFD control word adapter - bench illustration

`CtrlWord` is a word from 0..63 using the convention defined in the README. Every adapter must prioritize stop, monitor timeouts, and maintain the condition that the system does not restart automatically after a fault. `DrvRun`/`DrvRev`/`FreqRef` are levels updated at the end of each scan; `FaultReset` is a one-scan pulse. Native bits and scaling may be used only after checking the manual for the exact VFD model.

## Mitsubishi FR

| Abstract signal | FX3U/FX5 command/monitor | Source |
|---|---|---|
| `DrvRun`, `DrvRev` | Adapter encodes operating commands according to the FR model. Refer to IVDR/IVWR. Do not write the convention word directly | `42ccf0ec3a21` pp.689,693; `59d55abddfe3` pp.343–350 |
| `FreqRef` (0,01 Hz) | Write the frequency setpoint via IVDR/IVWR depending on the model and mode. Verify the scaling for the FR | `42ccf0ec3a21` pp.689,693 |
| `FaultReset` | Reset with condition checks through the adapter. Confirm the FR code | `42ccf0ec3a21` p.697 (IVMC) |
| `DrvFault`, `CommOK` | IVCK checks transmission status. IVRD/IVDR read status or monitor values according to model capabilities | `42ccf0ec3a21` pp.687,689,691 |

```st
(* Connection-layer pseudocode, command names illustrate the FX3U manual. *)
IF NOT CommOK OR NOT StopOK OR DrvFault THEN
    NativeRunRequest := FALSE;
ELSE
    NativeRunRequest := DrvRun;
END_IF;
(* IVDR/IVWR: map the request and frequency using the verified FR command table. *)
```

FX5 has corresponding IVCK/IVDR groups (`31932c6bc71b` pp.1101–1103). FX5 FR communication also has command-code tables H7B, H6F, H70, H74, HFA/HED in `59d55abddfe3` pp.343–350. These are function codes in the protocol table and do not confirm the bit positions of the bench `CtrlWord`. IVCK, IVRD, and IVWR have their own native timing/result bits. The adapter must retrieve the completion result and set `CommOK` based on the latest check. Do not assume a one-scan Req/Done handshake for IVDR.

## Siemens G120

| Abstract | S7-1200 `USS_Drive_Control` | S7-200 SMART `USS_CTRL` |
|---|---|---|
| `DrvRun` | `RUN` | `RUN` |
| `Off2Req`/`Off3Req` | `OFF2 := NOT Off2Req`, `OFF3 := NOT Off3Req` when enabled | `OFF2`/`OFF3` according to the target library stop level. Check polarity |
| `FaultReset` | `F_ACK` | `F_ACK` on rising edge |
| `DrvRev` | `DIR` coordinated with the sign of `SPEED_SP` | `DIR` coordinated with the sign of `Speed_SP` |
| `FreqRef` | `SPEED_SP` REAL configured speed percentage | `Speed_SP` REAL percentage |
| `DrvFault`, `CommOK` | `FAULT` + `USS_Port_Scan.ERROR/STATUS` | `Fault`, `Resp_R`, `Error` + watchdog |

`2858fe1bb0a9` pp.922–925 confirms `USS_Port_Scan`, control terminals, and that `DIR` direction depends on the sign of `SPEED_SP`. `e01b21f7169d` pp.580–582 confirms USS_CTRL and rising-edge Ack. On S7-1200, `OFF2/OFF3=FALSE` means stop. The adapter must verify polarity on the S7-200 SMART version before conversion.

```scl
USS_RUN := DrvRun AND CommOK;
USS_OFF2 := NOT Off2Req AND StopOK AND CommOK;
USS_OFF3 := NOT Off3Req AND StopOK AND CommOK;
USS_F_ACK := FaultReset;
(* SPEED_SP must convert 0.01 Hz to % using the verified configured frequency. *)
```

The `USS_Port_Scan` cycle must be fast enough to prevent a timeout. Data may be from the previous response. `USS_Drive_Control` writes to a buffer and does not transmit automatically when called (`2858fe1bb0a9` pp.922,925). The manual for the specific Siemens G120 model is not available in the repository. Do not assign a PROFIdrive telegram or control-word bit without verification.

## Veichi

| Abstract | VC PLC adapter | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Package the VFD control registers when the manual is available | `8d9225e42bea` pp.200–201, MODRW |
| `DrvFault`, `CommOK` | Read status and monitor MODRW results | `8d9225e42bea` p.201 |

```text
IF transaction_ready THEN MODRW(Channel, Slave, Function, DriveRegister, Count, Buffer);
(* Select DriveRegister/Function/Count only after obtaining the VFD manual. *)
```

MODRW on VC is a Modbus master instruction using channel, slave, function, address, element count, and D-area parameters (`8d9225e42bea` pp.200–201). **Veichi VFD manual required - not available in the repository** to determine addresses, control word, scaling, and polarity.

## Inovance

| Abstract | Easy320/MD800 adapter | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Map commands according to the MD800 model protocol | `40ed6fcc29a3` p.39 |
| `DrvFault`, `CommOK` | Read feedback and timeout from the adapter | `40ed6fcc29a3` p.39 confirms the connection only |

```text
IF CommOK THEN EncodeDriveCommand(DrvRun, DrvRev, FreqRef, FaultReset);
(* EncodeDriveCommand is the integration point and has no native definition yet. *)
```

Easy320 connects to MD800 via GE20-485/CAN according to `40ed6fcc29a3` p.39. **Inovance VFD manual required - not available in the repository** for control-word addresses/bits, frequency units, and feedback. The adapter must synchronize status every scan from the latest poll with a timestamp, handle native Done/Error itself, and must not reissue Run after recovery.

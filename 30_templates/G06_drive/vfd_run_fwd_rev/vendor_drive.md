# Vendor-specific VFD adapters

All examples below are **adapter-layer pseudocode**. The adapter receives commands every scan and returns validated status, with a watchdog and status-image updates every 100 ms on the test bench. Communication commands are asynchronous and do not block the scan cycle. RUN/STOP and setpoint are level values, while reset is edge-detected, queued, and issued only when DrvRun is FALSE. Do not automatically re-enable Run after a link failure.

## Mitsubishi FR
| Abstract signal | FX3U/FX5, adapter task | Source |
|---|---|---|
| `DrvRun` / `DrvRev` | IVDR FNC271 (FX3U), `HFA` code for the Run command, with direction and STOP configured according to the exact FR manual | `42ccf0ec3a21` pp.689–690, `59d55abddfe3` p.350 |
| `FreqRef` 0.01 Hz | IVDR `HED` writes the set frequency to RAM. Before that, use `HFF=0` as documented. Convert the value according to the FR manual | `59d55abddfe3` p.350 |
| `FaultReset` | IVDR `HFD` (inverter reset, s3=`H9696`) or a separately validated fault-acknowledgment mechanism | `59d55abddfe3` p.350 |
| `DrvRunning`, `DrvFault` | IVCK FNC270 codes `H7A` for status and `H74` for error. Interpret the bits using the FR manual | `42ccf0ec3a21` pp.687–688, `59d55abddfe3` p.349 |
| `FreqOut`, `CurrentOut` | IVCK `H6F` for frequency and `H70` for current. Normalize to 0.01 Hz / 0.01 A | `59d55abddfe3` p.349 |
| Inverter parameters | IVRD FNC272 reads parameters, IVWR FNC273 writes them, and IVBWR FNC274 writes a group. Do not use IVRD to read monitor code H6F | `42ccf0ec3a21` pp.691–696 |
| Combined exchange | IVMC FNC275 sends the command/frequency and reads status/frequency in one task | `42ccf0ec3a21` pp.697–698 |

```st
IF DrvRun AND CommOK THEN
    QueueWrite(HFA, EncodeRunDirection(DrvRev));
ELSE
    QueueWrite(HFA, EncodeStop());
END_IF;
QueueWrite(HED, EncodeFrequency(FreqRef));
PollMonitor(H6F); PollMonitor(H70); PollMonitor(H74); PollMonitor(H7A);
(* EncodeRunDirection, EncodeStop, EncodeFrequency depend on the FR model manual. *)
```

FX3U `IVDR(S1,S2,S3,n)`, `IVCK(S1,S2,D,n)`, and `IVRD(S1,S2,D,n)` follow the sources above. FX5 has the corresponding instruction family (`31932c6bc71b` pp.1101–1105). The driver must wait for completion, check errors, and ensure the status image is fresh before setting CommOK. `59d55abddfe3` pp.351–353 confirms that IVCK/IVDR take one exchange cycle, IVRD takes two or three cycles, and HFD does not respond immediately. Reset may take approximately 2.2 s. A port using IVCK–IVMC must not mix RS/RS2/ADPRW on the same port (`42ccf0ec3a21` p.692). The HFA/HED code table does not provide control-bit values or scaling for every model. A specific FR manual is required.

## Siemens G120
| Abstract signal | PLC USS | Source |
|---|---|---|
| `DrvRun`, `DrvRev` | S7-1200 `USS_Drive_Control.RUN`, `DIR` (check direction and the SPEED_SP sign) | `2858fe1bb0a9` pp.923–925 |
| `FreqRef` | `SPEED_SP` REAL expressed as a percentage of the configured frequency. The adapter converts from Hz to % | `2858fe1bb0a9` pp.923–924 |
| `FaultReset` | `F_ACK` fault-acknowledgment edge | `2858fe1bb0a9` pp.923–924 |
| `DrvRunning`, `DrvFault` | `RUN_EN`, `FAULT`, `INHIBIT`, `STATUS1` after a valid message | `2858fe1bb0a9` pp.923–925 |
| `FreqOut`, `CurrentOut` | `SPEED` is the speed feedback. Current requires a separately verified telegram/parameter | `2858fe1bb0a9` pp.923–925 |
| S7-200 SMART | `USS_CTRL.RUN`, `DIR`, `Speed_SP`, `F_ACK`, `Run_EN`, `Fault`, `Speed`; `Resp_R` indicates a response in one scan | `e01b21f7169d` pp.580–581 |

```scl
USS_Drive_Control_DB(RUN := DrvRun, DIR := NOT DrvRev,
    F_ACK := FaultReset, SPEED_SP := HzToConfiguredPercent(FreqRef),
    DRIVE := DriveId, PZD_LEN := ConfiguredPzdLength);
(* USS_Port_Scan performs transmission; read a valid response image to assign CommOK. *)
```

S7-1200 `USS_Drive_Control` only configures the buffer. `USS_Port_Scan` performs the exchange. The response may be from the previous cycle (`2858fe1bb0a9` p.925). `USS_CTRL` on S7-200 SMART allows only one instance per drive (`e01b21f7169d` p.580). The G120 drive manual is not available in the repository. PROFINET telegram bits, scaling, and G120 parameter addresses **require the VFD manual, which is not available in the repository**.

## Veichi
| Abstract signal | PLC VC MODRW / Modbus | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Write registers/coils via `MODRW` once the VFD mapping table is available. Prioritize stop in the queue | `8d9225e42bea` pp.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CurrentOut`, `CommOK` | Read FC03/04 if supported by the PLC/model. Normalize values and apply a timeout | `8d9225e42bea` pp.201,377 |

```text
MODRW(channel, slave, function, drive_register_from_manual, count, buffer)
IF timeout_or_invalid_response THEN CommOK := FALSE;
```

VC1S/VC1L support 03/04/06/16. VC2/3/5 have a different instruction set (`8d9225e42bea` p.201). Select according to the specific PLC. **Veichi VFD registers, control word, direction bit, and frequency scaling require the VFD manual, which is not available in the repository.**

## Inovance
| Abstract signal | MD/MD800 adapter | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Encode the communication frame/word according to the MD/MD800 manual | `40ed6fcc29a3` p.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CurrentOut`, `CommOK` | Response decoder + watchdog and scaling | `40ed6fcc29a3` p.39 |

```text
IF new_status_frame_valid THEN UpdateNormalizedInputs();
IF link_timeout THEN CommOK := FALSE;
```

Easy320 connects to MD800 via GE20-485 and CAN according to `40ed6fcc29a3` p.39. **MD/MD800 registers, control word, bits, and scaling require the VFD manual, which is not available in the repository.**

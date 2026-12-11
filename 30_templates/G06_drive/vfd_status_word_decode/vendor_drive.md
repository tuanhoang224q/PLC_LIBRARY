# Status word decoding adapter – bench demonstration

`StatusWord` is populated by the driver from the raw 16-bit word. `CommOK` is based on a response updated within the validity period. `Ready`, `Running`, `Fault`, `Warning`, and `AtSetpoint` are currently illustrative labels for bits 0–4 and must be checked against the VFD manual before being used for interlocks. The adapter retains raw data when the link is lost and marks application flags as invalid.

## Mitsubishi FR

| Abstraction | Communication/monitor | Source |
|---|---|---|
| `StatusWord` | Assemble from the corresponding confirmed FR monitor values, or use the returned word if supported by the model | `42ccf0ec3a21` pp.687–693 |
| `CommOK` | Result of IVCK / IVRD communication and adapter timeout | `42ccf0ec3a21` pp.687,691 |
| `Ready`, `Running`, `Fault`, `Warning`, `AtSetpoint` | Look up FR monitor codes. Do not use sample bits directly | `59d55abddfe3` pp.343–350 |

```st
(* Pseudocode, no communication instructions in Ladder-IR. *)
IF NativeReadValid THEN
    StatusWord := DriveStatusRaw;
    CommOK := TRUE;
END_IF;
IF NativeTimeout THEN CommOK := FALSE; END_IF;
```

FX3U IVCK/IVDR/IVRD/IVWR in `42ccf0ec3a21` pp.687–693, FX5 IVCK/IVDR `31932c6bc71b` pp.1101–1103. FX5 inverter communications describe H6F output frequency, H70 current, H74 fault, and H7B mode in `59d55abddfe3` pp.343–350. These are monitor/command codes, not status bits under the 0–4 convention. The driver must poll and map completion states separately according to the native instruction.

## Siemens G120

| Abstraction | S7-1200 USS_Drive_Control | S7-200 SMART USS_CTRL |
|---|---|---|
| `StatusWord` | `STATUS1` (WORD) | `Status` (WORD) |
| `Running` | `RUN_EN` | `Run_EN` |
| `Fault` | `FAULT` | `Fault` |
| `Ready` | Check `INHIBIT` and the VFD manual | Check `Inhibit` and the VFD manual |
| `CommOK` | `USS_Port_Scan.ERROR`, poll watchdog | `Resp_R`, `Error`, poll watchdog |
| `Warning`, `AtSetpoint` | Look up the VFD `STATUS1` bits | Look up the VFD status word |

`2858fe1bb0a9` pp.923–925 confirms STATUS1 differs from the instruction error `STATUS`. `e01b21f7169d` pp.580–582 confirms `Status` is the raw drive word, `Resp_R` is a one-scan pulse when a response is received, and `Fault`, `Run_EN` are separate pins.

```scl
IF NewDriveResponse AND NOT NativeError THEN
    StatusWord := WORD_TO_INT(STATUS1);
    CommOK := TRUE;
END_IF;
IF PollWatchdogExpired THEN CommOK := FALSE; END_IF;
(* Use RUN_EN and FAULT directly for status flags until VFD bits are verified. *)
```

S7-1200 USS_Port_Scan must be called frequently enough to avoid timeout (`2858fe1bb0a9` p.922). STATUS1 may be the response from the previous scan (`2858fe1bb0a9` p.925). The G120 manual is not yet available in the repository, so the bit positions for Ready/Warning/AtSetpoint must be verified.

## Veichi

| Abstraction | PLC VC | Source |
|---|---|---|
| `StatusWord` | Data read using `MODRW` FC03/04, depending on the VC model | `8d9225e42bea` pp.200–201 |
| `CommOK` | Watchdog and MODRW transaction error code | `8d9225e42bea` p.201 |
| Bit flags | Decode only after bit positions are known from the VFD manual | No VFD source available |

```text
MODRW(Channel, Slave, Function, DriveStatusRegister, Count, Buffer);
ON_VALID_RESPONSE: StatusWord := BufferWord;
```

VC MODRW describes `S1` channel, `S2` slave, `S3` function, `S4` address, `S5` element count, and `D` result area in `8d9225e42bea` pp.200–201. **Veichi inverter manual required - not yet available in the repository** for addresses/status bits.

## Inovance

| Abstraction | Easy320/MD800 | Source |
|---|---|---|
| `StatusWord` | Driver reads the status word according to the MD800 documentation | `40ed6fcc29a3` p.39 only confirms the connection path |
| `CommOK` | Poll watchdog qua GE20-485/CAN | `40ed6fcc29a3` tr.39 |
| Bit flags | Look up the inverter manual | No VFD source available |

```text
IF NewResponseValid THEN StatusWord := ReceivedStatusWord;
IF LinkTimeout THEN CommOK := FALSE;
```

Easy320 can connect to MD800 using GE20-485/CAN (`40ed6fcc29a3` p.39). **Inovance inverter manual required - not yet available in the repository** for protocol, address, status word, scaling, and timeout. Each driver scan reflects the latest state and `CommOK`. A native transaction completion pulse must not be treated as a continuously asserted running-status flag.

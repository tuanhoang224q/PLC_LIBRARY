# VFD driver connection – vfd_preset_speed_select

Ladder-IR sends `DrvRun` level, `DrvRev=FALSE`, `FreqRef` INT in 0.01 Hz and `FaultReset` level. Adapter reads/normalizes `DrvRunning`, `DrvFault`, `FreqOut` 0.01 Hz, `CommOK` before each scan. The bus cycle may be slower than one scan; retain the latest valid status snapshot and set CommOK FALSE when overdue according to the watchdog configured in the adapter. The frequency command is updated only periodically or upon change and successful writing must be verified. `FaultReset` requires edge detection at the adapter. The tables below describe source pins and points to verify on the specific VFD model.

## Mitsubishi FR

| Interface | FX3U/FX5 FR – proposed connection | Evidence |
|---|---|---|
| `FreqRef` | Convert `INT / 100` to Hz and encode according to the verified FR resolution; `IVDR` with S2=`HED` writes RAM, `HEE` writes EEPROM. Do not write EEPROM continuously | `42ccf0ec3a21` pp.689–690 |
| `DrvRun` / `DrvRev` | Map the run/direction command to `IVDR` S2=`HFA` according to the encoding of the exact FR model. Stop is achieved by withdrawing run | `42ccf0ec3a21` p.690 |
| `DrvFault`, `DrvRunning`, `FreqOut` | `IVCK` monitor or corresponding read command; verify code/status on the inverter | `59d55abddfe3` pp.343, 353 |
| `CommOK` | Exchange/error status at the PLC, FX3U M8151/M8152 and D8152 ch1, after error and timeout filtering | `42ccf0ec3a21` p.690 |
| `FaultReset` | `IVDR` S2=`HFD`, S3=`H9696` after edge and when there is no run request; do not expect an immediate response | `42ccf0ec3a21` p.690 |

FX3U `IVDR(S1,S2,S3,n)` uses S1 station K0..K31, S2 command code, S3 value, n channel 1/2 (`42ccf0ec3a21` p.689). When writing frequency, the manual states that `HFF=0` must be executed immediately before IVDR and the link expansion settings must be checked (`42ccf0ec3a21` p.690). FX5 supports inverter communication over RS-485 (`59d55abddfe3` p.343). The actual model/firmware/port selection and frequency data code must be confirmed. Pseudocode example without fixed FR encoding:

```st
IF NewFrequency AND CommOK THEN
    IVDR(Station, HFF, 0, Channel);
    IVDR(Station, HED, EncodeFR(FreqRef), Channel);
END_IF;
IF RunChanged THEN IVDR(Station, HFA, EncodeRun(DrvRun, DrvRev), Channel); END_IF;
```

Two preset implementation methods: **(a) multi-speed inputs** `RH/RM/RL` are an option requiring comparison with the FR hardware manual and the speed selection configuration of the installed model; **repository sources for pins and bit combinations have not been verified**, so no bit table is provided. **(b) communication** uses HED RAM as above to change `FreqRef` directly and prioritize new writes. `HEE` writes to EEPROM only when configuration storage is intentional. The adapter must serialize HFF/HED writes and run commands to avoid undefined ordering, keeping `CommOK` FALSE on bus errors. Completion device M8029 and status M8151/M8152 apply to FX3U, while FX5 status devices must be verified in the FX5 manual. Do not mix IVDR with ADPRW/RS/RS2 on the same FX3U port (`42ccf0ec3a21` p.690).

## Siemens G120

| Interface | USS S7-1200 / S7-200 SMART | Source |
|---|---|---|
| `DrvRun` | `USS_Drive_Control.RUN` / `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923, `e01b21f7169d` tr.580–581 |
| `DrvRev` | For the forward direction of the template, `DIR=TRUE` on S7-1200 (forward DIR concept); recheck against model direction and polarity. S7-200 SMART DIR must be checked together with sign SPEED_SP | `2858fe1bb0a9` p.924, `e01b21f7169d` p.581 |
| `FreqRef` | `SPEED_SP` REAL %, calculate `100.0 * (FreqRef / 100.0) / FreqBaseHz` with FreqBaseHz>0 | `2858fe1bb0a9` p.924, `e01b21f7169d` p.581 |
| `DrvRunning`, `DrvFault` | `RUN_EN`, `FAULT`; check `INHIBIT`, error `ERROR` and `STATUS` | `2858fe1bb0a9` p.924 |
| `FreqOut` | `SPEED` % × `FreqBaseHz`, converted to INT 0.01 Hz after range checking | `2858fe1bb0a9` p.924 |
| `CommOK` | `USS_Port_Scan` and receipt of `NDR`/`ERROR` with status age monitoring | `2858fe1bb0a9` pp.923–924 |
| `FaultReset` | Generate an edge on `F_ACK`, only when RunRequest FALSE | `2858fe1bb0a9` p.923, `e01b21f7169d` p.581 |

No dedicated G120 manual is available in the repository. The USS pins belong to the S7-1200/S7-200 SMART PLC layer, while drive configuration, `FreqBaseHz`, PROFINET telegrams, addresses and the G120 control word **require the drive manual – not available in the repository**. S7-1200 `SPEED_SP` is a percentage of the configured frequency, with a range of -200..200%. The adapter uses only `FreqBaseHz>0` and limits the conversion according to the configuration, disabling RUN when mapping is invalid. `OFF2`/`OFF3` are additional stop signals with distinct semantics; select normal levels according to the drive configuration, prioritizing the application stop request. Illustrative SCL snippet:

```scl
IF FreqBaseHz > 0.0 THEN
    UsSpeedPercent := (INT_TO_REAL(FreqRef) / 100.0) * 100.0 / FreqBaseHz;
END_IF;
"USS_Drive_Control_DB"(RUN := DrvRun, OFF2 := Off2Healthy, OFF3 := Off3Healthy,
    F_ACK := ResetPulse, DIR := TRUE, DRIVE := DriveAddress,
    PZD_LEN := PzdLength, SPEED_SP := UsSpeedPercent,
    RUN_EN => RunFeedback, FAULT => FaultFeedback, SPEED => SpeedPercent);
```

USS_Drive_Control prepares the buffer; `USS_Port_Scan` performs communication, so it must be called at the correct interval and feedback values must be accepted only when new status is received (`2858fe1bb0a9` pp.923–925). S7-200 SMART `USS_CTRL` must be enabled continuously, with only one instance per drive, and `Resp_R` goes high for one scan upon receiving a response (`e01b21f7169d` pp.580–581). The adapter retains status across scans without a response, and timeout sets CommOK FALSE.

## Veichi

| Interface | PLC VC MODBUS | Source |
|---|---|---|
| `FreqRef`, `DrvRun`, `DrvRev`, `FaultReset` | Adapter maps to registers/coils once the **Veichi drive** manual is available, currently absent from the repository | `8d9225e42bea` pp.200–201 (PLC instructions only) |
| `FreqOut`, `DrvRunning`, `DrvFault` | `MODRW` reads data if supported by the drive, normalizing units and flags | `8d9225e42bea` p.201 |
| `CommOK` | Successful RTU transaction and end-to-end watchdog, with error clearing at the adapter | `8d9225e42bea` pp.200–201 |

VC PLC provides `MODRW(S1,S2,S3,S4,S5,D)` with S1 channel, S2 slave, S3 function, S4 start address, S5 element count, D buffer. P.201 confirms that supported functions depend on the VC model. Frequency registers, control word and Veichi VFD scaling **require the drive manual – not available in the repository**. LAD pseudocode:

```text
IF NewSetpoint AND VerifiedDriveMap THEN
    MODRW(Channel, Slave, SupportedWriteFunction, DriveFreqRegister, Count, EncodedFreqBuffer)
END_IF
IF PollDue THEN
    MODRW(Channel, Slave, SupportedReadFunction, DriveStatusRegister, Count, StatusBuffer)
END_IF
```

`MODRW` can operate with a level-triggered EN signal. The adapter must orchestrate transactions, update feedback cyclically, and prevent repeated writes. Do not preassign function codes across different VC models.

## Inovance

| Interface | Easy320 → MD800 | Source |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | The converter to the MD800 protocol/telegram must be designed once the VFD manual is available | `40ed6fcc29a3` p.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | The adapter reads status, runs a watchdog, and scales according to data defined in the VFD manual | `40ed6fcc29a3` p.39 |

The Easy320 manual documents the MD800 connection via the GE20-485 expansion card and CAN network (`40ed6fcc29a3` p.39). Register addresses, control word, frame, and MD/MD800 frequency scaling are not specified. **The VFD manual is required and is not available in the repository** before connection. The ST excerpt describes the boundary:

```st
IF AdapterConfigured AND CommOK THEN
    DesiredRun := DrvRun;
    DesiredFreqCentihz := FreqRef;
    ResetEdge := FaultReset AND NOT PreviousReset;
END_IF;
PreviousReset := FaultReset;
```

For all four vendors, do not treat issuing a command as proof that it was executed. The application contract has no Done/Error, so the adapter is responsible for feedback, retries, timeouts, command ordering, and duplicate-send prevention. Simulation on a test bench only. Do not use with real loads until the entire driver layer has been verified.

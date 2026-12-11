# Adapter motion – axis_power_reset

The tables map application signals to an illustrative adapter. ST/SCL snippets are pseudocode at the adapter boundary. Verify the signatures and states on the target runtime. `AxErrorId` is an application INT type and must be mapped from the native error code.

## PLCopen / CODESYS SoftMotion

| Abstraction | PLCopen Part 1 | Source |
|---|---|---|
| `AxEnable` → `AxPowered` | `MC_Power.Enable` → `Status` | `adac5d8d5f77` tr.29 |
| `AxResetExec` → `AxDone` | `MC_Reset.Execute` → `Done` | `adac5d8d5f77` tr.80 |
| `AxError`, `AxErrorId` | FB/axis errors and ErrorID, with the error source distinguished | `adac5d8d5f77` pp.20–21, 29, 80 |
| `AxStandstill` | axis status. Reset only in ErrorStop according to standard semantics | `adac5d8d5f77` pp.13–17, 80 |

```st
PowerFb(Axis := AxisRef, Enable := AxEnable);
ResetFb(Axis := AxisRef, Execute := AxResetExec);
AxPowered := PowerFb.Status;
(* AxDone is taken from ResetFb.Done. Map errors from the dedicated FB/axis. *)
```

`Execute` is rising-edge triggered. Keep it TRUE until Done/Error/Aborted, then lower it for at least one scan. While Execute remains TRUE, the terminal response is held. Busy ends on Done/Aborted/Error (`adac5d8d5f77` pp.19–25). With `SM3_Basic 4.17`, `AXIS_REF_SM3` is required. `MC_Power.Enable` enables FB processing, while `bRegulatorOn`/`bDriveStart` control power. `Status` indicates readiness (see note `S09_PLCOPEN_SOFTMOTION.md`). Check the actual library declaration before building.

## Mitsubishi FX3U/FX5

| Abstraction | Command/adapter | Source |
|---|---|---|
| `AxEnable`, `AxPowered` | enable the servo via drive output and dedicated feedback. Check the drive manual | FX3U positioning manual `42ccf0ec3a21` pp.549–550 |
| `AxResetExec`, `AxDone` | reset servo faults according to the drive. Servo manual required | `42ccf0ec3a21` pp.550–562 only verifies positioning commands |
| `AxHomed` | FX3U `DSZR`/`ZRN`, FX5 `DSZR`/`DDSZR` | `42ccf0ec3a21` tr.550, 556; `31932c6bc71b` tr.1017–1024 |
| Other motion commands via adapter | FX3U `DRVA`/`DRVI`/`PLSV`; FX5 `DRVA`/`DRVI`/`PLSV` | `42ccf0ec3a21` pp.558,560,562; `31932c6bc71b` pp.1041–1064 |

```st
(* FX adapter pseudo-ST. The power request is passed to the configured drive. *)
NativeServoEnable := AxEnable;
IF RisingEdge(AxResetExec) THEN QueueServoReset := TRUE; END_IF;
(* Done is TRUE only after the drive confirms the reset. *)
```

FX positioning commands output pulses, and completion status depends on the channel/configuration. The overview pages pp.558–562 do not provide enough conditions to reliably assign `M8029`/`M8329` or the pulse-output-active flag for each axis. Check the Positioning Control Edition manual and CPU/adapter manual before implementation. `AxDone` is the adapter's normalized feedback. Do not connect it directly to an unverified M8xxx.

## Siemens S7-1200

| Abstraction | PTO technology object | Source |
|---|---|---|
| `AxEnable` → `AxPowered` | `MC_Power.Enable` → `Status` | `2858fe1bb0a9` tr.534–535 |
| `AxResetExec` → `AxDone` | `MC_Reset.Execute` → `Done` | `2858fe1bb0a9` tr.535 |
| `AxError`/`AxErrorId` | `Error`, `ErrorID`, `ErrorInfo` of the instruction and axis status | `2858fe1bb0a9` pp.535–536 |

```scl
"MC_Power_DB"(Axis := AxisTO, Enable := AxEnable, StartMode := ConfigStartMode,
              StopMode := ConfigStopMode, Status => AxPowered);
"MC_Reset_DB"(Axis := AxisTO, Execute := AxResetExec, Done => ResetDone);
```

Configure `StartMode`/`StopMode` according to the technology object. Do not hardcode them. Convert `ErrorID` WORD to the application INT code with range checking. Disabling the axis aborts motion tasks (`2858fe1bb0a9` p.535).

## Veichi

| Abstraction | VC basic / VC5 EtherCAT | Source |
|---|---|---|
| `AxEnable`, `AxPowered` | VC5 `MC_Power` Enable/Status | `55c9c3ae219d` tr.43–44 |
| `AxResetExec`, `AxDone` | VC5 `MC_Reset` Execute/Done | `55c9c3ae219d` tr.45–46 |
| `AxHomed`, position | VC basic `ZRN`, `DRVA`, `DRVI`, `PLSV` | `8d9225e42bea` pp.240–243 |

```st
(* VC5 adapter pseudo-ST. FB instance for the configured axis *)
VC5PowerEnable := AxEnable;
VC5ResetExecute := AxResetExec;
AxDone := VC5ResetDone;
```

VC basic uses native pulse commands and requires verified driver feedback for completion and errors. VC5 has dedicated motion FBs. Check the signature and scan lifecycle before mapping. The initial reset fault must be distinguished between an axis fault and a command fault.

## Inovance

| Abstraction | Mapping | Source |
|---|---|---|
| `AxEnable`, `AxResetExec`, `AxDone`, `AxErrorId` | Inovance motion/servo manual required - not available in the repository | No confirmed doc_id |

```st
(* Represents the application contract only. Native adapter not yet implemented. *)
VendorEnableRequest := AxEnable;
VendorResetRequest := AxResetExec;
```

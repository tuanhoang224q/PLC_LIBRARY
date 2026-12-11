# Adapter motion cho axis_move_absolute_handshake

The adapter calls vendor FBs/commands cyclically. The application layer communicates only through `AxMoveAbsExec` and abstract status signals. DINT coordinates use 0,01 mm. Convert them to actual axis units at the adapter boundary. For PLCopen, Done/Error/CommandAborted are held until the falling edge of Execute (`adac5d8d5f77` pp.19–20). Do not assign assumed special flags, pulse addresses, or drive parameters.

## PLCopen / CODESYS SoftMotion

| Abstraction | FB/pins |
|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable`, `Status` |
| `AxMoveAbsExec`, `AxDone`, `AxBusy` | `MC_MoveAbsolute.Execute`, `Done`, `Busy` |
| `AxError`, `AxErrorId`, `AxAborted` | `MC_MoveAbsolute.Error`, `ErrorID`, `CommandAborted` |
| `AxHomed`, `AxStandstill`, `AxActPos` | Axis states read by the adapter through status/position FBs |
| `AxTargetPos`, `AxVelocity` | `MC_MoveAbsolute.Position`, `Velocity` when moving in absolute mode |

```st
(* Adapter pseudo-ST, called every scan. Select the FB according to the sample type. *)
Power(Axis := AxisRef, Enable := AxEnable);
MC_MoveAbsoluteFB(Axis := AxisRef, Execute := AxMoveAbsExec);
AxDone := MC_MoveAbsoluteFB.Done;
AxBusy := MC_MoveAbsoluteFB.Busy;
AxAborted := MC_MoveAbsoluteFB.CommandAborted;
AxError := MC_MoveAbsoluteFB.Error;
```

For Home, connect `Position := 0.0` in the application coordinate system. For MoveAbsolute, connect `Position := DINT_TO_LREAL(AxTargetPos) / 100.0` and `Velocity := DINT_TO_LREAL(AxVelocity) / 100.0`; add acceleration/deceleration appropriate for the drive. `adac5d8d5f77` pp.29–30,35. CODESYS SM3_Basic 4.17 uses `AXIS_REF_SM3` and LREAL. MC_Power requires `bRegulatorOn`/`bDriveStart`. Refer to `S09_PLCOPEN_SOFTMOTION.md`. Library names/signatures must be checked during import.

## Mitsubishi FX3U/FX5

| Abstraction | Adapter command / response |
|---|---|
| `AxHomeExec` | FX3U `DSZR` (dog search) or `ZRN` homing; FX5 `DSZR`/`DDSZR` |
| `AxMoveAbsExec`, `AxTargetPos` | FX3U/FX5 `DRVA`, convert coordinates to native pulse count and frequency |
| `AxDone`, `AxBusy`, `AxError` | Adapter latches command status according to the CPU and positioning module documentation |
| `LimitPosOK`, `LimitNegOK` | Application interlock condition, while maintaining separate hardware protection |

```st
(* FX adapter pseudocode; control pulse-output commands according to CPU specifications. *)
IF AxMoveAbsExec AND NOT NativeActive THEN NativeStart := TRUE; END_IF;
IF NativeComplete THEN AxDone := TRUE; END_IF;
IF NOT AxMoveAbsExec THEN AxDone := FALSE; END_IF;
```

FX3U `42ccf0ec3a21` pp.550 (DSZR),556 (ZRN),562 (DRVA). FX5 `31932c6bc71b` pp.1018–1020 (DSZR),1057 (DRVA). Pulse-output instructions are triggered by rung conditions, unlike PLCopen Execute. Detailed positioning documentation and specifications for completion and pulse-output-active flags must be confirmed for the actual configuration. Do not assume M8xxx/SM or implicitly treat ENO as Done.

## Siemens S7-1200

| Abstraction | PTO technology object |
|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable`, `Status` |
| `AxMoveAbsExec` | `MC_MoveAbsolute.Execute` |
| `AxDone`, `AxBusy`, `AxAborted`, `AxError`, `AxErrorId` | `Done`, `Busy`, `CommandAborted`, `Error`, `ErrorID` |
| `AxTargetPos`, `AxVelocity` | `Position`, `Velocity` of `MC_MoveAbsolute` |

```scl
"MC_MoveAbsolute_DB"(Axis := AxisTO, Execute := AxMoveAbsExec,
    Done => AxDone, Busy => AxBusy,
    CommandAborted => AxAborted, Error => AxError);
```

For `MC_Home`, connect `Position` and `Mode`. For `MC_MoveAbsolute`, connect `Position`, `Velocity`, and `Direction` using suitable parameters. Source `2858fe1bb0a9` p.534 (Power), p.536 (Home), p.537 (MoveAbsolute). The adapter maintains the completion state according to Execute and selects the correctly configured TO.

## Veichi

| Abstraction | VC basic / VC5 EtherCAT |
|---|---|
| `AxHomeExec` | VC `ZRN`, VC5 `MC_Home` |
| `AxMoveAbsExec` | VC `DRVA`, VC5 `MC_MoveAbsolute` |
| `AxDone`, `AxError`, `AxAborted` | Adapter maps VC/VC5 states to a level-held handshake |

```st
(* Pseudo-ST - call the VC5 block every scan and hold the completion output. *)
VC5MoveOrHome(Execute := AxMoveAbsExec);
IF VC5MoveOrHome.Done THEN AxDone := TRUE; END_IF;
IF NOT AxMoveAbsExec THEN AxDone := FALSE; END_IF;
```

VC basic `8d9225e42bea` p.240 (ZRN),243 (DRVA); VC5 `55c9c3ae219d` p.47 (MC_Home), p.63 (MC_MoveAbsolute description). `ZRN`/`DRVA` use pulse-frequency parameters and pulse-output addresses that depend on the configuration. VC5 has a rising-edge Execute input. Check the specific drive documentation before mapping ErrorID.

## Inovance

| Abstraction | Connection method |
|---|---|
| `AxMoveAbsExec` and status signals | Inovance motion/servo manual required - not available in the repository |

```st
(* Keep the abstract axis interface until the exact manual is available. *)
NativeExecute := AxMoveAbsExec;
```

Do not confirm commands, pins, or flags for Inovance without source documentation.

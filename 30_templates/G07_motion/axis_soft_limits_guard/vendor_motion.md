# Motion adapter mapping — axis_soft_limits_guard

This table maps the **application layer** to an axis adapter. All feedback signals are sampled at the start of the scan. The vendor driver must retain Done/Error/CommandAborted until the corresponding Execute goes low, ensuring one scan with FALSE between rising edges. Each axis has a single owner for motion commands. Application DINT units of 0,01 mm and 0,01 mm/s are converted by the adapter to the axis engineering units. Select the pulse/revolution ratio, direction, acceleration, and deceleration according to the actual configuration after verifying the motor and drive manuals. Sample for learning/test bench use only.

## PLCopen / CODESYS SoftMotion

| Signal | PLCopen FB / pin | PDF source |
|---|---|---|
| `AxEnable` / `AxPowered` | `MC_Power.Enable` / `Status` | `adac5d8d5f77` tr.29 |
| `AxResetExec`, `AxHomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `adac5d8d5f77` tr.80, 30 |
| `AxMoveAbsExec`, `AxTargetPos` | `MC_MoveAbsolute.Execute`, `Position` | `adac5d8d5f77` tr.35 |
| `AxMoveRelExec`, `AxDistance` | `MC_MoveRelative.Execute`, `Distance` | `adac5d8d5f77` tr.37 |
| `AxVelExec`, `AxVelocity` | `MC_MoveVelocity.Execute`, `Velocity` | `adac5d8d5f77` tr.45 |
| `AxStopExec`, `AxHaltExec` | `MC_Stop.Execute`, `MC_Halt.Execute` | `adac5d8d5f77` tr.31, 33 |
| `AxDone`, `AxBusy`, `AxError`, `AxAborted` | feedback from the **FB that owns the command**, using `Done/Busy/Error/CommandAborted` | `adac5d8d5f77` pp.19–25 |
| `AxActPos`, `AxStandstill`, `AxHomed` | axis status feedback from the position/status read and homing layer | `adac5d8d5f77` p.13–17, 30 |

```st
(* Pseudo-ST at the adapter, illustrating Stop and MoveAbsolute only. *)
MC_Stop_1(Axis := AxisRef, Execute := AxStopExec, Deceleration := Decel);
MC_Abs_1(Axis := AxisRef, Execute := AxMoveAbsExec,
         Position := DINT_TO_LREAL(AxTargetPos) / 100.0,
         Velocity := DINT_TO_LREAL(AxVelocity) / 100.0);
(* Feedback MUX follows the FB that owns the command; Done remains set until Execute is FALSE. *)
```

PLCopen specifies that Execute is triggered on a rising edge, Stop enters the Stopping state and blocks other commands, and Halt can be overridden by a new motion command (`adac5d8d5f77` p.19–25, 31, 33). For **CODESYS SM3_Basic 4.17**, refer to `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`: `AXIS_REF_SM3`, LREAL position/speed parameters, `MC_Power` with `bRegulatorOn`/`bDriveStart`, `MC_Stop` remains in Stopping while Execute is TRUE, and the `MC_Halt` signature differs from the extended PLCopen pins. Do not copy the pseudo-ST directly into the IDE without checking the library declaration.

## Mitsubishi FX3U/FX5

| Application signal | Positioning command in adapter | PDF source |
|---|---|---|
| `AxHomeExec` | FX3U `DSZR` or `ZRN`; FX5 `DSZR/DDSZR` | `42ccf0ec3a21` p.550, 556; `31932c6bc71b` p.1018–1024 |
| `AxMoveAbsExec`, `AxTargetPos` | `DRVA` (FX3U FNC159, FX5 DRVA) | `42ccf0ec3a21` tr.562; `31932c6bc71b` tr.1057 |
| `AxMoveRelExec`, `AxDistance` | `DRVI` (FX3U FNC158, FX5 DRVI) | `42ccf0ec3a21` tr.560; `31932c6bc71b` tr.1049 |
| `AxVelExec` / jog | `PLSV` according to PTO configuration | `42ccf0ec3a21` p.558; `31932c6bc71b` p.1041 |
| `AxStopExec`, `AxHaltExec` | adapter logic for decelerating/stopping pulse output according to the selected CPU and hardware | Specific Positioning Control manual required |
| `AxDone`, `AxBusy`, `AxError` | completion, pulse-output and error feedback according to the configured command/CPU | `42ccf0ec3a21` p.558–562; verify against the Positioning Control manual |

```text
LD AxMoveAbsExec
DRVA TargetPulses SpeedPulses PulseOutput DirectionOutput
(* Mnemonic diagram is symbolic: TargetPulses must be calculated from 0,01 mm. *)
```

Positioning commands use level-triggered EN, and completion/error flags depend on the CPU. The required states must be finalized in the adapter, and EN must be lowered under a valid state. Do not arbitrarily assign M8xxx flags, PTO Y outputs, or pulses/mm. Use `M8029/M8329` only after verifying the correct CPU/command manual page. For FX5, refer to the FX5-version command and `20_structured/instructions/mitsubishi_fx5/fx5_pls.json` p.158–159. X/Y/M/D addresses in `program.ladder.json` simulate the application layer only.

## Siemens S7-1200

| Abstraction | PTO technology object | PDF source |
|---|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable` / `Status` | `2858fe1bb0a9` tr.534–535 |
| `AxResetExec`, `AxHomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `2858fe1bb0a9` tr.535–536 |
| `AxMoveAbsExec` / `AxTargetPos` | `MC_MoveAbsolute.Execute` / `Position` | `2858fe1bb0a9` tr.537 |
| `AxMoveRelExec` / `AxDistance` | `MC_MoveRelative.Execute` / `Distance` | `2858fe1bb0a9` tr.537 |
| `AxVelExec`, `AxVelocity` | `MC_MoveVelocity` / `Velocity` | `2858fe1bb0a9` tr.538 |
| `AxStopExec`, `AxHaltExec` | `MC_Halt` for controlled stopping, or TO-level stop according to configuration; check MC version limitations | `2858fe1bb0a9` p.536 |
| `AxDone/Busy/Error/Aborted` | output of the MC instance that owns the command | `2858fe1bb0a9` p.533–538 |

```scl
"MC_Abs_DB"(Axis := AxisTO, Execute := AxMoveAbsExec,
            Position := DINT_TO_REAL(AxTargetPos) / 100.0,
            Velocity := DINT_TO_REAL(AxVelocity) / 100.0);
(* Add the parameters required by the project TO/MC version. *)
```

S7-1200 uses a technology DB and PTO (`2858fe1bb0a9` p.533). S7-1200 `MC_Halt` is not automatically equivalent to PLCopen MC_Stop with axis locking. The adapter must apply StopLocked at the application layer and check the library-version semantics and PTO limitations. Do not infer command pins from S7-1500 documentation.

## Veichi

| Abstraction | VC basic / VC5 EtherCAT | PDF source |
|---|---|---|
| `AxHomeExec` | VC `ZRN`; VC5 `MC_Home` | `8d9225e42bea` tr.240; `55c9c3ae219d` tr.47–48 |
| `AxMoveAbsExec`, `AxTargetPos` | VC `DRVA`; VC5 `MC_MoveAbsolute` | `8d9225e42bea` tr.243; `55c9c3ae219d` tr.92–93 |
| `AxMoveRelExec`, `AxDistance` | VC `DRVI`; VC5 `MC_MoveRelative` | `8d9225e42bea` tr.242; `55c9c3ae219d` tr.95–96 |
| `AxVelExec`, jog | VC `PLSV`; VC5 `MC_MoveVelocity` | `8d9225e42bea` tr.241; `55c9c3ae219d` tr.53 |
| `AxStopExec`, `AxHaltExec` | VC basic driver stops pulse output; VC5 `MC_Stop`, `MC_Halt` | `55c9c3ae219d` p.50–51, 106–108 |
| `AxDone/Busy/Error/Aborted` | VC5 FB outputs; VC basic adapter normalizes the flags | `55c9c3ae219d` p.50, 63, 106 |

```st
(* VC5 pseudo-ST: call the block for the declared EtherCAT axis. *)
VC5_Stop(Axis := AxisNumber, Execute := AxStopExec, Deceleration := Decel);
VC5_Halt(Axis := AxisNumber, Execute := AxHaltExec, Deceleration := Decel);
```

VC basic and VC5 use different input types. VC5 has an Axis of type WORD and an Aborted output. Do not apply the VC5 block directly to a VC basic PLC (`55c9c3ae219d` p.50, 106). The adapter converts level-triggered EN commands and completion/error states into a unified handshake. Recheck the actual library signature.

## Inovance

| Signal | Vendor | Source |
|---|---|---|
| `AxEnable`, `AxStopExec`, `AxHaltExec`, `AxMoveAbsExec`, `AxDone`, `AxError` | **manual required – not available in repository** | no doc_id/page available for confirmation |

```st
(* Simulation placeholder, Inovance pins/commands not mapped yet. *)
NativeStopRequest := AxStopExec;
NativeMoveRequest := AxMoveAbsExec AND NOT NativeStopRequest;
```

The Inovance adapter must be written after obtaining the motion/servo manual for the correct CPU and drive, then checking completion/error and stop semantics, pulse counts, and mechanical units.

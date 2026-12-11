# X/Z axis mapping for two_axis_pick_place

Each row applies separately to X and Z. The independent adapter calls the actual motion FB/function and normalizes the result to `AxX*`/`AxZ*`. Application coordinates are DINT in 0,01 mm. Convert them to axis-system units according tothe technical configuration of each PLC/drive. Execute commands are level-held according to the terminal handshake in the README. Native pulse-output commandsmust be edge-detected by the adapter, which manages Busy/Done separately.

## PLCopen / CODESYS SoftMotion

| Abstract interface | Expected FB/connector | Source |
|---|---|---|
| `Ax*Enable` → `Ax*Powered` | `MC_Power.Enable` → `Status` | `adac5d8d5f77` tr.29 |
| `Ax*MoveAbsExec`, `Ax*TargetPos` | `MC_MoveAbsolute.Execute`, `Position` | `adac5d8d5f77` tr.35 |
| `Ax*StopExec` | `MC_Stop.Execute` | `adac5d8d5f77` tr.31 |
| `Ax*ResetExec`, `Ax*HomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `adac5d8d5f77` tr.80,30 |
| `Ax*Done`, `Ax*Busy`, `Ax*Error`, `Ax*Aborted`, `Ax*ErrorId` | `Done`, `Busy`, `Error`, `CommandAborted`, `ErrorID` of the current command | `adac5d8d5f77` pp.19–25,35 |
| `Ax*Homed`, `Ax*Standstill`, `Ax*ActPos` | axis status and position via read/status adapter | `adac5d8d5f77` pp.13–17,73–79 |

```st
(* Single-axis illustration; AxisX is AXIS_REF, Velocity/Acceleration are configured. *)
PowerX(Axis := AxisX, Enable := AxXEnable);
MoveX(Axis := AxisX, Execute := AxXMoveAbsExec,
      Position := DINT_TO_REAL(AxXTargetPos) / 100.0,
      Velocity := VelX, Acceleration := AccX, Deceleration := DecX);
StopX(Axis := AxisX, Execute := AxXStopExec, Deceleration := DecX);
AxXDone := MoveX.Done;
AxXAborted := MoveX.CommandAborted;
```

PLCopen Execute detects a rising edge. Done/Aborted/Error retain the result according to the FB rules while Execute remains TRUE (`adac5d8d5f77` pp.19–25). CODESYS SM3_Basic 4.17 provides `AXIS_REF_SM3`, Position, and LREAL motion parameters. `MC_Power` also has `bRegulatorOn` and `bDriveStart`, while `MC_Stop` constrains the Stopping state. Check the target declarations against `S09_PLCOPEN_SOFTMOTION.md` and the actual library before conversion. `Ax*Homed` must use a reliable status after actual homing.

## Mitsubishi FX3U/FX5

| Interface | Native command/connector | Source |
|---|---|---|
| External homing `Ax*HomeExec` | FX3U `DSZR`/`ZRN`; verify the homing instruction variant for the FX5 CPU | `42ccf0ec3a21`pp.550,556; for FX5, see the positioning section `31932c6bc71b` pp.1018–1019 |
| `Ax*MoveAbsExec`, `Ax*TargetPos` | `DRVA` using the converted pulsetarget; FX5 has a `DRVA` variant | `42ccf0ec3a21` p.562; `31932c6bc71b` p.1057 |
| Spare MoveRel/velocity | `DRVI`/`PLSV` | `42ccf0ec3a21` pp.558,560; `31932c6bc71b` p.1049 |
| `Ax*Done/Busy/Error/Aborted` | adapter manages native status after the command, especially pulse completion and commandcancellation | `42ccf0ec3a21` pp.560–563; `31932c6bc71b` pp.1049–1064 |
| `Ax*Enable/StopExec/Powered` | drive enable/stop logic via hardware/driveraccording to the model | the manual for the exact positioning/servo device is required |

```text
(* Pseudo-LAD adapter for each axis, illustrating the flow only *)
R_TRIG(AxXMoveAbsExec) AND Ready AND NOT NativeBusy
    -> issue a DRVA(TargetPulse, VelocityPulse) request
NativeFinished AND NOT NativeFault -> hold AxXDone until Execute is low
AxXStopExec -> cancel the pulse output request and wait for native motion to stop
```

FX positioning instructions operate according to rung activation conditions and CPU status flags; the adapter must capture completion as a Done level tied to Execute. Do not use the same `M8xxx` bit unchanged for every CPU. The FX3U/FX5 instruction pages describe instruction usage, but the completion/pulse output flags, PTO outputs and stop method must be checked against the specific CPU/firmware before deployment. `M8029/M8329` are only flag names to verify in the manual for the selected instruction; no logic has been assigned to them in the application code.

## Siemens S7-1200

| Interface | Technology object PTO | Source |
|---|---|---|
| `Ax*Enable`/`Ax*Powered` | `MC_Power.Enable`/`Status` | `2858fe1bb0a9` tr.534–535 |
| `Ax*HomeExec`/`Ax*Homed` | `MC_Home.Execute`, reference confirmation | `2858fe1bb0a9` p.536 |
| `Ax*MoveAbsExec`, target | `MC_MoveAbsolute.Execute`, `Position`, `Velocity` | `2858fe1bb0a9` tr.537 |
| `Ax*StopExec` | `MC_Halt.Execute` or Stop handling according to the technology object version | `2858fe1bb0a9` p.536 |
| `Ax*ResetExec` | `MC_Reset.Execute` | `2858fe1bb0a9` tr.535 |
| Done/Busy/Error/Aborted/ErrorId | instance DB status pins of `MC_MoveAbsolute` | `2858fe1bb0a9` p.537 |

```scl
// Pseudo-SCL: each TO uses separate instance DBs for X and Z.
"MoveX_DB"(Axis := "AxisX", Execute := AxXMoveAbsExec,
  Position := DINT_TO_REAL(AxXTargetPos) / 100.0,
  Velocity := VelX, Direction := DirectionX,
  Done => AxXDone, Busy => AxXBusy,
  CommandAborted => AxXAborted, Error => AxXError);
```

The S7-1200 documentation states that `MC_MoveAbsolute` requires the axis to be enabled and homed (`2858fe1bb0a9` p.537). Verify the specific PTO/TO, Stop release, Direction mode and scaling before building. Each instance must be called continuously to maintain the handshake.

## Veichi

| Interface | VC basic / VC5 EtherCAT | Source |
|---|---|---|
| `Ax*HomeExec` | VC `ZRN`, VC5 `MC_Home` | `8d9225e42bea` tr.240; `55c9c3ae219d` tr.47–48 |
| `Ax*MoveAbsExec`, target | VC `DRVA`, VC5 `MC_MoveAbsolute` | `8d9225e42bea` tr.243; `55c9c3ae219d` tr.62–63 |
| `Ax*MoveRelExec`/`Ax*VelExec` | VC `DRVI`/`PLSV`; corresponding VC5 MC motion | `8d9225e42bea` pp.241–242; `55c9c3ae219d` pp.52–53 |
| `Ax*Enable`, `Ax*StopExec`, results | VC5 `MC_Power`, `MC_Stop`, terminal outputs | `55c9c3ae219d` pp.43–44,50–51,62–63 |

```st
(* Pseudo-ST in the VC5 adapter; native axes are configured separately. *)
MC_MoveAbsolute_X(Execute := AxXMoveAbsExec,
                  Position := DINT_TO_REAL(AxXTargetPos) / 100.0);
AxXDone := MC_MoveAbsolute_X.Done;
AxXError := MC_MoveAbsolute_X.Error;
```

VC basic outputs pulses via the Y operand and reports instruction-specific status; the adapter must normalize these to terminal status levels. VC5 uses Axis and a rising-edge Execute; verify the FB signature against the firmware and the machine unit conversion before use (`55c9c3ae219d` pp.43,47,62–63).

## Inovance

| Interface | Mapping | Source |
|---|---|---|
| `Ax*Enable`, `Ax*MoveAbsExec`, `Ax*StopExec`, `Ax*Done/Busy/Error` | axis/drive adapter for the specific PLC and servo | **Inovance motion/servo manual required – not yet in the repository** |

```st
(* Pseudo-ST pending the vendor manual: *)
IF AxXMoveAbsExec AND NativeAxisReady THEN
    RequestAbsoluteX := TRUE;
END_IF;
(* Map Done/Error/Aborted only after verifying the native FB/instruction. *)
```

Do not guess SM/M flag numbers, pulse pins, servo parameters or Inovance opcodes.

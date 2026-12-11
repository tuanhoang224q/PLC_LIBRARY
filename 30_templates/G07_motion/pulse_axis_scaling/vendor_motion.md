# Pulse-axis adapter — pulse_axis_scaling

The application calculates `TargetPulses`, `PulseHz`, `ActMm` and holds `PulseExec` until a terminal state. Native pulse output, counter, homing, limit, and status handling belong to the adapter. The following sections are illustrative pseudo-ST/SCL showing the interface boundary. Check the manual for the exact CPU/drive before implementation.

## PLCopen / CODESYS SoftMotion

| Application signal | FB / pin | Source |
|---|---|---|
| `AxEnable` | `MC_Power.Enable`; SoftMotion requires `bRegulatorOn`, `bDriveStart` | `adac5d8d5f77` p.29; `S09_PLCOPEN_SOFTMOTION.md` |
| `PulseExec`, `TargetPulses`, `PulseHz` | `MC_MoveAbsolute.Execute`, `Position`, `Velocity` after conversion to engineering units | `adac5d8d5f77` p.19–21,35 |
| `PulseDone`, `PulseBusy`, `PulseError`, `PulseAborted` | `Done`, `Busy`, `Error`, `CommandAborted` | `adac5d8d5f77` tr.20–21,35 |
| `AxHomed`, `AxStandstill`, `AxError` | axis status, `MC_Home`, `MC_ReadStatus`, `MC_ReadAxisError` | `adac5d8d5f77` p.30,73–79 |

```st
(* Pseudo-ST: call the FB once per scan; convert pulses to engineering units. *)
MoveAbs(Axis:=AxisRef, Execute:=PulseExec,
        Position:=PulseToAxisUnit(TargetPulses),
        Velocity:=HzToAxisVelocity(PulseHz));
PulseDone := MoveAbs.Done;
PulseError := MoveAbs.Error;
PulseAborted := MoveAbs.CommandAborted;
```

PLCopen samples parameters on the rising edge of Execute, and terminal states are held while Execute remains TRUE. SoftMotion SM3_Basic 4.17 uses `AXIS_REF_SM3` and `LREAL` position/velocity. Check the version-specific declarations, bus task mode, `MC_Power`, and `SMC_ERROR` against `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`. This sample does not output pulses when connected to an interpolated axis object because PLCopen handles scaling through the axis configuration.

## Mitsubishi FX3U/FX5

| Application signal | Native command/operands | Source |
|---|---|---|
| `PulseExec` | FX3U `DRVA S1 S2 D1 D2` (FNC159), S1 target pulses, S2 Hz, D1 pulse output, D2 direction | `42ccf0ec3a21` p.562–563 |
| `TargetPulses`, `PulseHz` | `DRVA.S1`, `DRVA.S2`; FX3U 32-bit address range ±999999 pulses, 10..100000 Hz for transistor outputs or 200000 via high-speed adapter | `42ccf0ec3a21` pp.562 |
| Relative move / velocity | `DRVI` S1 relative pulses, S2 Hz; `PLSV` S1 signed frequency | `42ccf0ec3a21` pp.558,560–561 |
| Homing | `ZRN` zero return or `DSZR` when dog search is required | `42ccf0ec3a21` pp.550,556 |
| FX5 | `DRVI(EN,s1,s2,d1,d2)`, `DRVA(EN,s1,s2,d1,d2)` | `31932c6bc71b` tr.1049,1057 |
| `PulseDone`, `PulseBusy`, `PulseError` | The adapter must capture the completed / outputting / error states per channel and CPU version | The Positioning Control Edition and flag table for the specific CPU must be checked |

```st
(* FX5 pseudo-ST, the adapter only issues a one-shot request edge. *)
IF PulseExec AND NOT PrevPulseExec THEN NativeRequest := TRUE; END_IF;
(* NativeRequest controls DRVA(EN,s1,s2,d1,d2) according to the configured channel. *)
PulseDone := NativeCompletedLatched;
PrevPulseExec := PulseExec;
IF NOT PulseExec THEN NativeCompletedLatched := FALSE; END_IF;
```

`DRVA`/`DRVI` are native pulse-output instructions with rung enable conditions and separate completion flags, so an adapter is required to create a PLCopen-equivalent level-held terminal status. Pages 562–563 do not confirm the flag names M8029/M8329 or the Busy bit for each channel, so **do not assign flag numbers**. The operand format, frequency range, and functions are shown on the referenced pages. Theactual Y outputs depend on the CPU type, buffer, and pulse/dir configuration. Do not modify the DRVA rung while pulses are being output (`42ccf0ec3a21` p.563).

## Siemens S7-1200

| Signal | PTO / MC technology object | Source |
|---|---|---|
| `PulseExec` and target | `MC_MoveAbsolute.Execute`, `Position`, `Velocity`, `Axis` | `2858fe1bb0a9` pp.533,537 |
| `PulseDone`/`PulseBusy`/`PulseError`/`PulseAborted` | `Done`/`Busy`/`Error`/`CommandAborted` | `2858fe1bb0a9` tr.537 |
| Axis enable / homing / cancel | `MC_Power`, `MC_Home`, `MC_Halt` and technology object status | `2858fe1bb0a9` pp.534–537 |

```scl
"MC_MoveAbsolute_DB"(Axis:=AxisTO, Execute:=PulseExec,
  Position:=AxisUnitsFromPulses(TargetPulses),
  Velocity:=AxisUnitsPerSecond(PulseHz), Direction:=0,
  Done=>PulseDone, Busy=>PulseBusy,
  CommandAborted=>PulseAborted, Error=>PulseError);
```

S7-1200 configures the positioning axis/PTO in TIA Portal (`2858fe1bb0a9` pp.531–533). The Direction selection and technology object units must be confirmed for the firmware version. The manual on p.533 notes ENO differences between versions, so the adapter uses Done/Error as terminal status instead of ENO.

## Veichi

| Signal | VC basic / VC5 EtherCAT | Source |
|---|---|---|
| `PulseExec`, `TargetPulses`, `PulseHz` | VC basic `DRVA S1 S2 D1 D2`; relative move `DRVI` | `8d9225e42bea` pp.242–243 |
| Velocity run / homing | VC basic `PLSV S D1 D2`, `ZRN S1 S2 S3 D` | `8d9225e42bea` pp.240–241 |
| VC5axis | `MC_MoveAbsolute`/`MC_Home`/`MC_Power` per EtherCAT axis | `55c9c3ae219d` pp.43–48,63 (verify terminals during integration) |
| Done/Busy/Error | The adapter reads channel/drive feedback and normalizes the level-held terminal status | The exact model manual and status definitions are required |

```st
(* VC basic pseudo-LAD: rung with the NativePulseRequest condition. *)
IF PulseExec AND NOT LastPulseExec THEN NativePulseRequest := TRUE; END_IF;
(* DRVA(TargetPulses, PulseHz, PulseChannel, DirectionChannel) *)
IF NativeComplete THEN PulseDoneHeld := TRUE; END_IF;
IF NOT PulseExec THEN PulseDoneHeld := FALSE; END_IF;
LastPulseExec := PulseExec;
```

VC basic describes S1 as the absolute pulse address, S2 as frequency inHz, D1 as pulses, and D2 as direction (`8d9225e42bea` p.243). Completion flag reading, frequency limits, and motion expansion methods must follow the manual forthe exact VC model. No special addresses have been assigned.

## Inovance

| Signal | Mapping |
|---|---|
| `PulseExec`, `TargetPulses`, `PulseHz`, `PulseDone`,`PulseBusy`, `PulseError` | Inovance motion/servo manual required - not available in the repository |
| Homing / feedback / stop | Manual required - not available in the repository |

```st
(* Pseudo-ST: implement after confirming the motion API.*)
IF PulseExec AND AdapterReady THEN QueueVerifiedMotionCommand := TRUE; END_IF;
```

The adapter must hold the terminal status until `PulseExec=FALSE`, accept only one command on each Execute edge, and must not automatically retryafter an error response. The integrator must cross-check all pulse channel parameters, units, and hardware flags against the manual.

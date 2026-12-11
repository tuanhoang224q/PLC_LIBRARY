# Adapter motion – axis_jog_manual

The examples are adapter-integration pseudocode. Stopping on button release and the ramp are handled by the drive/technology object. DINT conversion from 0.01 mm/s to native units must be based on the mechanics and configuration. Do not copy it directly into Hz or pulse/s.

## PLCopen / CODESYS SoftMotion

| Abstraction | FB/connector | Source |
|---|---|---|
| `AxPowered` | `MC_Power.Status` | `adac5d8d5f77` tr.29 |
| `AxJogFwd`, `AxJogRev` | custom held-button jog adapter, or `MC_MoveVelocity` with stop/halt control on release | `adac5d8d5f77` pp.31,33,45 |
| `AxError`, `AxAborted` | Error/CommandAborted of the active FB | `adac5d8d5f77` pp.19–21 |
| `AxActPos`, `AxHomed` | axis status/position readback and homing according to the drive | `adac5d8d5f77` pp.30,73–79 |

```st
(* Pseudo-ST in the adapter. A state machine must manage the Execute edge. *)
IF AxJogFwd OR AxJogRev THEN
    RequestedVelocity := DINT_TO_LREAL(AxVelocity) * 0.01;
    RequestedDirectionPositive := AxJogFwd;
ELSE
    RequestControlledHalt := TRUE;
END_IF;
```

PLCopen Part 1 has no `MC_Jog` in the FB comparison table. `MC_MoveVelocity.Execute` is edge-triggered, and `InVelocity` is not Done, so the adapter must track the transaction and issue `MC_Halt` or an appropriate stop command on release, wait for the response, then lower Execute for at least one scan (`adac5d8d5f77` pp.19–25,33,45). CODESYS SM3_Basic 4.17 uses `AXIS_REF_SM3`, `LREAL`, and a different interface. Check `S09_PLCOPEN_SOFTMOTION.md` before selecting the actual jog FB.

## Mitsubishi FX3U/FX5

| Abstraction | Command/connector | Source |
|---|---|---|
| `AxJogFwd`, `AxJogRev`, `AxVelocity` | `PLSV` signed pulse frequency after mechanical conversion | FX3U `42ccf0ec3a21` p.558; FX5 `31932c6bc71b` pp.1041–1048 |
| `AxHomed`, `AxActPos` | adapter-managed homing via `DSZR`/`ZRN`, position counter | `42ccf0ec3a21` pp.550,556 |
| `LimitPosOK`, `LimitNegOK` | application limit input image, direction inhibit | sample internal logic |
| Commanded position | `DRVI`/`DRVA` outside jog | `42ccf0ec3a21` pp.560,562; FX5 `31932c6bc71b` pp.1049–1064 |

```st
(* Pseudo-ST in the adapter. Limit frequency and acceleration according to the target. *)
IF AxJogFwd THEN PulseFrequencyRequest := SpeedToPulseHz(AxVelocity);
ELSIF AxJogRev THEN PulseFrequencyRequest := -SpeedToPulseHz(AxVelocity);
ELSE PulseFrequencyRequest := 0;
END_IF;
```

`PLSV` is a variable-frequency pulse command. Run/completion status must be normalized in the adapter. Do not assign `M8029`, `M8329`, or pulse-output bits because the Basic/Applied pages reviewed so far are insufficient to select the correct ones for the CPU/channel. See the Positioning Control Edition and hardware manual. FX3U/FX5 addresses must not be shared without verification.

## Siemens S7-1200

| Abstraction | PTO technology object | Source |
|---|---|---|
| `AxJogFwd`/`AxJogRev` | `MC_MoveJog.JogForward` / `JogBackward` | `2858fe1bb0a9` tr.538 |
| `AxVelocity` | `MC_MoveJog.Velocity` converted to TO units | `2858fe1bb0a9` p.538 |
| `AxPowered` | `MC_Power.Status` | `2858fe1bb0a9` tr.534–535 |
| `AxError` | `MC_MoveJog.Error`/`ErrorID` and axis status | `2858fe1bb0a9` p.538 |

```scl
"MC_MoveJog_DB"(Axis := AxisTO, JogForward := AxJogFwd,
                JogBackward := AxJogRev, Velocity := NativeJogVelocity,
                PositionControlled := ConfigPositionControlled);
```

`MC_MoveJog` uses two button levels and provides `Busy`, `InVelocity`, `CommandAborted`, `Error`, `ErrorID`, `ErrorInfo`. Confirmed by source p.538. PTO conditions, ramp, and units are configured in the TO.

## Veichi

| Abstraction | VC basic / VC5 EtherCAT | Source |
|---|---|---|
| `AxJogFwd`, `AxJogRev` | VC basic `PLSV` signed frequency | `8d9225e42bea` p.241 |
| Two jog buttons | VC5 `MC_Jog` | `55c9c3ae219d` p.56 |
| `AxHomed`, position | VC basic `ZRN`, `DRVA`, `DRVI` | `8d9225e42bea` pp.240,242–243 |
| `AxPowered` | VC5 `MC_Power.Status` | `55c9c3ae219d` tr.43–44 |

```st
(* Pseudo-ST at the VC adapter boundary *)
VCJogPositive := AxJogFwd;
VCJogNegative := AxJogRev;
VCJogNativeSpeed := ConvertSpeed(AxVelocity);
```

VC basic `PLSV` describes changing speed while outputting pulses. p.241 warns that no ramp is provided by default at start/stop. VC5 `MC_Jog` is a dedicated block whose pin details must be verified for the exact version. Do not infer them from PLCopen Part 1.

## Inovance

| Abstraction | Mapping | Source |
|---|---|---|
| `AxJogFwd`, `AxJogRev`, `AxVelocity` | Inovance motion/servo manual required - not available in the repository | No doc_id available |

```st
(* Contract placeholder. No verified native command is available yet. *)
NativeJogRequest := AxJogFwd OR AxJogRev;
```

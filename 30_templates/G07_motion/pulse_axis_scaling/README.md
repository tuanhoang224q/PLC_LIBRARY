# pulse_axis_scaling - phase 6.7 - S40 flow D - analog_v1 - software_checked

## Use cases

Stepper/servo pulse-dir axis test bench, lead screw or positioning conveyor. Convert position and velocity in **0,01 mm** units to pulses and Hz, and convert the feedback pulse count back for display. The application layer requires absolute positioning after homing. The abstract driver performs the actual pulse operation. Do not use directly to operate a real machine.

## Variables and FX3U mapping

Addresses are application signal images only, not physical pulse-output pins. BOOL inputs `X` and outputs `Y`, internal `M` states, and DINT `D` values use **two consecutive D registers**, starting with the low word; TON `T0`. The complete actual mapping is in `program.ladder.json` under `bindings.mitsubishi_fx3u`.

| Group | Variable | Description |
|---|---|---|
| Command | `Start`, `ResetPB`, `Enable`, `StopOK` | Start is edge-triggered; reset the alarm when safe; StopOK is TRUE when conditions are satisfied |
| Axis status | `AxHomed`, `AxStandstill`, `AxError` | Adapter updates at the start of each scan |
| Pulse status | `PulseDone`, `PulseBusy`, `PulseError`, `PulseAborted` | Driver responds according to the contract below |
| Travel limits | `LimitPosOK`, `LimitNegOK` | TRUE when movement in that direction is permitted |
| Configuration | `PulsesPerRev`, `LeadMm` | Pulses/revolution and 0,01 mm/revolution, positive DINT |
| Position setpoint | `TargetMm`, `VelMmS` | 0,01 mm; 0,01 mm/s |
| Limits | `SoftMin`, `SoftMax`, `MaxPulseHz` | 0,01 mm and Hz |
| Feedback | `AxActPulses` | Signed pulse count, DINT |
| Results | `TargetPulses`, `PulseHz`, `ActMm` | Target pulse count, output frequency, and displayed 0,01 mm |
| Control | `AxEnable`, `PulseExec` | Enable level and level-held Execute |
| Status flags | `ConfigFault`, `Alarm`, `MoveDone` | Invalid configuration, latched fault, command completed |
| Internal | `StartEdge`, `PrevStart`, `ConfigOK`, `CalcOK`, `Healthy`, `Active`, `EndMove`, `DirectionOK`, `NewMove`; `ClampedMm`, `MulTarget`, `CalcPulses`, `MulVel`, `CalcHz`, `MulAct`, `CalcMm`; `MoveTimer` | Edge detection, fault blocking, safe intermediate calculations, and watchdog |

Example `PulsesPerRev=2000`, `LeadMm=500` corresponds to 2000 pulses/revolution and a 5 mm/revolution lead screw. `TargetMm=1000` → 4000 pulses; `VelMmS=500` → 2000 Hz, clamped to `MaxPulseHz`. `AxActPulses=2000` → `ActMm=500` (5 mm). DINT division truncates toward 0. The maximum quantization error is less than one result unit (0,01 mm or one pulse) per division. Status comes from a digital adapter, with no raw analog module range.

## Abstract axis interface and handshake contract

`AxEnable` is the level equivalent of the axis-enable request. `PulseExec` is the level request for absolute DRVA, with `TargetPulses` and `PulseHz` latched at start. The adapter detects the rising edge of `PulseExec` and converts it into a single native command. It holds `PulseDone`/`PulseError`/`PulseAborted` TRUE while Execute remains TRUE (according to PLCopen terminal-state semantics), updates `PulseBusy` during execution, and clears terminal flags after Execute becomes FALSE. The application lowers `PulseExec` on receiving a terminal state and requires at least one low scan before the next valid Start edge. `MoveDone` remains latched until a new command. Do not replay after an alarm until ResetPB and a new Start edge. Do not change configuration, limits, or target during an active transaction.

## Logic theo rung

`StartEdge` detects the edge. `ConfigOK` checks mechanical limits and intermediate limits to prevent DINT multiplication overflow. DIV has EN `ConfigOK`, so the divisor is not 0. `ClampedMm=LIMIT(SoftMin,TargetMm,SoftMax)`. `CalcPulses=TRUNC(ClampedMm×PulsesPerRev/LeadMm)`; `CalcHz=TRUNC(VelMmS×PulsesPerRev/LeadMm)`, then `PulseHz=LIMIT(10,CalcHz,MaxPulseHz)`. `ActMm=TRUNC(AxActPulses×LeadMm/PulsesPerRev)`. `CalcOK` checks the ±999999 pulse range before acceptance. `NewMove` is TRUE only for a new Start when the axis is stationary, fault-free, homed, and travel in the requested direction is permitted. `Active` holds Execute until Done/Error/Aborted/Stop or timeout. `MoveTimer` latches `Alarm` after 5000 ms if the command times out.

## Safety, assumptions and limitations

Conservative sample limits to demonstrate **no DINT product overflow**: `1≤PulsesPerRev≤10000`, `1≤LeadMm≤1000`, `−100000≤TargetMm≤100000`, `1≤VelMmS≤100000`, `10≤MaxPulseHz≤100000`, `−100000≤SoftMin≤SoftMax≤100000`, `|AxActPulses|≤1000000`. The maximum absolute product is no greater than 1.000.000.000, below DINT max 2.147.483.647. The target pulse value must also be within [−999999,+999999] for FX3U 32-bit DRVA according to `42ccf0ec3a21` p.562. `ConfigFault` is set on a violation and blocks command output. Soft position clamping occurs before pulse conversion. If not homed, `Enable=FALSE`, `StopOK=FALSE`, `AxError`, `PulseError`, `PulseAborted`, `Alarm`, or travel in the commanded direction is not OK, `PulseExec=FALSE` at the end of the scan. Reset is allowed only when stationary, not Busy, with no command and no remaining fault. A new Start is required after a fault. Homing and independent Stop mechanisms are handled by the adapter/upper-level application.

Low speed is clamped to a minimum of 10 Hz for the FX3U DRVA example. The Hz clamp must be adjusted for the actual CPU, transistor output, high-speed adapter, acceleration/deceleration, and drive model. Emergency stop/STO/hard limits are independent hardware functions. Do not infer any actual Y pin, M8xxx flag, or servo parameter from the application mapping.

## Vendor-specific mapping

See `vendor_motion.md` for PLCopen/CODESYS SoftMotion, Mitsubishi FX3U/FX5, Siemens S7-1200 PTO technology object, Veichi VC basic/VC5, and Inovance. Sources verified in the repository include `adac5d8d5f77` p.19–21,35; `42ccf0ec3a21` p.556,558,560–563; `31932c6bc71b` p.1049,1057; `2858fe1bb0a9` p.531,533–534,537; `8d9225e42bea` p.240–243.

## Files and regeneration

`program.ladder.json` is the source of truth; `testcases.json` defines the test cases. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using `python tools/ladder_ir.py export 30_templates/G07_motion/pulse_axis_scaling/program.ladder.json --out 30_templates/G07_motion/pulse_axis_scaling`. Do not edit them manually. `vendor_motion.md` is the manually written integration table.

## Testing

`python tools/ladder_ir.py validate 30_templates/G07_motion/pulse_axis_scaling/program.ladder.json`; `python tools/evaluate_templates.py --group G07_motion --only pulse_axis_scaling --no-report`; XSD validation uses `tools/evaluate_ladder_xml.ps1`. The test suite contains **16 cases and 16 invariants**, run on ST and FX3U IL with a simulated 100 ms scan. The `AxEnable` invariant requires `Enable`, `StopOK`, no `AxError`, no `Alarm`, and no `ConfigFault` at the end of every scan. Adapter fault, command cancellation, and watchdog cases verify that outputs are cut off in the scan that latches the alarm. Removing each interlock contact in tests detected **6/9 mutations, with 3/9 logically equivalent** because the rung terminates or command acceptance is blocked earlier. The sample is `software_checked` and has not been run in an IDE or on hardware.

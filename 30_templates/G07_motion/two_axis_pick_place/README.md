# two_axis_pick_place - phase 6.7 - S40 flow E - analog_v1 - software_checked

## Use cases

A pick-and-place demo rig with X horizontal and Z vertical axes, and a pneumatic gripper `GripCmd` receiving `GripClosed`/`GripOpen`. One cycle consists of ZSafe → XPick → ZPick → grip → ZSafe → XPlace → ZPlace → release → ZSafe → XHome. Each stepadvances only after adapter/sensor confirmation. The program is an application layer using Ladder-IR `analog_v1` 1.1. It does not generate PTO pulses or call motion FBs directly.

## Variables and FX3U mapping

`program.ladder.json` contains the complete `bindings.mitsubishi_fx3u` table for 123 variables. `X` is the input image, `Y` is the output image from the adapter, `M` is the application flag, `D` stores INT in 1 word and DINT in 2 consecutive words, and `T0`–`T9` are watchdogs. This is a simulated mapping, not the physical terminals of the axis driver.

| Group | Signal | Type and unit |
|---|---|---|
| Control | `Enable`, `StopOK`, `StartPB`, `ResetPB` | BOOL, input |
| Axis status | `AxXPowered`, `AxZPowered`, `AxXHomed`, `AxZHomed`, `AxXStandstill`, `AxZStandstill`, `AxXBusy`, `AxZBusy`, `AxXDone`, `AxZDone`, `AxXError`, `AxZError`, `AxXAborted`, `AxZAborted` | BOOL, input |
| Error code | `AxXErrorId`, `AxZErrorId` | INT, input, adapter code |
| Position | `AxXActPos`, `AxZActPos`, `XPick`, `XPlace`, `XHome`, `ZSafe`, `ZPick`, `ZPlace`, `SoftXMin/Max`, `SoftZMin/Max`, `ZTolerance` | DINT, 0,01 mm |
| Travel limits | `LimitXPosOK`, `LimitXNegOK`, `LimitZPosOK`, `LimitZNegOK` | BOOL, TRUE when not reached |
| Gripper | `GripCmd` (output), `GripClosed`, `GripOpen` (input) | BOOL |
| Axis commands | `AxXEnable`, `AxZEnable`, `AxXMoveAbsExec`, `AxZMoveAbsExec`, `AxXStopExec`, `AxZStopExec` | BOOL output |
| Spare terminals | `AxX/ZResetExec`, `AxX/ZHomeExec`, `AxX/ZMoveRelExec`, `AxX/ZVelExec`, `AxX/ZHaltExec`, `AxX/ZJogFwd`, `AxX/ZJogRev` | BOOL output, defaults to FALSE in the template |
| Command parameters | `AxXTargetPos`, `AxZTargetPos`, `AxX/ZDistance`, `AxX/ZVelocity` | DINT output, 0,01 mm or 0,01 mm/s; only TargetPos has a command value |
| Sequence | `Idle`, `S1`–`S10`, `Go1`–`Go10`, `Gap`, `Transition`, `Alarm`, `CycleDone`, `Running` | BOOL; internal except for the three output status signals |

Raw analog is not used. Digital inputs are normalized coordinate images from the adapter. FX3U addresses are assigned by the generator in variable order. D7000–D7999/M7000–M7679 are not used.

## Abstract axis interface and handshake contract

The adapter updates all statuses at the **start of each scan**. `AxX/ZEnable` is a level corresponding to `MC_Power.Enable`. `AxX/ZMoveAbsExec` remains TRUE from command issuance until the adapter returns `Done`, `Error`, or `Aborted`, then goes low. The actual motion FB detects only the **rising edge of Execute**. While Execute remains TRUE, the adapter keeps `Done/Error/Aborted` TRUE after completion. When Execute goes FALSE, the adapter clears the terminal status andaccepts a new command edge only after at least one low scan. `Gap` and `Transition` create a scan without Execute between steps, including when changing axes.The adapter must associate the status with the correct active command and call the FBs every scan.

To read each axis's `Done`, the adapter exposes only `AxXDone`/`AxZDone` from the MoveAbsolute FB requested by the application. It does not mix in `Done` from MC_Stop, MC_Home, or another command. Stop has highpriority and is managed by the adapter according to the PLCopen state machine. `AxX/ZStopExec` remains active when an error/stop occurs and the axis is not atStandstill. If the axis enters ErrorStop and MC_Stop cannot execute, the adapter protects the system and reports the error to the application. `AxX/ZResetExec`/Home are unused in the cycle. Homing must be performed through a separate sequence before Start.

## Logic theo rung

The two edge flags `StartEdge` and `ResetEdge` require the button to be released before the next activation. `StartGo` runs only from Idle when bothaxes are Powered, Homed, and at Standstill, Z is in the safe zone, the gripper is open, and there is no Alarm. `Go1`–`Go10` latch confirmation before SETting the next step and RSTing the previous step. `Gap` uses the preceding `Transition` scan and prevents Execute during the step-transition scan and the following idlescan. `T0`–`T9` monitor each step, with 10 s for motion and 3 s for gripping/releasing. On timeout, `Alarm` is SET. Axis X accepts `MoveAbs` only when Z is stationary and `AxZActPos <= ZSafeClamp + ZTolerance`. Z accepts commands only when X is stationary. The target is LIMITed to the soft limit before the command isissued. The target direction relative to the actual position determines whether `LimitPosOK`/`LimitNegOK` is interlocked.

`GripHeld` latches the gripper after entering S4 until entering S8. On Stop/error, the step is retained and Alarm is latched. `ResetPB` clears Alarm only and returns to Idle when both axes are stationary, Enable and StopOK are TRUE, there are no AxErrors, and StartPB is released. After Reset, release the button and press Start again. `CycleDone`remains set until Reset or a new Start.

## Safety, assumptions and limitations

An axis Stop/error/CommandAborted/Disable cancels all motion Execute signals in the scan and latches Alarm while the cycle is running. X does not move when Z is outside the safe lifting zone. No absolute command is issued before homing. The two motion Execute signalsare never TRUE simultaneously. Reset is allowed only when no motion command is active and both axes are stationary. The program **does not resume automatically** after an error. `GripCmd` retains the latched gripper state when the cycle is interrupted. Holding the load during loss of pneumatic power requires an independent mechanical solution.

Assume the Z coordinate increases when moving downward, and `ZSafe` is lower than ZPick/ZPlace. Configure SoftMin ≤ SoftMax, ZTolerance ≥0, and ensure the sum `ZSafeClamp + ZTolerance` does not overflow DINT. The recipe/soft limits and reference positions remain unchanged during thecycle. Coordinates may exceed the soft limits before the command is blocked if the adapter reports an error, so the drive's hardware and software limits must be configured independently. TRUE for `StopOK` means permitted. For demo-rig use only. E-Stop, STO, and hard limit switches are hardware systems external to thetemplate. Verification was performed only on the ST/IL scan model at 100 ms. The vendor IDE build and hardware execution have not been performed.

## Vendor-specific mapping

Read [vendor_motion.md](vendor_motion.md). PLCopen `MC_Power`, `MC_MoveAbsolute`, `MC_Stop` per `adac5d8d5f77` pp.19–25,29–35; Mitsubishi FX3U `DSZR/ZRN/DRVA` per`42ccf0ec3a21` pp.550,556,562 and FX5 `31932c6bc71b` pp.1049,1057; Siemens S7-1200 technology object per `2858fe1bb0a9` pp.533–537; Veichi VC per `8d9225e42bea`pp.240–243 and VC5 per `55c9c3ae219d` pp.43–63. Inovance requires a motion/servo manual, which is not available in the repository.

## Files and regeneration

`program.ladder.json` is the primary source, `testcases.json` is the scan test suite, and `vendor_motion.md` is manually authored. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated exclusively by

```powershell
python tools/ladder_ir.py export 30_templates/G07_motion/two_axis_pick_place/program.ladder.json --out 30_templates/G07_motion/two_axis_pick_place
```

## Testing

15 test cases cover the full cycle, Stop during Z/X commands, aborted commands, timeout, not homed, X/Z travel limits, soft limits, Disable, Z-zone interlock, X/Z not stationary, and individual axis errors. 17 invariants check the safety interlocks for MoveAbsolute and Enable commands, step conditions, the step-transition gap, and position limits. `ladder_ir.py validate` is **VALID**, `evaluate_templates.py` is **32/32 PASS**, and PLCopen XML is **XSD PASS (1/1)**. Round-2 automated mutation testing detected **23/26** mutations that remove contacts. The remaining **3 equivalent mutations** are explained in the test report. The result confirms only the software_checked model. It has not been imported/builtin the vendor IDE.

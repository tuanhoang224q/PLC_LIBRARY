# axis_jog_manual - phase 6.7 - S40 flow A - analog_v1 - software_checked

## Use cases

Manual jog control of the demo-rig axis using hold-to-run forward/reverse buttons in `Manual`, with cross-interlocking, travel limits, and slow/fast speed selection. Releasing the button deasserts jog in the same scan.

## Variables and FX3U mapping

The list of each variable, type, and illustrative address is declared in `bindings.mitsubishi_fx3u` of `program.ladder.json`. BOOL X inputs include `Enable`, `StopOK`, `Manual`, `JogFwdBtn`, `JogRevBtn`, `FastSelect`, `Ack`, `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxAborted`, `LimitPosOK`, `LimitNegOK`. `AxActPos`, `JogSlow`, `JogFast`, `SoftMin`, `SoftMax` are DINT, each occupying two consecutive D registers. `AxErrorId` is INT D. `AxJogFwd`, `AxJogRev`, `Alarm` are BOOL Y; `AxVelocity` is DINT D. `FwdArmed`, `RevArmed`, `PrevFwd`, `PrevRev`, `JogAllowed` use M. `FwdWatch`, `RevWatch` are TON T. The remaining `Ax*Exec` outputs and target/distance fields are declared consistently and are not used to command motion.

## Abstract axis interface and handshake contract

`AxJogFwd`/`AxJogRev` are **hold-to-run level signals**. The adapter converts them into jog commands with controlled acceleration/deceleration. Do not interpret them automatically as the `MC_MoveVelocity.Execute` edge. `AxVelocity` is a positive DINT in 0.01 mm/s, and is 0 when not jogging. The adapter reports `AxPowered`, `AxHomed`, `AxActPos`, `AxError`, and limit states at the start of each scan. Other Exec outputs remain FALSE. If the adapter supports PLCopen Execute commands, it must hold them until Done/Error/Aborted, then lower them for one scan. Done/Error/Aborted remain asserted while Execute is TRUE. This sample does not initiate that Execute command. S7-1200 has `MC_MoveJog` with JogForward/JogBackward as level signals.

## Logic theo rung

`JogAllowed` requires Manual, Enable, StopOK, powered, no fault/alarm, and SoftMin ≤ SoftMax. `FwdArmed`/`RevArmed` are SET only on the rising edge when each button is pressed individually, and reset when released, both buttons are held, an interlock is lost, a limit is reached, or the soft boundary is reached at the position when homed. If not homed, the soft-limit position is not considered a trusted coordinate, and movement is still blocked by abstract hard limits. Two TON 60 s monitor continuous jogging, latch `Alarm`, and lower both outputs in the same scan. `FastSelect` selects `JogFast` or `JogSlow`. LIMIT clamps to [1, 2000], then sets 0 when jogging stops.

## Safety, assumptions and limitations

Loss of StopOK/Enable/Manual/Powered or AxError → drop jog. Once homed, positive motion is blocked at `AxActPos >= SoftMax`, and negative motion at `AxActPos <= SoftMin`; `LimitPosOK`/`LimitNegOK` TRUE means **not reached**. Do not automatically restart jogging when the condition recovers while the button is still held. The button must be released and pressed again. `Ack` is required after the fault clears and the button is released to clear the alarm. The valid speed is limited to 0.01–20 mm/s in the example and must be adjusted for the test bench. Deceleration, motion stopping, and limit enforcement between scans are handled by the adapter and drive. Do not use the test bench for real equipment protection. STO/E-Stop/hard travel limits are independent hardware.

## Vendor-specific mapping

See `vendor_motion.md` for vendor-specific FBs/commands. PLCopen Part 1 does not define a common `MC_Jog` in the cited pages. CODESYS and S7-1200 organize jog differently. Pass the held-button level to the adapter according to the correct library version.

## Files and regeneration

`program.ladder.json` is the source of truth. `testcases.json` describes scan tests. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using `python tools/ladder_ir.py export 30_templates/G07_motion/axis_jog_manual/program.ladder.json --out 30_templates/G07_motion/axis_jog_manual`.

## Testing

VALID, `evaluate_templates` PASS (10 cases, 10 invariants, 55 checks total across the two templates), PLCopen TC6 2.01 XSD PASS 1/1. Mutation testing round 2 caught 4/8, with 4 equivalent mutations remaining because a rung blocks before the coil. Tests cover jog, simultaneous buttons, Stop, faults, timeout, hard limits, soft limits, limit changes during jogging, and speed clamping. Level `software_checked`. Not yet built in the vendor IDE or verified on hardware.

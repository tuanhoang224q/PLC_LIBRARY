# axis_home_sequence - phase 6.7 - S40 flow B - analog_v1 - software_checked

## Use cases

Single-axis homing sequence, a learning/demo model for a single servo or stepper axis. The authoritative source is the application-layer Ladder-IR. Motion instructions are implemented separately by the adapter.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `Ack` | BOOL | input | `X002` |
| `AxPowered` | BOOL | input | `X003` |
| `AxHomed` | BOOL | input | `X004` |
| `AxStandstill` | BOOL | input | `X005` |
| `AxBusy` | BOOL | input | `X006` |
| `AxDone` | BOOL | input | `X007` |
| `AxError` | BOOL | input | `X010` |
| `AxAborted` | BOOL | input | `X011` |
| `LimitPosOK` | BOOL | input | `X012` |
| `LimitNegOK` | BOOL | input | `X013` |
| `HomeCmd` | BOOL | input | `X014` |
| `AxErrorId` | INT | input | `D0` |
| `AxActPos` | DINT | input | `D1` |
| `SoftMin` | DINT | input | `D3` |
| `SoftMax` | DINT | input | `D5` |
| `AxEnable` | BOOL | output | `Y000` |
| `AxResetExec` | BOOL | output | `Y001` |
| `AxHomeExec` | BOOL | output | `Y002` |
| `AxMoveAbsExec` | BOOL | output | `Y003` |
| `AxMoveRelExec` | BOOL | output | `Y004` |
| `AxVelExec` | BOOL | output | `Y005` |
| `AxStopExec` | BOOL | output | `Y006` |
| `AxHaltExec` | BOOL | output | `Y007` |
| `AxJogFwd` | BOOL | output | `Y010` |
| `AxJogRev` | BOOL | output | `Y011` |
| `AxTargetPos` | DINT | output | `D7` |
| `AxDistance` | DINT | output | `D9` |
| `AxVelocity` | DINT | output | `D11` |
| `Alarm` | BOOL | output | `Y012` |
| `RejectFault` | BOOL | output | `Y013` |
| `Active` | BOOL | internal | `M0` |
| `Gap` | BOOL | internal | `M1` |
| `PrevCmd` | BOOL | internal | `M2` |
| `StartEdge` | BOOL | internal | `M3` |
| `Permit` | BOOL | internal | `M4` |
| `Failed` | BOOL | internal | `M5` |
| `Finished` | BOOL | internal | `M6` |
| `Watchdog` | TON | instance | `T0` |
| `HomedLatch` | BOOL | output | `Y014` |
| `HomeReady` | BOOL | internal | `M7` |

BOOL inputs `X`, outputs `Y`, internal `M`; timer `T` and INT/DINT `D`. DINT occupies two consecutive D registers. All addresses are illustrative mappings for the demo rig, not servo terminals. The axis returns DINT coordinates in 0,01 mm. `AxVelocity` is in 0,01 mm/s, and the application supplies a default value of 1000 (10 mm/s) when `Enable`. Time thresholds assume a 100 ms scan.

## Abstract axis interface and handshake contract

The adapter updates `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK` before each scan. The sample asserts `AxEnable` as a level and `AxHomeExec` as Execute for the adapter. The remaining motion signals (`AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`) are included in the interface and default to FALSE when unused. `AxDistance`, `AxTargetPos`, `AxVelocity` are DINT.

`AxHomeExec` remains TRUE from the command-acceptance edge until `AxDone`, `AxError`, or `AxAborted` is received, or the command is safely cancelled. The adapter must hold the Done/Error/Aborted response TRUE while Execute remains TRUE, according to PLCopen `adac5d8d5f77` pp.19–25. After lowering Execute, insert at least one low scan before a new edge. The adapter combines responses for the current command and does not share stale responses from another command. The input command must return to FALSE before it can be requested again. `AxEnable` reflects the MC_Power.Enable request, but when using CODESYS SoftMotion, bRegulatorOn/bDriveStart must also be mapped (`S09_PLCOPEN_SOFTMOTION.md`).

## Logic theo rung

`HomeCmd` detects a rising edge when the axis is powered, stationary, and both limits permit movement. `HomedLatch` is SET only when Done and AxHomed are both TRUE. Loss of power or AxError clears the latch. TON 30 s latches Alarm. The rungs use `SET/RST` for the latched Active, Gap, and Alarm states. TON is called every scan and reset when not Active. `StartEdge` is accepted only after the command input has returned to FALSE. `Gap` prevents consecutive calls in the ending scan. On error, the alarm is reset only through `Ack` when the axis is stationary, no longer Active, the command has been released, and AxError is FALSE.

## Safety, assumptions and limitations

StopOK FALSE, Enable FALSE, AxError TRUE, or Alarm TRUE lowers all motion Execute signals in the same scan. No automatic restart after an error. Limit inputs are TRUE when not reached. Hard travel limits, emergency stop, and STO are separate hardware circuits. This function is simulation only and has not been imported/built in the IDE or tested on a real machine. The conservative Home sample blocks operation when either limit is not OK. The adapter must confirm the corresponding homing method. The Move sample requires AxHomed and checks the direction to the target against the actual position, with soft limits applied to both the target coordinate and the valid range of the limit pair.

## Vendor-specific mapping

Read `vendor_motion.md` in this directory. PLCopen `adac5d8d5f77` pp.29–35; Mitsubishi FX3U `42ccf0ec3a21` pp.550,556,562; FX5 `31932c6bc71b` pp.1018–1020,1057; Siemens S7-1200 `2858fe1bb0a9` pp.536–537; Veichi VC `8d9225e42bea` pp.240,243; VC5 `55c9c3ae219d` pp.47,63. Check pulse-output direction, busy/done/error flags, and travel limits for the exact CPU, module, and drive before integration. Inovance requires a motion manual, which is not yet available in the repository.

## Files and regeneration

Edit `program.ladder.json`, then run `python tools/ladder_ir.py validate 30_templates/G07_motion/axis_home_sequence/program.ladder.json` and `python tools/ladder_ir.py export 30_templates/G07_motion/axis_home_sequence/program.ladder.json --out 30_templates/G07_motion/axis_home_sequence`. The four generated files are `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`; `vendor_motion.md` is maintained manually.

## Testing

`python tools/evaluate_templates.py --group G07_motion --only axis_home_sequence --no-report` compares ST/IL at a 100 ms scan; `tools/evaluate_ladder_xml.ps1` checks the XSD. Normal, Stop interruption, error, aborted, timeout, travel-limit, and recovery cases are in `testcases.json`. Evaluation is at the `software_checked` level only.

S40 results: Ladder-IR VALID, export successful; 8 test cases, 7 invariants (the common checks for both samples passed 62 checks); PLCopen XML XSD PASS 1/1; all 5/5 logic mutations were detected. IDE import and hardware testing have not been performed.

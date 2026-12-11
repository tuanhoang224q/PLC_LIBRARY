# axis_move_absolute_handshake - phase 6.7 - S40 lane B - analog_v1 - software_checked

## Use cases

Move to one of four absolute positions, educational/training rig template for a single servo or stepper axis. The application-layer Ladder-IR is the source of truth, motion commands are implemented separately by the adapter.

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
| `MoveCmd` | BOOL | input | `X014` |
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
| `Idx` | INT | input | `D13` |
| `Preset1` | DINT | input | `D14` |
| `Preset2` | DINT | input | `D16` |
| `Preset3` | DINT | input | `D18` |
| `Preset4` | DINT | input | `D20` |
| `InPosition` | BOOL | output | `Y014` |
| `IdxValid` | BOOL | internal | `M7` |
| `RangeValid` | BOOL | internal | `M8` |
| `DirectionOK` | BOOL | internal | `M9` |
| `TravelOK` | BOOL | internal | `M10` |
| `MoveReady` | BOOL | internal | `M11` |
| `Selected` | DINT | internal | `D22` |
| `Candidate` | DINT | internal | `D24` |

BOOL input `X`, output `Y`, internal `M`; timer `T` and INT/DINT `D`. DINT occupies two consecutive D registers. All addresses are example mappings for the training rig, not servo terminals. The axis returns DINT coordinates in 0,01 mm units. `AxVelocity` is in 0,01 mm/s units and the application defaults to 1000 (10 mm/s) when `Enable`. Timing thresholds assume a 100 ms scan.

## Abstract axis interface and handshake contract

The adapter updates `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK` before each scan. The template issues level `AxEnable` and Execute-type `AxMoveAbsExec` to the adapter. The remaining motion signals (`AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`) are present in the interface and default to FALSE if unused. `AxDistance`, `AxTargetPos`, `AxVelocity` are DINT.

`AxMoveAbsExec` remains TRUE from the command acceptance edge until `AxDone`, `AxError`, `AxAborted` or safety cancellation is received. The adapter must keep Done/Error/Aborted feedback TRUE while Execute remains TRUE according to PLCopen `adac5d8d5f77` pp.19–25. After clearing Execute, insert at least one low scan before a new edge. The adapter combines feedback for the current command, without sharing residual feedback from another command. Input commands must return to FALSE before re-requesting. `AxEnable` reflects the MC_Power.Enable request but with CODESYS SoftMotion also map bRegulatorOn/bDriveStart (`S09_PLCOPEN_SOFTMOTION.md`).

## Logic theo rung

`MoveCmd` detects the rising edge, selects `Preset1`..`Preset4` according to `Idx` 1..4. Reject invalid indices, reversed limits, coordinates outside [SoftMin, SoftMax], an unhomed axis and blocked directions. The command holds `AxTargetPos` and terminates on Done/Aborted/Error or TON 20 s. `InPosition` latches on Done. Rungs use `SET/RST` for Active, Gap and latched Alarm states; TON is called each scan and resets when inactive. `StartEdge` is accepted only after the command input has returned to FALSE. `Gap` prevents consecutive calls in the completion scan. On a fault, alarm reset is permitted only through `Ack` when the axis is stationary, no longer Active, the command is released and AxError is FALSE.

## Safety, assumptions and limitations

StopOK FALSE, Enable FALSE, AxError TRUE or Alarm TRUE clears all motion Execute signals in the scan. No automatic restart after a fault. Limit inputs are TRUE when not reached. Hard travel limits, emergency stop and STO are separate hardware circuits. This function is simulation-only, with no IDE import/build or actual machine testing. The conservative Home template inhibits operation when either limit is not OK, the adapter must confirm the corresponding homing method. The Move template requires AxHomed and checks direction toward the target from actual position; soft limits apply both to target coordinates and validity of the limit pair.

## Mapping to actual vendors

Read `vendor_motion.md` in this directory. PLCopen `adac5d8d5f77` pp.29–35; Mitsubishi FX3U `42ccf0ec3a21` pp.550,556,562; FX5 `31932c6bc71b` pp.1018–1020,1057; Siemens S7-1200 `2858fe1bb0a9` pp.536–537; Veichi VC `8d9225e42bea` pp.240,243; VC5 `55c9c3ae219d` pp.47,63. Check pulse output directions, busy/done/error flags and travel limits for the exact CPU, module and drive models before integration. Inovance requires a motion manual – unavailable in the library.

## Files and regeneration

Edit `program.ladder.json`, then run `python tools/ladder_ir.py validate 30_templates/G07_motion/axis_move_absolute_handshake/program.ladder.json` and `python tools/ladder_ir.py export 30_templates/G07_motion/axis_move_absolute_handshake/program.ladder.json --out 30_templates/G07_motion/axis_move_absolute_handshake`. The four generated files are `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`; `vendor_motion.md` is manually written.

## Testing

`python tools/evaluate_templates.py --group G07_motion --only axis_move_absolute_handshake --no-report` compares ST/IL at 100 ms scans; `tools/evaluate_ladder_xml.ps1` checks XSD. Normal, Stop interruption, error, aborted, timeout, travel limit and recovery cases are in `testcases.json`. Evaluation is limited to `software_checked`.

S40 results: Ladder-IR VALID, export successful; 14 test cases, 7 invariants (combined checks for the two templates total 62); PLCopen XML XSD PASS 1/1; 6/6 logic mutations detected. The unhomed case also checks `AxTargetPos = 0` to ensure rejected requests do not latch the target. No IDE import or hardware testing.

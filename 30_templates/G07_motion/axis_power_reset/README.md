# axis_power_reset - phase 6.7 - S40 workstream A - analog_v1 - software_checked

## Use cases

Training rig demonstrating axis power-stage enable/disable, `AxPowered` feedback monitoring, fault reset with handshake and latched alarm. Application-layer template on an abstract axis. `Ready = AxPowered AND NOT AxError` is a feedback status that may remain TRUE in the scan when the power command is lost before the adapter updates.

## Variables and FX3U mapping

All variable mappings are in `program.ladder.json` at `bindings.mitsubishi_fx3u`. `Enable`, `StopOK`, `PowerReq`, `ResetReq`, `Ack`, `AxStandstill`, `AxBusy`, `AxDone`, `AxAborted`, `AxError`, `AxPowered`, `AxHomed`, `LimitPosOK`, `LimitNegOK`, the three `Ax*ExecIn` are BOOL input X. `AxErrorId` is INT D, `AxActPos` is DINT consisting of two D. `AxEnable`, `AxResetExec`, `Ready`, `Alarm`, `PowerTimeout` are BOOL output Y; `ResetFailCount` is INT D. `PowerArmed`, `ResetActive`, `ResetGap`, request edges and internal flags use M; the two TONs use T. Other motion outputs are declared for consistent adapter naming and are always FALSE. Do not assign the illustrative X/Y to actual power or pulse outputs.

## Abstract axis interface and handshake contract

The adapter updates inputs at scan start, and the application updates outputs at scan end. `AxEnable` is level-held, corresponding to `MC_Power.Enable`. `AxResetExec` stays TRUE after the `ResetReq` edge until the adapter returns `AxDone` or `AxAborted`, or the 2 s watchdog expires. `AxError` indicates an axis fault and may remain TRUE during reset; if `AxDone` coincides with persistent `AxError`, the application counts a reset failure. The adapter must hold Done/Error/Aborted until Execute falls, then clear them and accept a new Execute edge only after at least one FALSE scan. `AxDone` is shared in this simulation because the template issues only one reset command. The adapter must route feedback to the correct command, without using stale Done from another FB. The adapter must map `AxErrorId` codes by vendor.

## Logic theo rung

`PowerArmed` is SET only on the rising edge of `PowerReq` when `Enable`, `StopOK` are healthy and there is no fault. Loss of conditions immediately causes RST, so on recovery the request must be released and reissued. `PowerWatch` 3 s runs when power is requested but `AxPowered` is not yet active; expiration latches `PowerTimeout` and `Alarm`, and disables `AxEnable`. `ResetStart` is issued only at standstill, when not busy and with none of the three external motion commands active. `ResetActive` latches during the transaction, drops after completion, and reset failure increments `ResetFailCount` (saturation 32767). `ResetGap` inhibits the next command. `Ack` clears the alarm only when the axis is fault-free, at standstill and `PowerReq` has been released. Motion output rungs force FALSE.

## Safety, assumptions and limitations

Stop has priority, `Enable` or `StopOK` FALSE immediately disables power/reset. `AxError` inhibits power and latches the alarm. Reset only at standstill, not Busy, with no motion. No automatic power re-enable after StopOK or fault recovery. Watchdog assumes a 100 ms scan; `AxPowered` and `AxError` must reflect current status. The template does not yet manage homing/motion. Emergency stop, STO and hard travel limit switches are in an independent circuit outside the training rig scope.

## Vendor-specific mapping

See `vendor_motion.md` for PLCopen/CODESYS, FX3U/FX5, Siemens S7-1200, Veichi VC/VC5, and Inovance source limitations. Migration to actual FBs requires changing the adapter, native units and configuration for each axis.

## Files and regeneration

`program.ladder.json` is the canonical source, `testcases.json` contains test scenarios. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using `python tools/ladder_ir.py export 30_templates/G07_motion/axis_power_reset/program.ladder.json --out 30_templates/G07_motion/axis_power_reset`.

## Tests

VALID, `evaluate_templates` PASS (9 cases, 8 invariants, total 55 checks for the two templates), PLCopen TC6 2.01 XSD PASS 1/1. Automut round 2 killed 3/10, with 7 equivalent mutations due to upstream rung interlocks before the coil. Tests cover normal power, timeout, StopOK loss/recovery, axis fault, reset completion, aborted, timeout and reset inhibition when the axis is not at standstill or a run command is active. `software_checked` verifies only the ST/IL model and XML structure, with no actual IDE/PLC build yet.

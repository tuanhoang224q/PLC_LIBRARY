# axis_soft_limits_guard - phase 6.7 - S40 lane C - analog_v1 - software_checked

## Use cases

Soft limit protection layer. Reject out-of-range targets, determine permitted directions, monitor running position, warn when not homed and permit only slow jog for reference search. Template for a PLC engineer training rig, not for actual machine operation.

## Variables + FX3U mapping

| Variable | Type/role | FX3U |
|---|---|---|
| `Enable` | BOOL / input | `X000` |
| `StopOK` | BOOL / input | `X001` |
| `AxPowered` | BOOL / input | `X002` |
| `AxHomed` | BOOL / input | `X003` |
| `AxStandstill` | BOOL / input | `X004` |
| `AxBusy` | BOOL / input | `X005` |
| `AxDone` | BOOL / input | `X006` |
| `AxError` | BOOL / input | `X007` |
| `AxAborted` | BOOL / input | `X010` |
| `LimitPosOK` | BOOL / input | `X011` |
| `LimitNegOK` | BOOL / input | `X012` |
| `AxActPos` | DINT / input | `D0` |
| `AxErrorId` | INT / input | `D2` |
| `AxEnable` | BOOL / output | `Y000` |
| `AxResetExec` | BOOL / output | `Y001` |
| `AxHomeExec` | BOOL / output | `Y002` |
| `AxMoveAbsExec` | BOOL / output | `Y003` |
| `AxMoveRelExec` | BOOL / output | `Y004` |
| `AxVelExec` | BOOL / output | `Y005` |
| `AxStopExec` | BOOL / output | `Y006` |
| `AxHaltExec` | BOOL / output | `Y007` |
| `AxJogFwd` | BOOL / output | `Y010` |
| `AxJogRev` | BOOL / output | `Y011` |
| `AxTargetPos` | DINT / output | `D3` |
| `AxDistance` | DINT / output | `D5` |
| `AxVelocity` | DINT / output | `D7` |
| `StartAbs` | BOOL / input | `X013` |
| `JogFwdPB` | BOOL / input | `X014` |
| `JogRevPB` | BOOL / input | `X015` |
| `AlarmAck` | BOOL / input | `X016` |
| `SoftMin` | DINT / input | `D9` |
| `SoftMax` | DINT / input | `D11` |
| `RequestedPos` | DINT / input | `D13` |
| `MoveAllowedFwd` | BOOL / output | `Y012` |
| `MoveAllowedRev` | BOOL / output | `Y013` |
| `WarningUnhomed` | BOOL / output | `Y014` |
| `Alarm` | BOOL / output | `Y015` |
| `ConfigOK` | BOOL / internal | `M0` |
| `TargetOK` | BOOL / internal | `M1` |
| `StartRise` | BOOL / internal | `M2` |
| `PrevStart` | BOOL / internal | `M3` |
| `MovePending` | BOOL / internal | `M4` |
| `StopPending` | BOOL / internal | `M5` |
| `JogPermit` | BOOL / internal | `M6` |
| `UnsafeMotion` | BOOL / internal | `M7` |
| `StopTimeout` | BOOL / internal | `M8` |
| `MoveTimer` | TON / instance | `T0` |
| `StopTimer` | TON / instance | `T1` |

X/Y/M/D are simulated logic images, generated according to `bindings.mitsubishi_fx3u`. BOOL input X, BOOL output Y, internal M, INT occupies one D and DINT two consecutive D registers in D0–D6999. Symbolic names are used at the application layer, without implying PTO terminals. DINT position/distance = 0,01 mm; velocity = 0,01 mm/s and must be positive. Simulated min/max values depend on the training rig travel. Values at the start of the scan come from the adapter.

## Abstract axis interface & handshake contract

Output adapter: `AxEnable` (level similar to `MC_Power.Enable`), `AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`, `AxTargetPos`, `AxDistance`, `AxVelocity`. Input adapter: `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK`. LimitPosOK/NegOK TRUE means **travel limit not reached**.

The `*Exec` command remains TRUE from the triggering edge until `Done/Error/Aborted`, then goes low for at least **one scan** before the next edge. The adapter must keep `Done/Error/Aborted` feedback TRUE while Execute remains TRUE (PLCopen `adac5d8d5f77` pp.19–25) and MUX feedback from the owning command, without mixing feedback from different FBs. The adapter issues a native pulse or holds native EN according to the vendor instruction type. `AxJogFwd/Rev` are level requests. In this template only one motion command is owned at a time; unused Exec outputs remain FALSE.

## Logic theo rung

1. `ConfigOK` requires `SoftMin < SoftMax`, `TargetOK` requires the target within the range, including both limits. `MoveAllowedFwd/Rev` checks direction, home, limit, Enable and faults.
2. `StartRise` detects the edge from `PrevStart`. `MovePending` latches a valid request, the target is captured at the latching instant. `MoveTimer` 5 s monitors completion, error or Aborted.
3. `UnsafeMotion` detects range violations while Busy, invalid configuration or actuated travel limits. Alarm latches, `StopPending` issues `AxStopExec` with priority, `StopTimer` 3 s monitors Standstill.
4. `AxJogFwd/Rev` permit only one direction and hold the level. When not homed, jog only at simulated velocity 100 = 1 mm/s, with `WarningUnhomed`. Homed jog also uses this speed. After fault clearance, Ack and a new Start edge are required.

JSON rungs execute top to bottom, later actions see earlier results in the same scan. TON runs continuously every scan, without conditional calls. Alarm faults remain latched until `AlarmAck` in a safe stopped state; a new Start is a `FALSE → TRUE` edge, so holding Start TRUE through a fault does not cause automatic restart.

## Safety/assumptions/limitations

`SoftMin/SoftMax` must be configured before startup. When not homed, soft limits are not active, only slow jog is permitted and hardware limit conditions remain monitored. Do not issue absolute moves before homing. Travel limit activation latches a fault, even when not Busy. Stop holds the request throughout stopping, Stop timeout drops Enable. Level jog commands use a jog adapter with its own watchdog according to vendor configuration.

Stop takes priority over all motion, `AxError` / `StopOK=FALSE` / `Enable=FALSE` cancels motion Exec. Do not run absolute moves when not homed; do not move toward an actuated travel limit. The watchdog assumes a 100 ms scan cycle. Done/Aborted/Error flags are results of the command holding Execute, the adapter must preserve this order. No automatic restart after a fault. Emergency stop/STO/hard travel limit circuits are outside the template scope, operating independently. Tests establish only software_checked; no IDE import/build or actual CPU/drive execution.

## Mapping to actual vendors

See [`vendor_motion.md`](vendor_motion.md), covering PLCopen/CODESYS, FX3U/FX5, Siemens S7-1200 PTO, Veichi VC/VC5 and Inovance status. Convert application DINT units to native engineering/step units and select acceleration, deceleration and homing limits according to the project, without inferring them from the example.

## Files and regeneration

`program.ladder.json` is the source of truth. `testcases.json` contains simulation cases. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by `python tools/ladder_ir.py export 30_templates/G07_motion/axis_soft_limits_guard/program.ladder.json --out 30_templates/G07_motion/axis_soft_limits_guard`. Do not edit generated files manually.

## Testing

`python tools/ladder_ir.py validate 30_templates/G07_motion/axis_soft_limits_guard/program.ladder.json` → VALID. `python tools/evaluate_templates.py --group G07_motion --only axis_soft_limits_guard --no-report` → PASS. XSD → PASS 1/1. Test suite includes **13 cases, 21 invariants** on ST + FX3U IL. Automut removes each command contact: **16/25 detected**, **9 equivalent** due to preceding blocking rungs. Additional per-scan checks for `AxEnable`, Stop command, unidirectional jog and target changes during motion. Verify the adapter contract, motion parameters and command status in the IDE before integration.

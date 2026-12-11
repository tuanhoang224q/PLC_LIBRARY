# Siemens LAD mapping — axis soft limits guard



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (SoftMin < SoftMax) → coil normal ConfigOK.

## r2

Condition (ConfigOK AND (RequestedPos >= SoftMin) AND (RequestedPos <= SoftMax)) → coil normal TargetOK.

## r3

Condition (Enable AND StopOK AND AxPowered AND AxHomed AND ConfigOK AND LimitPosOK AND NOT AxError AND NOT Alarm AND (AxActPos < SoftMax)) → coil normal MoveAllowedFwd.

## r4

Condition (Enable AND StopOK AND AxPowered AND AxHomed AND ConfigOK AND LimitNegOK AND NOT AxError AND NOT Alarm AND (AxActPos > SoftMin)) → coil normal MoveAllowedRev.

## r5

Condition (Enable AND StopOK AND NOT AxHomed) → coil normal WarningUnhomed.

## r6

Condition (StartAbs AND NOT PrevStart) → coil normal StartRise.

## r7

Condition ((AxBusy AND AxHomed AND ((AxActPos < SoftMin) OR (AxActPos > SoftMax))) OR NOT LimitPosOK OR NOT LimitNegOK OR NOT ConfigOK) → coil normal UnsafeMotion.

## r8

TON instance MoveTimer: IN=(MovePending AND NOT AxDone AND NOT AxAborted AND NOT AxError); PT=T#5000ms. Read Q in a subsequent network.

## r9

TON instance StopTimer: IN=(StopPending AND NOT AxStandstill); PT=T#3000ms. Read Q in a subsequent network.

## r10

Condition StopTimer.Q → coil normal StopTimeout.

## r11

Condition (AlarmAck AND AxStandstill AND NOT StartAbs AND NOT JogFwdPB AND NOT JogRevPB AND NOT UnsafeMotion AND NOT AxError AND StopOK AND Enable) → coil reset Alarm.

## r12

Condition (UnsafeMotion OR AxError OR MoveTimer.Q OR StopTimeout OR AxAborted) → coil set Alarm.

## r13

Condition (AxDone OR AxAborted OR AxError OR MoveTimer.Q OR Alarm OR NOT Enable OR NOT StopOK) → coil reset MovePending.

## r14

Condition (StartRise AND TargetOK AND NOT MovePending AND NOT StopPending AND NOT Alarm AND AxHomed AND AxStandstill AND AxPowered AND Enable AND StopOK AND NOT AxError AND (((RequestedPos > AxActPos) AND MoveAllowedFwd) OR ((RequestedPos < AxActPos) AND MoveAllowedRev))) → coil set MovePending.

## r15

EN = (StartRise AND MovePending); AxTargetPos := RequestedPos. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

Condition (StopPending AND (AxDone OR AxAborted OR AxError)) → coil reset StopPending.

## r17

Condition (UnsafeMotion OR NOT StopOK OR AxError OR MoveTimer.Q OR AxAborted) → coil set StopPending.

## r18

Condition (Enable AND StopOK AND NOT AxError AND NOT StopTimeout AND NOT Alarm) → coil normal AxEnable.

## r19

Condition (MovePending AND NOT StopPending AND AxEnable AND AxHomed AND NOT AxError AND NOT Alarm AND TargetOK AND (((AxTargetPos > AxActPos) AND MoveAllowedFwd) OR ((AxTargetPos < AxActPos) AND MoveAllowedRev))) → coil normal AxMoveAbsExec.

## r20

Condition (StopPending AND NOT StopTimeout AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil normal AxStopExec.

## r21

Condition (AxEnable AND AxPowered AND NOT Alarm AND NOT MovePending AND NOT StopPending AND AxStandstill) → coil normal JogPermit.

## r22

Condition (JogPermit AND JogFwdPB AND NOT JogRevPB AND LimitPosOK AND (NOT AxHomed OR MoveAllowedFwd)) → coil normal AxJogFwd.

## r23

Condition (JogPermit AND JogRevPB AND NOT JogFwdPB AND LimitNegOK AND (NOT AxHomed OR MoveAllowedRev)) → coil normal AxJogRev.

## r24

EN = JogPermit; AxVelocity := DINT#100. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

Condition StartAbs → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

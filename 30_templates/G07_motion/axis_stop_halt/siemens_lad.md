# Siemens LAD mapping — axis stop halt



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT PrevStart) → coil normal StartRise.

## r2

TON instance RunTimer: IN=(RunPending AND NOT AxBusy AND NOT AxDone AND NOT AxError AND NOT AxAborted); PT=T#5000ms. Read Q in a subsequent network.

## r3

TON instance HaltTimer: IN=(HaltPending AND NOT AxDone AND NOT AxError AND NOT AxAborted); PT=T#3000ms. Read Q in a subsequent network.

## r4

TON instance StopTimer: IN=(StopLocked AND NOT AxStandstill); PT=T#3000ms. Read Q in a subsequent network.

## r5

Condition StopTimer.Q → coil normal StopTimeout.

## r6

Condition (AlarmAck AND AxStandstill AND NOT AxError AND StopOK AND Enable AND NOT StopPB AND NOT StartPB) → coil reset Alarm.

## r7

Condition (RunTimer.Q OR HaltTimer.Q OR StopTimeout OR AxError OR AxAborted) → coil set Alarm.

## r8

Condition (HaltPB AND RunPending AND NOT StopLocked AND NOT StopPending AND NOT Alarm AND Enable AND StopOK AND NOT AxError) → coil set HaltPending.

## r9

Condition (AxDone OR AxError OR AxAborted OR StopPB OR NOT StopOK OR NOT Enable OR HaltPB OR Alarm OR NOT AxPowered OR NOT AxHomed OR NOT LimitPosOK) → coil reset RunPending.

## r10

Condition (AxDone OR AxError OR AxAborted OR StopPB OR NOT StopOK OR NOT Enable OR Alarm) → coil reset HaltPending.

## r11

Condition (StopPending AND (AxDone OR AxAborted OR AxError)) → coil reset StopPending.

## r12

Condition (StopLocked AND NOT StopPB AND NOT StopPending AND AxStandstill AND StopOK AND NOT AxError) → coil reset StopLocked.

## r13

Condition (StopPB OR NOT StopOK OR AxError OR StopTimeout) → coil set StopLocked.

## r14

Condition (StopLocked AND NOT StopTimeout AND NOT AxStandstill AND NOT AxError AND NOT AxDone) → coil set StopPending.

## r15

Condition (StartRise AND NOT HaltPB AND NOT StopPB AND NOT StopLocked AND NOT StopPending AND NOT HaltPending AND NOT Alarm AND AxStandstill AND AxPowered AND AxHomed AND Enable AND StopOK AND NOT AxError AND LimitPosOK) → coil set RunPending.

## r16

Condition (Enable AND StopOK AND NOT AxError AND NOT StopTimeout AND NOT Alarm) → coil normal AxEnable.

## r17

Condition (RunPending AND NOT HaltPending AND NOT StopLocked AND NOT StopPending AND AxEnable AND AxHomed AND LimitPosOK) → coil normal AxVelExec.

## r18

Condition (HaltPending AND NOT StopLocked AND NOT StopPending AND AxEnable AND NOT AxDone AND NOT AxAborted) → coil normal AxHaltExec.

## r19

Condition (StopPending AND NOT StopTimeout AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil normal AxStopExec.

## r20

EN = AxEnable; AxVelocity := DINT#500. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

Condition StartPB → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

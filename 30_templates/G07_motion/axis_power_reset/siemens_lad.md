# Siemens LAD mapping — axis power reset



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (PowerReq AND NOT PrevPower AND (Enable AND StopOK AND NOT Alarm) AND NOT AxError) → coil set PowerArmed.

## r2

Condition (NOT PowerReq OR NOT Enable OR NOT StopOK OR AxError OR Alarm) → coil reset PowerArmed.

## r3

TON instance PowerWatch: IN=(PowerArmed AND PowerReq AND Enable AND StopOK AND NOT AxError AND NOT Alarm AND NOT AxPowered); PT=T#3000ms. Read Q in a subsequent network.

## r4

Condition PowerWatch.Q → coil set PowerTimeout.

## r5

Condition (AxError OR PowerWatch.Q) → coil set Alarm.

## r6

Condition (PowerArmed AND PowerReq AND (Enable AND StopOK AND NOT Alarm) AND NOT AxError) → coil normal AxEnable.

## r7

Condition (ResetReq AND NOT PrevReset AND Enable AND StopOK AND AxStandstill AND NOT AxBusy AND NOT ResetActive AND NOT ResetGap AND NOT AxMoveAbsExecIn AND NOT AxMoveRelExecIn AND NOT AxVelExecIn) → coil normal ResetStart.

## r8

Condition ResetStart → coil set ResetActive.

## r9

TON instance ResetWatch: IN=(ResetActive AND NOT AxDone AND NOT AxAborted); PT=T#2000ms. Read Q in a subsequent network.

## r10

Condition (ResetActive AND (AxDone OR AxAborted OR ResetWatch.Q OR NOT StopOK OR NOT Enable)) → coil normal ResetComplete.

## r11

Condition (ResetComplete AND (AxAborted OR ResetWatch.Q OR NOT AxDone OR AxError)) → coil normal ResetFailure.

## r12

EN = (ResetFailure AND (ResetFailCount < INT#32767)); ResetFailCount := LINT_TO_INT((INT_TO_LINT(ResetFailCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

Condition ResetFailure → coil set Alarm.

## r14

Condition (Ack AND NOT AxError AND AxStandstill AND NOT ResetActive AND NOT PowerReq) → coil reset Alarm.

## r15

Condition (Ack AND NOT AxError AND NOT PowerReq) → coil reset PowerTimeout.

## r16

Condition ResetComplete → coil reset ResetActive.

## r17

Condition (NOT StopOK OR NOT Enable) → coil reset ResetActive.

## r18

Condition (ResetActive AND NOT ResetComplete AND Enable AND StopOK) → coil normal AxResetExec.

## r19

Condition ResetComplete → coil set ResetGap.

## r20

Condition (NOT ResetComplete AND NOT AxResetExec) → coil reset ResetGap.

## r21

Condition (AxPowered AND NOT AxError) → coil normal Ready.

## r22

Condition PowerReq → coil normal PrevPower.

## r23

Condition ResetReq → coil normal PrevReset.

## r24

Condition (Enable AND NOT Enable) → coil normal AxHomeExec.

## r25

Condition (Enable AND NOT Enable) → coil normal AxMoveAbsExec.

## r26

Condition (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r27

Condition (Enable AND NOT Enable) → coil normal AxVelExec.

## r28

Condition (Enable AND NOT Enable) → coil normal AxStopExec.

## r29

Condition (Enable AND NOT Enable) → coil normal AxHaltExec.

## r30

Condition (Enable AND NOT Enable) → coil normal AxJogFwd.

## r31

Condition (Enable AND NOT Enable) → coil normal AxJogRev.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

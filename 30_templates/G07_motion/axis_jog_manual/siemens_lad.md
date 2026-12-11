# Siemens LAD mapping — axis jog manual



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((Enable AND StopOK AND Manual AND AxPowered AND NOT AxError AND NOT Alarm) AND (SoftMin <= SoftMax)) → coil normal JogAllowed.

## r2

Condition (JogFwdBtn AND NOT PrevFwd AND NOT JogRevBtn AND JogAllowed AND LimitPosOK AND (NOT AxHomed OR (AxActPos < SoftMax))) → coil set FwdArmed.

## r3

Condition (JogRevBtn AND NOT PrevRev AND NOT JogFwdBtn AND JogAllowed AND LimitNegOK AND (NOT AxHomed OR (AxActPos > SoftMin))) → coil set RevArmed.

## r4

Condition (NOT JogFwdBtn OR JogRevBtn OR NOT JogAllowed OR NOT LimitPosOK OR (AxHomed AND (AxActPos >= SoftMax))) → coil reset FwdArmed.

## r5

Condition (NOT JogRevBtn OR JogFwdBtn OR NOT JogAllowed OR NOT LimitNegOK OR (AxHomed AND (AxActPos <= SoftMin))) → coil reset RevArmed.

## r6

TON instance FwdWatch: IN=FwdArmed; PT=T#60000ms. Read Q in a subsequent network.

## r7

TON instance RevWatch: IN=RevArmed; PT=T#60000ms. Read Q in a subsequent network.

## r8

Condition (AxError OR FwdWatch.Q OR RevWatch.Q) → coil set Alarm.

## r9

Condition (Ack AND NOT AxError AND NOT JogFwdBtn AND NOT JogRevBtn AND NOT AxJogFwd AND NOT AxJogRev) → coil reset Alarm.

## r10

Condition (FwdArmed AND JogAllowed AND NOT JogRevBtn AND NOT Alarm) → coil normal AxJogFwd.

## r11

Condition (RevArmed AND JogAllowed AND NOT JogFwdBtn AND NOT Alarm) → coil normal AxJogRev.

## r12

EN = (NOT FastSelect AND Enable); SpeedRequest := JogSlow. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (FastSelect AND Enable); SpeedRequest := JogFast. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = Enable; AxVelocity := LIMIT(DINT#1, SpeedRequest, DINT#2000). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = (NOT AxJogFwd AND NOT AxJogRev); AxVelocity := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

Condition JogFwdBtn → coil normal PrevFwd.

## r17

Condition JogRevBtn → coil normal PrevRev.

## r18

Condition (Enable AND NOT Enable) → coil normal AxEnable.

## r19

Condition (Enable AND NOT Enable) → coil normal AxResetExec.

## r20

Condition (Enable AND NOT Enable) → coil normal AxHomeExec.

## r21

Condition (Enable AND NOT Enable) → coil normal AxMoveAbsExec.

## r22

Condition (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r23

Condition (Enable AND NOT Enable) → coil normal AxVelExec.

## r24

Condition (Enable AND NOT Enable) → coil normal AxStopExec.

## r25

Condition (Enable AND NOT Enable) → coil normal AxHaltExec.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

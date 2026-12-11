# Siemens LAD mapping — axis home sequence



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Gap AND NOT Active AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil reset Gap.

## r2

Condition (HomeCmd AND NOT PrevCmd) → coil normal StartEdge.

## r3

Condition HomeCmd → coil normal PrevCmd.

## r4

Condition (Enable AND StopOK AND AxPowered AND NOT AxError AND NOT Alarm) → coil normal Permit.

## r5

Condition (AxError OR AxAborted) → coil normal Failed.

## r6

Condition (AxDone OR Failed) → coil normal Finished.

## r7

Condition (Ack AND NOT HomeCmd AND AxStandstill AND NOT Active AND NOT AxError) → coil reset Alarm.

## r8

Condition (Ack AND NOT HomeCmd AND NOT Active) → coil reset RejectFault.

## r9

Condition (Enable AND StopOK AND NOT AxError AND NOT Alarm) → coil normal AxEnable.

## r10

Condition (Enable AND NOT Enable) → coil normal AxResetExec.

## r11

Condition (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r12

Condition (Enable AND NOT Enable) → coil normal AxVelExec.

## r13

Condition (Enable AND NOT Enable) → coil normal AxStopExec.

## r14

Condition (Enable AND NOT Enable) → coil normal AxHaltExec.

## r15

Condition (Enable AND NOT Enable) → coil normal AxJogFwd.

## r16

Condition (Enable AND NOT Enable) → coil normal AxJogRev.

## r17

EN = NOT Enable; AxDistance := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = Enable; AxVelocity := DINT#1000. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

Condition (Permit AND AxStandstill AND NOT AxBusy AND NOT Gap AND NOT Active AND LimitNegOK AND LimitPosOK) → coil normal HomeReady.

## r20

Condition (NOT Enable OR NOT AxPowered OR AxError) → coil reset HomedLatch.

## r21

Condition (Active AND AxDone AND AxHomed AND Permit) → coil set HomedLatch.

## r22

Condition (Active AND AxDone AND NOT AxHomed) → coil reset HomedLatch.

## r23

Condition (StartEdge AND HomeReady) → coil set Active.

## r24

TON instance Watchdog: IN=(Active AND NOT Finished AND Permit); PT=T#30000ms. Read Q in a subsequent network.

## r25

Condition (Watchdog.Q AND Active) → coil set Alarm.

## r26

Condition (Active AND Failed) → coil set Alarm.

## r27

Condition (Finished OR Watchdog.Q OR NOT Permit OR NOT LimitPosOK OR NOT LimitNegOK) → coil reset Active.

## r28

Condition (Finished OR Watchdog.Q OR NOT Permit OR NOT LimitPosOK OR NOT LimitNegOK) → coil set Gap.

## r29

Condition (Active AND Permit AND NOT Finished AND NOT Watchdog.Q AND LimitPosOK AND LimitNegOK) → coil normal AxHomeExec.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

# Siemens LAD mapping — Start count and maintenance alarm



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (RestoreReq AND NOT Initialized) → coil normal RestoreActive.

## r2

Condition (RestoreActive AND ((RestoreTotal < DINT#0) OR (RestoreSinceService < DINT#0) OR (RestoreWindowStarts < INT#0))) → coil set RestoreFault.

## r3

EN = RestoreActive; TotalStarts := LIMIT(DINT#0, RestoreTotal, DINT#2147483647). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = RestoreActive; StartsSinceService := LIMIT(DINT#0, RestoreSinceService, DINT#2147483647). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = RestoreActive; WindowStarts := LIMIT(INT#0, RestoreWindowStarts, INT#32767). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

Condition (RestoreActive AND (WindowStarts > INT#0)) → coil set WindowOpen.

## r7

Condition ((MaxStartsPerHour <= INT#0) OR (ServiceStartInterval <= DINT#0)) → coil normal ConfigFault.

## r8

Condition (Initialized AND MotorRunning AND NOT PrevMotorRunning) → coil normal StartEdge.

## r9

Condition (StartEdge AND (NOT StopOK OR NOT OverloadOK OR StartInhibit OR ConfigFault OR RestoreFault)) → coil set Alarm.

## r10

TON instance WindowHalf1: IN=(WindowOpen AND Initialized); PT=T#1800000ms. Read Q in a subsequent network.

## r11

TON instance WindowHalf2: IN=(WindowOpen AND WindowHalf1.Q AND Initialized); PT=T#1800000ms. Read Q in a subsequent network.

## r12

Condition (WindowOpen AND WindowHalf2.Q) → coil normal WindowDone.

## r13

EN = WindowDone; WindowStarts := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

Condition WindowDone → coil reset WindowOpen.

## r15

Condition (StartEdge AND NOT WindowOpen) → coil set WindowOpen.

## r16

EN = (StartEdge AND (TotalStarts < DINT#2147483647)); TotalStarts := LINT_TO_DINT((DINT_TO_LINT(TotalStarts) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = (StartEdge AND (StartsSinceService < DINT#2147483647)); StartsSinceService := LINT_TO_DINT((DINT_TO_LINT(StartsSinceService) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = (StartEdge AND (WindowStarts < INT#32767)); WindowStarts := LINT_TO_INT((INT_TO_LINT(WindowStarts) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

Condition (Initialized AND ServiceAck AND NOT PrevServiceAck AND AckAuthorized) → coil normal ServiceAckPulse.

## r20

EN = ServiceAckPulse; StartsSinceService := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

Condition (WindowOpen AND (WindowStarts >= MaxStartsPerHour)) → coil normal StartInhibit.

## r22

Condition (Initialized AND FaultAck AND NOT PrevFaultAck AND AckAuthorized) → coil normal FaultAckPulse.

## r23

Condition (FaultAckPulse AND StopOK AND OverloadOK AND NOT MotorRunning AND NOT StartInhibit AND NOT ConfigFault AND NOT RestoreFault) → coil reset Alarm.

## r24

Condition (StartsSinceService >= ServiceStartInterval) → coil normal ServiceDue.

## r25

Condition (Initialized AND StopOK AND OverloadOK AND NOT StartInhibit AND NOT ConfigFault AND NOT RestoreFault AND NOT Alarm) → coil normal StartPermit.

## r26

Condition MotorRunning → coil normal PrevMotorRunning.

## r27

Condition ServiceAck → coil normal PrevServiceAck.

## r28

Condition FaultAck → coil normal PrevFaultAck.

## r29

Condition NOT Initialized → coil set Initialized.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

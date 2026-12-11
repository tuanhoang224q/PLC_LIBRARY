# Siemens LAD mapping — Motor runtime hour meter and maintenance



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (RestoreReq AND NOT Initialized) → coil normal RestoreActive.

## r2

Condition (RestoreActive AND ((RestoreHours < DINT#0) OR (RestoreSinceService < DINT#0) OR (RestoreSeconds < INT#0) OR (RestoreSeconds > INT#3599))) → coil set RestoreFault.

## r3

EN = RestoreActive; Hours := LIMIT(DINT#0, RestoreHours, DINT#2147483647). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = RestoreActive; HoursSinceService := LIMIT(DINT#0, RestoreSinceService, DINT#2147483647). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = RestoreActive; Seconds := LIMIT(INT#0, RestoreSeconds, INT#3599). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

Condition (ServiceInterval <= DINT#0) → coil normal ConfigFault.

## r7

TON instance SecondTimer: IN=(MotorRunning AND Initialized AND NOT Tick); PT=T#1000ms. Read Q in a subsequent network.

## r8

Condition (SecondTimer.Q AND MotorRunning) → coil normal Tick.

## r9

Condition (Tick AND (Seconds >= INT#3599)) → coil normal Rollover.

## r10

EN = (Tick AND NOT Rollover); Seconds := LINT_TO_INT((INT_TO_LINT(Seconds) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = Rollover; Seconds := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = (Rollover AND (Hours < DINT#2147483647)); Hours := LINT_TO_DINT((DINT_TO_LINT(Hours) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (Rollover AND (HoursSinceService < DINT#2147483647)); HoursSinceService := LINT_TO_DINT((DINT_TO_LINT(HoursSinceService) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

Condition (Initialized AND ServiceAck AND NOT PrevServiceAck AND AckAuthorized) → coil normal AckPulse.

## r15

EN = AckPulse; HoursSinceService := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = (Initialized OR RestoreActive); Minutes := LINT_TO_INT((INT_TO_LINT(Seconds) / INT_TO_LINT(INT#60))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

Condition (HoursSinceService >= ServiceInterval) → coil normal ServiceDue.

## r18

Condition ServiceAck → coil normal PrevServiceAck.

## r19

Condition NOT Initialized → coil set Initialized.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

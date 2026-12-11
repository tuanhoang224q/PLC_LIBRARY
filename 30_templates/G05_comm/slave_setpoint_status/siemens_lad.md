# Siemens LAD mapping — slave setpoint status



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((SpRequest >= INT#0) AND (SpRequest <= INT#1000)) → coil normal InRange.

## r2

Condition (Enable AND Remote AND InRange) → coil normal Accept.

## r3

Condition (Enable AND Remote AND NOT InRange) → coil normal RejectRange.

## r4

Condition (Enable AND NOT Remote) → coil normal RejectLocal.

## r5

Condition (RejectRange OR RejectLocal) → coil normal SpReject.

## r6

EN = Accept; SpApplied := SpRequest. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = (Enable OR NOT Enable); StatusWord := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (Enable AND Running); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (Enable AND Fault); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (Enable AND Remote); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#4))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (Enable AND SpReject); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#8))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

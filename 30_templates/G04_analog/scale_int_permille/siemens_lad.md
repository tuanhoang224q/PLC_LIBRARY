# Siemens LAD mapping — scale_int_permille



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND (RawMax <= RawMin)) → coil set ConfigFault.

## r2

Condition (Enable AND (RawMax > RawMin)) → coil reset ConfigFault.

## r3

EN = Enable; RawWide := INT_TO_DINT(Raw). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = Enable; MinWide := INT_TO_DINT(RawMin). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = Enable; MaxWide := INT_TO_DINT(RawMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = Enable; Delta := LINT_TO_DINT((DINT_TO_LINT(RawWide) - DINT_TO_LINT(MinWide))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = Enable; Span := LINT_TO_DINT((DINT_TO_LINT(MaxWide) - DINT_TO_LINT(MinWide))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Numerator := LINT_TO_DINT((DINT_TO_LINT(Delta) * DINT_TO_LINT(DINT#1000))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Quotient := LINT_TO_DINT((DINT_TO_LINT(Numerator) / DINT_TO_LINT(Span))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Permille := LIMIT(DINT#0, Quotient, DINT#1000). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

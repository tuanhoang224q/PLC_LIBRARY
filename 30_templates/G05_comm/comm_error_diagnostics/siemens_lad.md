# Siemens LAD mapping — Standardized Modbus driver error diagnostics



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (ResetPB AND NOT ResetPrev) → coil normal ResetRise.

## r2

Condition ResetPB → coil normal ResetPrev.

## r3

Condition (DrvError AND NOT ErrorPrev) → coil normal ErrorRise.

## r4

Condition (DrvDone AND NOT DonePrev) → coil normal DoneRise.

## r5

Condition DrvError → coil normal ErrorPrev.

## r6

Condition DrvDone → coil normal DonePrev.

## r7

Condition (Enable AND NOT ResetRise AND ErrorRise AND NOT DrvDone) → coil normal CountEvent.

## r8

Condition (Enable AND NOT ResetRise AND DoneRise) → coil normal SuccessEvent.

## r9

EN = (AlarmN < INT#1); ClampedN := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (AlarmN > INT#10); ClampedN := INT#10. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = ((AlarmN >= INT#1) AND (AlarmN <= INT#10)); ClampedN := AlarmN. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

Condition (CountEvent AND (ErrClass >= INT#1) AND (ErrClass <= INT#4)) → coil normal IsException.

## r13

Condition (CountEvent AND (ErrClass = INT#10)) → coil normal IsTimeout.

## r14

Condition (CountEvent AND (ErrClass = INT#11)) → coil normal IsFrame.

## r15

Condition (CountEvent AND (ErrClass = INT#20)) → coil normal IsConfig.

## r16

Condition (CountEvent AND NOT IsException AND NOT IsTimeout AND NOT IsFrame AND NOT IsConfig) → coil normal IsUnknown.

## r17

EN = (CountEvent AND (TotalErrors < INT#32767)); TotalErrors := LINT_TO_INT((INT_TO_LINT(TotalErrors) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = (IsException AND (ExceptionCount < INT#32767)); ExceptionCount := LINT_TO_INT((INT_TO_LINT(ExceptionCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = (IsTimeout AND (TimeoutCount < INT#32767)); TimeoutCount := LINT_TO_INT((INT_TO_LINT(TimeoutCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = (IsFrame AND (FrameCount < INT#32767)); FrameCount := LINT_TO_INT((INT_TO_LINT(FrameCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = (IsConfig AND (ConfigCount < INT#32767)); ConfigCount := LINT_TO_INT((INT_TO_LINT(ConfigCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = (IsUnknown AND (UnknownCount < INT#32767)); UnknownCount := LINT_TO_INT((INT_TO_LINT(UnknownCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = (CountEvent AND (ConsecErr < INT#32767)); ConsecErr := LINT_TO_INT((INT_TO_LINT(ConsecErr) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = CountEvent; LastErrClass := ErrClass. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = SuccessEvent; ConsecErr := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

Condition (CountEvent AND (ConsecErr >= ClampedN)) → coil set CommAlarm.

## r27

Condition SuccessEvent → coil reset CommAlarm.

## r28

Condition IsConfig → coil set ConfigAlarm.

## r29

EN = ResetRise; TotalErrors := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = ResetRise; ExceptionCount := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = ResetRise; TimeoutCount := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = ResetRise; FrameCount := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

EN = ResetRise; ConfigCount := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

EN = ResetRise; UnknownCount := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = ResetRise; ConsecErr := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = ResetRise; LastErrClass := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

Condition ResetRise → coil reset CommAlarm.

## r38

Condition ResetRise → coil reset ConfigAlarm.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

# Siemens LAD mapping — vfd_control_word_builder



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT Off2Req AND NOT Off3Req) → coil normal Permissive.

## r2

Condition (RunReq AND NOT PrevRun) → coil normal StartEdge.

## r3

Condition NOT Permissive → coil reset RunLatched.

## r4

Condition NOT RunReq → coil reset RunLatched.

## r5

Condition (StartEdge AND Permissive) → coil set RunLatched.

## r6

Condition (DrvRun AND ((RevReq AND NOT PrevRev) OR (NOT RevReq AND PrevRev))) → coil normal DirectionChanged.

## r7

Condition DirectionChanged → coil reset RunLatched.

## r8

Condition (RunLatched AND Permissive) → coil normal DrvRun.

## r9

Condition (DrvRun AND RevReq) → coil normal DrvRev.

## r10

Condition (ResetReq AND NOT PrevReset) → coil normal AckEdge.

## r11

Condition (AckEdge AND NOT DrvRun AND NOT RunReq AND Enable AND StopOK AND CommOK) → coil normal FaultReset.

## r12

Condition (Enable AND StopOK AND CommOK AND NOT Off2Req) → coil normal Off2OK.

## r13

Condition (Enable AND StopOK AND CommOK AND NOT Off3Req) → coil normal Off3OK.

## r14

Condition DrvRun → coil normal OnBit.

## r15

Condition Permissive → coil normal EnableBit.

## r16

Condition DrvRev → coil normal DirBit.

## r17

EN = Always; FreqRef := LIMIT(INT#0, FreqMax, INT#5000). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = Always; FreqRef := LIMIT(INT#0, FreqCmd, FreqRef). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = NOT DrvRun; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = Always; WOn := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = OnBit; WOn := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = Always; WOff2 := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = Off2OK; WOff2 := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = Always; WOff3 := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = Off3OK; WOff3 := INT#4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = Always; WEnable := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

EN = EnableBit; WEnable := INT#8. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

EN = Always; WAck := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = FaultReset; WAck := INT#16. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = Always; WDir := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = DirBit; WDir := INT#32. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(WOn) + INT_TO_LINT(WOff2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WOff3))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WEnable))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WAck))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WDir))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

Condition RunReq → coil normal PrevRun.

## r38

Condition ResetReq → coil normal PrevReset.

## r39

Condition RevReq → coil normal PrevRev.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

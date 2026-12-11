# Siemens LAD mapping — vfd_status_word_decode



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

EN = Always; UnsignedStatus := INT_TO_DINT(StatusWord). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r2

EN = (UnsignedStatus < DINT#0); UnsignedStatus := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) + DINT_TO_LINT(DINT#65536))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r3

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Ready.

## r8

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Running.

## r13

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#4))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Fault.

## r18

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#8))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Warning.

## r23

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#16))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

Condition (CommOK AND (Remainder = DINT#1)) → coil normal AtSetpoint.

## r28

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#32))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit5.

## r33

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#64))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit6.

## r38

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#128))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r39

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r40

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r41

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r42

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit7.

## r43

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#256))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r44

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r45

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r46

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r47

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit8.

## r48

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#512))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r49

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r50

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r51

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r52

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit9.

## r53

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#1024))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r54

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r55

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r56

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r57

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit10.

## r58

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#2048))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r59

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r60

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r61

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r62

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit11.

## r63

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#4096))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r64

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r65

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r66

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r67

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit12.

## r68

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#8192))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r69

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r70

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r71

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r72

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit13.

## r73

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#16384))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r74

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r75

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r76

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r77

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit14.

## r78

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#32768))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r79

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r80

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r81

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r82

Condition (CommOK AND (Remainder = DINT#1)) → coil normal Bit15.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

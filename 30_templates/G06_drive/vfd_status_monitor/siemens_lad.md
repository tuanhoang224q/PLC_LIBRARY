# Siemens LAD mapping — VFD Frequency, Current, and Alarm Monitoring



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable OR NOT Enable) → coil normal Always.

## r2

Condition (Enable AND StopOK AND CommOK AND NOT DrvFault) → coil normal Healthy.

## r3

EN = Always; FreqOutHz := INT_TO_REAL(FreqOut). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = Always; FreqOutHz := (FreqOutHz / REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = Always; CurrentAmp := INT_TO_REAL(CurrentOut). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = Always; CurrentAmp := (CurrentAmp / REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = Always; FreqOutD := INT_TO_DINT(FreqOut). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = Always; FreqRefD := INT_TO_DINT(FreqRef). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = Always; Diff := LINT_TO_DINT((DINT_TO_LINT(FreqOutD) - DINT_TO_LINT(FreqRefD))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = Always; AbsDiff := Diff. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (Diff < DINT#0); AbsDiff := LINT_TO_DINT((DINT_TO_LINT(DINT#0) - DINT_TO_LINT(Diff))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

TON instance AtSpeedTimer: IN=(Healthy AND DrvRunning AND (AbsDiff < DINT#50)); PT=T#1000ms. Read Q in a subsequent network.

## r13

Condition (Healthy AND AtSpeedTimer.Q) → coil normal AtSpeed.

## r14

EN = Always; FreqRefReal := INT_TO_REAL(FreqRef). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = Always; FreqRefReal := (FreqRefReal / REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = Always; StallLimit := (FreqRefReal * REAL#0.2). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

Condition (Healthy AND DrvRunning AND (FreqRef > INT#0) AND (FreqOutHz < StallLimit)) → coil normal StallCondition.

## r18

TON instance StallTimer: IN=StallCondition; PT=T#5000ms. Read Q in a subsequent network.

## r19

Condition (Healthy AND DrvRunning AND (CurrentOut > INT#1000)) → coil normal OverCondition.

## r20

TON instance CurrentTimer: IN=OverCondition; PT=T#2000ms. Read Q in a subsequent network.

## r21

Condition (Ack AND NOT PrevAck) → coil normal AckEdge.

## r22

Condition Ack → coil normal PrevAck.

## r23

Condition StallTimer.Q → coil set StallAlarm.

## r24

Condition (AckEdge AND NOT StallCondition) → coil reset StallAlarm.

## r25

Condition CurrentTimer.Q → coil set OverCurrentWarn.

## r26

Condition (AckEdge AND NOT OverCondition) → coil reset OverCurrentWarn.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

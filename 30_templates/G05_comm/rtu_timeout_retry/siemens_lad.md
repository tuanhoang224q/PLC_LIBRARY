# Siemens LAD mapping — RTU master: watchdog timeout and three retries



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND Active AND DrvDone AND NOT DrvError) → coil normal Good.

## r2

Condition (Enable AND Active AND DrvError) → coil normal Bad.

## r3

TON instance Watchdog: IN=(Enable AND Active AND NOT DrvDone AND NOT DrvError); PT=T#500ms. Read Q in a subsequent network.

## r4

Condition (Enable AND Active AND Watchdog.Q AND NOT DrvDone AND NOT DrvError) → coil normal TimedOut.

## r5

Condition Bad → coil normal DriverFailure.

## r6

Condition TimedOut → coil normal AppTimeout.

## r7

Condition (Bad OR TimedOut) → coil normal FailEvent.

## r8

Condition (Good OR FailEvent) → coil normal Complete.

## r9

CTU instance Attempts: CU=FailEvent; R=(Good OR NOT Enable OR CommFault); PV=3. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r10

Condition (FailEvent AND Attempts.Q) → coil normal Trip.

## r11

Condition Trip → coil set CommFault.

## r12

Condition Good → coil set Recovered.

## r13

Condition Trip → coil reset Recovered.

## r14

Condition (Ack AND Recovered AND Enable) → coil reset CommFault.

## r15

Condition (Ack AND Recovered AND Enable) → coil reset Recovered.

## r16

Condition NOT Enable → coil reset Recovered.

## r17

Condition Good → coil set DataValid.

## r18

Condition FailEvent → coil reset DataValid.

## r19

Condition NOT Enable → coil reset DataValid.

## r20

EN = (FailEvent AND (FailureCount < INT#32767)); FailureCount := LINT_TO_INT((INT_TO_LINT(FailureCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = (Bad AND (DriverErrorCount < INT#32767)); DriverErrorCount := LINT_TO_INT((INT_TO_LINT(DriverErrorCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = (TimedOut AND (TimeoutCount < INT#32767)); TimeoutCount := LINT_TO_INT((INT_TO_LINT(TimeoutCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = Bad; LastErrCode := DrvErrCode. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = TimedOut; LastErrCode := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = Bad; LastFailure := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = TimedOut; LastFailure := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

Condition Complete → coil reset Active.

## r28

TON instance GapTimer: IN=(Enable AND Gap); PT=T#200ms. Read Q in a subsequent network.

## r29

Condition GapTimer.Q → coil reset Gap.

## r30

Condition Complete → coil set Gap.

## r31

Condition (Enable AND NOT Active AND NOT Gap AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError) → coil set Active.

## r32

Condition NOT Enable → coil reset Active.

## r33

Condition NOT Enable → coil reset Gap.

## r34

EN = Enable; ReqIndex := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

Condition (Enable AND Active) → coil normal DrvReq.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

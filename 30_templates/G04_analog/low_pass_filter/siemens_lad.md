# Siemens LAD mapping — First-order IIR low-pass filter using TON pulses



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance SampleTimer: IN=(Enable AND SignalValid AND NOT Reset AND NOT TimerDone); PT=T#100ms. Read Q in a subsequent network.

## r2

Condition SampleTimer.Q → coil normal TimerDone.

## r3

Condition (Enable AND SignalValid AND NOT Reset AND SampleTimer.Q) → coil normal SamplePulse.

## r4

Condition (Reset OR NOT Initialized) → coil normal InitNow.

## r5

EN = (InitNow AND SignalValid); Y := X. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = Enable; Alpha := AlphaRequest. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); Delta := (X - Y). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); WeightedDelta := (Alpha * Delta). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); Y := (Y + WeightedDelta). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

Condition (InitNow AND SignalValid) → coil set Initialized.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

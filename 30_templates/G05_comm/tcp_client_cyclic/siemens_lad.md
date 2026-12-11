# Siemens LAD mapping — Modbus TCP client cyclic read of holding registers



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition Enable → coil normal ConnReq.

## r2

Condition NOT Enable → coil normal DisconnectReq.

## r3

TON instance CycleTimer: IN=(Enable AND Connected AND NOT CycleReset); PT=T#500ms. Read Q in a subsequent network.

## r4

Condition CycleTimer.Q → coil normal CycleReset.

## r5

Condition (Enable AND Connected AND NOT DrvBusy AND CycleTimer.Q) → coil normal DrvReq.

## r6

Condition (DrvDone AND NOT DonePrev) → coil normal DoneRise.

## r7

Condition (DrvError AND NOT ErrorPrev) → coil normal ErrorRise.

## r8

Condition DrvDone → coil normal DonePrev.

## r9

Condition DrvError → coil normal ErrorPrev.

## r10

EN = (Enable AND DoneRise); AppData := DrvData. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (Enable AND ErrorRise AND (ErrorStreak < INT#3)); ErrorStreak := LINT_TO_INT((INT_TO_LINT(ErrorStreak) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = (Enable AND ErrorRise); LastError := DrvErrCode. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (Enable AND DoneRise); ErrorStreak := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = NOT Enable; ErrorStreak := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

Condition (Enable AND (ErrorStreak >= INT#3)) → coil normal LinkFault.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

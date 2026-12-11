# Siemens LAD mapping — Combine DINT from two Modbus RTU meter registers with selectable word order



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError AND NOT ReqPrev) → coil normal DrvReq.

## r2

Condition DrvReq → coil normal ReqPrev.

## r3

Condition (Enable AND DrvDone AND NOT DonePrev AND NOT DrvError) → coil normal DonePulse.

## r4

Condition DrvDone → coil normal DonePrev.

## r5

Condition DrvError → coil set CommFault.

## r6

Condition DonePulse → coil reset CommFault.

## r7

TON instance StaleTimer: IN=(Enable AND NOT DonePulse); PT=T#2000ms. Read Q in a subsequent network.

## r8

EN = (DonePulse AND NOT WordSwap); HiWord := RegHi. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (DonePulse AND NOT WordSwap); LoWord := RegLo. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (DonePulse AND WordSwap); HiWord := RegLo. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (DonePulse AND WordSwap); LoWord := RegHi. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = DonePulse; Hi32 := INT_TO_DINT(HiWord). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = DonePulse; Lo32 := INT_TO_DINT(LoWord). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = DonePulse; HiShift := LINT_TO_DINT((DINT_TO_LINT(Hi32) * DINT_TO_LINT(DINT#65536))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = DonePulse; UnsignedLo := Lo32. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = (DonePulse AND (LoWord < INT#0)); UnsignedLo := LINT_TO_DINT((DINT_TO_LINT(UnsignedLo) + DINT_TO_LINT(DINT#65536))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = DonePulse; Candidate := LINT_TO_DINT((DINT_TO_LINT(HiShift) + DINT_TO_LINT(UnsignedLo))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

Condition (DonePulse AND (NOT Valid OR (Candidate >= EnergyCount))) → coil normal Accept.

## r19

Condition (DonePulse AND Valid AND (Candidate < EnergyCount)) → coil set CounterRollback.

## r20

Condition Accept → coil reset CounterRollback.

## r21

EN = Accept; EnergyCount := Candidate. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

Condition Accept → coil set Valid.

## r23

EN = Accept; CountReal := DINT_TO_REAL(EnergyCount). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = Accept; EnergyKWh := (CountReal * REAL#0.01). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

Condition (NOT Enable OR NOT Valid OR StaleTimer.Q) → coil normal Stale.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

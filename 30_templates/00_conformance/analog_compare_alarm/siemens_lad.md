# Siemens LAD mapping — analog_compare_alarm



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND ((Level > REAL#100.0) OR (Count > DINT#100))) → coil normal GT.

## r2

Condition (Enable AND ((Level >= REAL#100.0) OR (Count >= DINT#100))) → coil normal GE.

## r3

Condition (Enable AND ((Level < REAL#100.0) OR (Count < DINT#100))) → coil normal LT.

## r4

Condition (Enable AND ((Level <= REAL#100.0) OR (Count <= DINT#100))) → coil normal LE.

## r5

Condition (Enable AND (Raw = INT#100)) → coil normal EQ.

## r6

Condition (Enable AND (Raw <> INT#100)) → coil normal NE.

## r7

EN = Enable; Clamp := Level. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (Enable AND (Clamp < REAL#0.0)); Clamp := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (Enable AND (Clamp > REAL#100.0)); Clamp := REAL#100.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

TON instance Timed: IN=(Level >= REAL#100.0); PT=T#100ms. Read Q in a subsequent network.

## r11

Condition Timed.Q → coil normal Done.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

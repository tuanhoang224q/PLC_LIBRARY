# Siemens LAD mapping — Select and load 4 recipes while the machine is stopped



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((RecipeNo < INT#1) OR (RecipeNo > INT#4)) → coil normal RecipeFault.

## r2

Condition (LoadReq AND NOT PrevLoadReq) → coil normal LoadPulse.

## r3

Condition (LoadPulse AND NOT MachineRunning AND NOT RecipeFault) → coil normal LoadAllowed.

## r4

EN = (LoadAllowed AND (RecipeNo = INT#1)); ActTemp := R1_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = (LoadAllowed AND (RecipeNo = INT#1)); ActMixTime := R1_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = (LoadAllowed AND (RecipeNo = INT#1)); ActSpeed := R1_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = (LoadAllowed AND (RecipeNo = INT#2)); ActTemp := R2_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (LoadAllowed AND (RecipeNo = INT#2)); ActMixTime := R2_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (LoadAllowed AND (RecipeNo = INT#2)); ActSpeed := R2_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (LoadAllowed AND (RecipeNo = INT#3)); ActTemp := R3_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (LoadAllowed AND (RecipeNo = INT#3)); ActMixTime := R3_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = (LoadAllowed AND (RecipeNo = INT#3)); ActSpeed := R3_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (LoadAllowed AND (RecipeNo = INT#4)); ActTemp := R4_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = (LoadAllowed AND (RecipeNo = INT#4)); ActMixTime := R4_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = (LoadAllowed AND (RecipeNo = INT#4)); ActSpeed := R4_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = LoadAllowed; LoadedNo := RecipeNo. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

Condition LoadAllowed → coil normal LoadDone.

## r18

Condition LoadReq → coil normal PrevLoadReq.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

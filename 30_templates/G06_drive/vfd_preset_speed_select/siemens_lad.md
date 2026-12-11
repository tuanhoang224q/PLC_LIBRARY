# Siemens LAD mapping — VFD four preset speed selection



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((Sel >= INT#1) AND (Sel <= INT#4)) → coil normal SelValid.

## r2

Condition NOT SelValid → coil normal SelFault.

## r3

Condition ((FreqMin >= REAL#0.0) AND (FreqMax >= FreqMin) AND (FreqMax <= REAL#300.0)) → coil normal BoundsOK.

## r4

Condition NOT BoundsOK → coil normal ConfigFault.

## r5

Condition (Enable AND StopOK AND OverloadOK AND CommOK AND NOT DrvFault AND BoundsOK) → coil normal Safe.

## r6

Condition (Safe AND NOT RunRequest) → coil set Armed.

## r7

Condition NOT Safe → coil reset Armed.

## r8

EN = (SelValid AND (Sel = INT#1)); SelectedHz := Preset1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (SelValid AND (Sel = INT#2)); SelectedHz := Preset2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (SelValid AND (Sel = INT#3)); SelectedHz := Preset3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (SelValid AND (Sel = INT#4)); SelectedHz := Preset4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = BoundsOK; ClampedHz := SelectedHz. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (BoundsOK AND (ClampedHz < FreqMin)); ClampedHz := FreqMin. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = (BoundsOK AND (ClampedHz > FreqMax)); ClampedHz := FreqMax. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = BoundsOK; HundredHz := (ClampedHz * REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = BoundsOK; FreqRef := DINT_TO_INT(TRUNC(HundredHz)). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = NOT BoundsOK; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

Condition (Safe AND Armed AND RunRequest) → coil normal DrvRun.

## r19

Condition (DrvRun AND NOT RunRequest) → coil normal DrvRev.

## r20

Condition (ResetReq AND NOT RunRequest AND CommOK AND Enable AND StopOK) → coil normal FaultReset.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

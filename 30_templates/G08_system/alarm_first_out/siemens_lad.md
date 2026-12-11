# Siemens LAD mapping — Four-source first-out trip alarm



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Reset AND NOT PrevReset) → coil normal ResetPulse.

## r2

Condition (StartBtn AND NOT PrevStart) → coil normal StartPulse.

## r3

Condition (NOT Src1 AND NOT Src2 AND NOT Src3 AND NOT Src4) → coil normal AllClear.

## r4

Condition (ResetPulse AND AllClear) → coil reset Active1.

## r5

Condition (ResetPulse AND AllClear) → coil reset FirstOut1.

## r6

Condition (ResetPulse AND AllClear) → coil reset Active2.

## r7

Condition (ResetPulse AND AllClear) → coil reset FirstOut2.

## r8

Condition (ResetPulse AND AllClear) → coil reset Active3.

## r9

Condition (ResetPulse AND AllClear) → coil reset FirstOut3.

## r10

Condition (ResetPulse AND AllClear) → coil reset Active4.

## r11

Condition (ResetPulse AND AllClear) → coil reset FirstOut4.

## r12

Condition (Src1 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut1.

## r13

Condition Src1 → coil set Active1.

## r14

Condition (Src2 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut2.

## r15

Condition Src2 → coil set Active2.

## r16

Condition (Src3 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut3.

## r17

Condition Src3 → coil set Active3.

## r18

Condition (Src4 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut4.

## r19

Condition Src4 → coil set Active4.

## r20

Condition (Active1 OR Active2 OR Active3 OR Active4) → coil normal AnyTrip.

## r21

Condition (NOT Active1 AND NOT Active2 AND NOT Active3 AND NOT Active4) → coil normal TripOK.

## r22

Condition ((MachineRun OR StartPulse) AND StopOK AND TripOK) → coil normal MachineRun.

## r23

EN = (StopOK OR NOT StopOK); FirstOutCode := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = FirstOut1; FirstOutCode := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = FirstOut2; FirstOutCode := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = FirstOut3; FirstOutCode := INT#3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

EN = FirstOut4; FirstOutCode := INT#4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

Condition Reset → coil normal PrevReset.

## r29

Condition StartBtn → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

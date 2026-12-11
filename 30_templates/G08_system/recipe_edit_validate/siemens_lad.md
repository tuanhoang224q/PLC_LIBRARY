# Siemens LAD mapping — Edit and validate three HMI recipes



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (SaveReq AND NOT PrevSaveReq) → coil normal SavePulse.

## r2

Condition (ReadReq AND NOT PrevReadReq) → coil normal ReadPulse.

## r3

Condition ((RecipeNo >= INT#1) AND (RecipeNo <= INT#3)) → coil normal RecipeValid.

## r4

Condition (ReadPulse AND RecipeValid) → coil normal ReadAllowed.

## r5

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_Temp := R1_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_MixTime := R1_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_Speed := R1_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_Temp := R2_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_MixTime := R2_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_Speed := R2_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_Temp := R3_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_MixTime := R3_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_Speed := R3_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = SavePulse; ErrorCode := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = (SavePulse AND (ErrorCode = INT#0) AND MachineRunning); ErrorCode := INT#5. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = (SavePulse AND (ErrorCode = INT#0) AND NOT EditEnable); ErrorCode := INT#4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = (SavePulse AND (ErrorCode = INT#0) AND NOT RecipeValid); ErrorCode := INT#6. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = (SavePulse AND (ErrorCode = INT#0) AND ReadPulse); ErrorCode := INT#7. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_Temp < INT#0) OR (Edit_Temp > INT#1500))); ErrorCode := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_MixTime < DINT#1) OR (Edit_MixTime > DINT#36000))); ErrorCode := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_Speed < INT#0) OR (Edit_Speed > INT#5000))); ErrorCode := INT#3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

Condition (SavePulse AND (ErrorCode = INT#0)) → coil normal SaveAllowed.

## r23

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_Temp := Edit_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_MixTime := Edit_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_Speed := Edit_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_Temp := Edit_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_MixTime := Edit_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_Speed := Edit_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_Temp := Edit_Temp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_MixTime := Edit_MixTime. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_Speed := Edit_Speed. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = SaveAllowed; SavedNo := RecipeNo. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

Condition (SaveAllowed AND NOT MachineRunning) → coil normal SaveDone.

## r34

Condition (SavePulse AND (ErrorCode <> INT#0)) → coil normal SaveReject.

## r35

Condition (ReadAllowed AND ReadReq) → coil normal ReadDone.

## r36

Condition SaveReq → coil normal PrevSaveReq.

## r37

Condition ReadReq → coil normal PrevReadReq.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

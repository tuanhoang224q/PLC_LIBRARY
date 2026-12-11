# Siemens LAD mapping — RTU master: round-robin poll of three requests



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND Active AND DrvDone AND NOT DrvError) → coil normal Good.

## r2

Condition (Enable AND Active AND DrvError) → coil normal Bad.

## r3

Condition (Good OR Bad) → coil normal Complete.

## r4

Condition (Good AND (ReqIndex = INT#1)) → coil set DataValid_1.

## r5

Condition (Bad AND (ReqIndex = INT#1)) → coil reset DataValid_1.

## r6

Condition NOT Enable → coil reset DataValid_1.

## r7

Condition (Good AND (ReqIndex = INT#2)) → coil set DataValid_2.

## r8

Condition (Bad AND (ReqIndex = INT#2)) → coil reset DataValid_2.

## r9

Condition NOT Enable → coil reset DataValid_2.

## r10

Condition (Good AND (ReqIndex = INT#3)) → coil set DataValid_3.

## r11

Condition (Bad AND (ReqIndex = INT#3)) → coil reset DataValid_3.

## r12

Condition NOT Enable → coil reset DataValid_3.

## r13

EN = (ReqIndex = INT#1); NextIndex := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

EN = (ReqIndex = INT#2); NextIndex := INT#3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = (ReqIndex = INT#3); NextIndex := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = Complete; ReqIndex := NextIndex. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

Condition Complete → coil reset Active.

## r18

TON instance GapTimer: IN=(Enable AND Gap); PT=T#200ms. Read Q in a subsequent network.

## r19

Condition GapTimer.Q → coil normal GapReady.

## r20

Condition GapReady → coil reset Gap.

## r21

Condition Complete → coil set Gap.

## r22

EN = (Enable AND (ReqIndex < INT#1)); ReqIndex := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

Condition (Enable AND NOT Active AND NOT Gap AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError) → coil set Active.

## r24

EN = NOT Enable; ReqIndex := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

Condition NOT Enable → coil reset Active.

## r26

Condition NOT Enable → coil reset Gap.

## r27

EN = (Enable AND (ReqIndex = INT#3)); WriteWord := Setpoint. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

Condition (Enable AND Active) → coil normal DrvReq.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

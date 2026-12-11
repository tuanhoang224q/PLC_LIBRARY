# Siemens LAD mapping — VFD Start/Stop and Reversing with Interlocking



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable OR NOT Enable) → coil normal Always.

## r2

Condition (Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT StopPB) → coil normal Healthy.

## r3

Condition (StartFwd AND NOT PrevFwd) → coil normal FwdEdge.

## r4

Condition (StartRev AND NOT PrevRev) → coil normal RevEdge.

## r5

Condition (ResetPB AND NOT PrevReset) → coil normal ResetEdge.

## r6

Condition StartFwd → coil normal PrevFwd.

## r7

Condition StartRev → coil normal PrevRev.

## r8

Condition ResetPB → coil normal PrevReset.

## r9

EN = Always; SpeedSafe := SpeedHz. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = (SpeedSafe < REAL#0.0); SpeedSafe := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (SpeedSafe > REAL#50.0); SpeedSafe := REAL#50.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

EN = Always; SpeedScaled := (SpeedSafe * REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = Always; FreqRef := DINT_TO_INT(TRUNC(SpeedScaled)). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

Condition (FreqOut <= INT#50) → coil normal ZeroSpeed.

## r15

Condition (Healthy AND ((RunFwd AND RevEdge) OR (RunRev AND FwdEdge))) → coil normal SwitchReq.

## r16

Condition NOT Healthy → coil reset PendingRev.

## r17

Condition NOT Healthy → coil reset PendingFwd.

## r18

Condition (Healthy AND RunFwd AND RevEdge) → coil set PendingRev.

## r19

Condition (Healthy AND RunRev AND FwdEdge) → coil set PendingFwd.

## r20

Condition (NOT Healthy OR SwitchReq OR PendingRev) → coil reset RunFwd.

## r21

Condition (NOT Healthy OR SwitchReq OR PendingFwd) → coil reset RunRev.

## r22

Condition (Healthy AND FwdEdge AND NOT RevEdge AND NOT RunRev AND NOT PendingRev AND NOT PendingFwd AND ZeroSpeed) → coil set RunFwd.

## r23

Condition (Healthy AND RevEdge AND NOT FwdEdge AND NOT RunFwd AND NOT PendingFwd AND NOT PendingRev AND ZeroSpeed) → coil set RunRev.

## r24

TON instance WaitZero: IN=(Healthy AND NOT RunFwd AND NOT RunRev AND ZeroSpeed AND (PendingFwd OR PendingRev)); PT=T#1000ms. Read Q in a subsequent network.

## r25

Condition (Healthy AND PendingFwd AND WaitZero.Q) → coil set RunFwd.

## r26

Condition (Healthy AND PendingRev AND WaitZero.Q) → coil set RunRev.

## r27

Condition WaitZero.Q → coil reset PendingFwd.

## r28

Condition WaitZero.Q → coil reset PendingRev.

## r29

Condition (Healthy AND (RunFwd OR RunRev)) → coil normal DrvRun.

## r30

Condition (DrvRun AND RunRev) → coil normal DrvRev.

## r31

Condition (ResetEdge AND NOT DrvRun AND StopOK AND CommOK AND NOT StopPB) → coil normal FaultReset.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

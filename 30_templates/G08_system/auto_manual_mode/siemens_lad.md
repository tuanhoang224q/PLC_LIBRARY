# Siemens LAD mapping — Off / Manual / Auto selection and controlled cycle stop



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (ModeOffBtn AND NOT PrevOff) → coil normal OffRise.

## r2

Condition (ModeManBtn AND NOT PrevMan) → coil normal ManRise.

## r3

Condition (ModeAutoBtn AND NOT PrevAuto) → coil normal AutoRise.

## r4

Condition (AutoStart AND NOT PrevStart) → coil normal StartRise.

## r5

TON instance StopWatch: IN=(CycleStop AND AutoCycleActive AND StopOK AND NOT Alarm AND NOT StopFault); PT=T#5000ms. Read Q in a subsequent network.

## r6

Condition StopWatch.Q → coil set StopFault.

## r7

Condition (StopFaultAck AND StopOK AND NOT Alarm AND ModeOff AND NOT AutoCycleActive AND NOT CycleStop) → coil reset StopFault.

## r8

Condition (StopOK AND NOT Alarm AND NOT StopFault) → coil normal SafeOK.

## r9

Condition (SafeOK AND AllHome) → coil normal AutoReady.

## r10

Condition (ModeAuto AND AutoCycleActive AND SafeOK AND (OffRise OR ManRise)) → coil normal StopRequest.

## r11

Condition StopRequest → coil set CycleStop.

## r12

Condition (OffRise OR NOT SafeOK) → coil reset PendingManual.

## r13

Condition (ManRise AND NOT OffRise AND ModeAuto AND AutoCycleActive AND SafeOK) → coil set PendingManual.

## r14

Condition (ModeAuto AND AutoCycleActive AND CycleStop AND CycleDone AND SafeOK) → coil normal StopComplete.

## r15

Condition (NOT SafeOK OR (OffRise AND (NOT ModeAuto OR NOT AutoCycleActive)) OR (StopComplete AND NOT PendingManual)) → coil normal ToOff.

## r16

Condition (SafeOK AND ((ManRise AND NOT OffRise AND (NOT ModeAuto OR NOT AutoCycleActive) AND NOT CycleStop) OR (StopComplete AND PendingManual))) → coil normal ToMan.

## r17

Condition (AutoReady AND AutoRise AND NOT OffRise AND NOT ManRise AND NOT CycleStop AND (NOT ModeAuto OR NOT AutoCycleActive)) → coil normal ToAuto.

## r18

Condition (AutoReady AND ModeAuto AND StartRise AND NOT AutoCycleActive AND NOT CycleStop AND NOT OffRise AND NOT ManRise AND NOT AutoRise AND NOT CycleDone) → coil normal StartPermit.

## r19

Condition (ToOff OR ToAuto) → coil reset ModeManual.

## r20

Condition (ToOff OR ToMan) → coil reset ModeAuto.

## r21

Condition ToMan → coil set ModeManual.

## r22

Condition ToAuto → coil set ModeAuto.

## r23

Condition (NOT ModeManual AND NOT ModeAuto) → coil normal ModeOff.

## r24

Condition StartPermit → coil set AutoCycleActive.

## r25

Condition (NOT SafeOK OR CycleDone OR NOT ModeAuto) → coil reset AutoCycleActive.

## r26

Condition (StopComplete OR NOT SafeOK OR NOT AutoCycleActive) → coil reset CycleStop.

## r27

Condition (StopComplete OR NOT SafeOK OR NOT AutoCycleActive) → coil reset PendingManual.

## r28

Condition (SafeOK AND ModeManual AND Motor1Man AND NOT Motor2Man) → coil normal Motor1Jog.

## r29

Condition (SafeOK AND ModeManual AND Motor2Man AND NOT Motor1Man) → coil normal Motor2Jog.

## r30

Condition (SafeOK AND ModeAuto AND AutoCycleActive AND Motor1AutoReq AND NOT Motor2AutoReq) → coil normal Motor1Run.

## r31

Condition (SafeOK AND ModeAuto AND AutoCycleActive AND Motor2AutoReq AND NOT Motor1AutoReq) → coil normal Motor2Run.

## r32

Condition (SafeOK AND ((Motor1Jog AND NOT Motor1Run) OR (Motor1Run AND NOT Motor1Jog)) AND NOT Motor2Jog AND NOT Motor2Run) → coil normal Motor1.

## r33

Condition (SafeOK AND ((Motor2Jog AND NOT Motor2Run) OR (Motor2Run AND NOT Motor2Jog)) AND NOT Motor1Jog AND NOT Motor1Run) → coil normal Motor2.

## r34

Condition ModeOffBtn → coil normal PrevOff.

## r35

Condition ModeManBtn → coil normal PrevMan.

## r36

Condition ModeAutoBtn → coil normal PrevAuto.

## r37

Condition AutoStart → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

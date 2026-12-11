# Siemens LAD mapping — Trash rack screen cleaner



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (SelHand AND NOT SelAuto) → coil normal HandMode.

## r2

Condition (SelAuto AND NOT SelHand) → coil normal AutoMode.

## r3

Condition (EStopOK AND StopOK AND BeltOverloadOK AND RakeOverloadOK) → coil normal Healthy.

## r4

Condition (ResetPB AND NOT PrevReset) → coil normal ResetRise.

## r5

Condition ResetPB → coil normal PrevReset.

## r6

Condition (StrokeSensor AND NOT PrevStroke) → coil normal StrokeRise.

## r7

Condition StrokeSensor → coil normal PrevStroke.

## r8

TON instance PickupTimer: IN=(BeltCmd AND NOT BeltFB); PT=T#5000ms. Read Q in a subsequent network.

## r9

TON instance NoPulseTimer: IN=(RakeCmd AND NOT StrokeRise); PT=T#20000ms. Read Q in a subsequent network.

## r10

TON instance RakeTimeout: IN=(RakePhase AND RakeCmd); PT=T#30000ms. Read Q in a subsequent network.

## r11

Condition (NOT EStopOK OR NOT BeltOverloadOK OR NOT RakeOverloadOK OR PickupTimer.Q OR NoPulseTimer.Q OR RakeTimeout.Q OR (RakeCmd AND NOT BeltFB)) → coil normal FaultCause.

## r12

Condition (ResetRise AND Healthy AND NOT SelAuto AND NOT SelHand AND NOT BeltFB) → coil normal ResetAllowed.

## r13

Condition (FaultCause OR (Fault AND NOT ResetAllowed)) → coil normal Fault.

## r14

Condition (Healthy AND NOT Fault AND NOT ResetPB AND (HandMode OR AutoMode)) → coil normal MasterEnable.

## r15

TON instance PreTimer: IN=(PrePhase AND BeltFB); PT=T#3000ms. Read Q in a subsequent network.

## r16

TON instance PostTimer: IN=PostPhase; PT=T#10000ms. Read Q in a subsequent network.

## r17

CTU instance StrokeCount: CU=(RakePhase AND RakeCmd AND StrokeRise); R=NOT RakePhase; PV=2. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r18

Condition (PostPhase AND PostTimer.Q AND AutoMode AND MasterEnable) → coil normal Finish.

## r19

CTU instance ClogCount: CU=(Finish AND DiffHigh); R=(NOT DiffHigh OR NOT AutoMode OR NOT MasterEnable); PV=4. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r20

Condition (ClogCount.Q OR (Clogged AND (NOT ResetAllowed OR DiffHigh))) → coil normal Clogged.

## r21

Condition (AutoMode AND MasterEnable AND NOT Clogged) → coil normal AutoPermit.

## r22

TON instance DiffTimer: IN=(AutoPermit AND DiffHigh); PT=T#5000ms. Read Q in a subsequent network.

## r23

TON instance IntervalTimer: IN=(AutoPermit AND NOT PrePhase AND NOT RakePhase AND NOT PostPhase); PT=T#30000ms. Read Q in a subsequent network.

## r24

Condition (AutoPermit AND NOT PrePhase AND NOT RakePhase AND NOT PostPhase AND (DiffTimer.Q OR IntervalTimer.Q)) → coil normal StartCycle.

## r25

Condition (PrePhase AND PreTimer.Q AND BeltFB) → coil normal ToRake.

## r26

Condition (RakePhase AND StrokeCount.Q) → coil normal ToPost.

## r27

Condition (AutoPermit AND (StartCycle OR (PrePhase AND NOT ToRake))) → coil normal PrePhase.

## r28

Condition (AutoPermit AND (ToRake OR (RakePhase AND NOT ToPost))) → coil normal RakePhase.

## r29

Condition (AutoPermit AND (ToPost OR (PostPhase AND NOT Finish))) → coil normal PostPhase.

## r30

Condition (HandMode AND MasterEnable AND (HandArmed OR (NOT HandBelt AND NOT HandRake))) → coil normal HandArmed.

## r31

Condition (MasterEnable AND (PrePhase OR RakePhase OR PostPhase OR (HandArmed AND HandBelt))) → coil normal BeltCmd.

## r32

Condition (MasterEnable AND BeltCmd AND BeltFB AND (RakePhase OR (HandArmed AND HandRake))) → coil normal RakeCmd.

## r33

Condition Fault → coil normal Horn.

## r34

Condition Fault → coil normal FaultLamp.

## r35

Condition Clogged → coil normal ClogAlarm.

## r36

Condition AutoMode → coil normal AutoLamp.

## r37

Condition HandMode → coil normal HandLamp.

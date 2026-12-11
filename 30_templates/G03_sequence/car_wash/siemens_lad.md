# Siemens LAD mapping — Drive-through car wash



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (NOT Idle AND NOT SoapFwd AND NOT Pause1 AND NOT RinseRev AND NOT Pause2 AND NOT DryFwd AND NOT Pause3 AND NOT ReturnRev AND NOT Complete) → coil set Idle.

## r2

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Condition StartPB → coil normal StartPrev.

## r4

Condition (SoapFwd OR Pause1 OR RinseRev OR Pause2 OR DryFwd OR Pause3 OR ReturnRev) → coil normal Active.

## r5

TON instance SoapFwdTimer: IN=(SoapFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Read Q in a subsequent network.

## r6

TON instance Pause1Timer: IN=(Pause1 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Read Q in a subsequent network.

## r7

TON instance RinseRevTimer: IN=(RinseRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Read Q in a subsequent network.

## r8

TON instance Pause2Timer: IN=(Pause2 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Read Q in a subsequent network.

## r9

TON instance DryFwdTimer: IN=(DryFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Read Q in a subsequent network.

## r10

TON instance Pause3Timer: IN=(Pause3 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Read Q in a subsequent network.

## r11

TON instance ReturnRevTimer: IN=(ReturnRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Read Q in a subsequent network.

## r12

Condition (((Active AND (NOT CarInPlace OR NOT OverloadOK)) OR (LimitHome AND LimitEnd) OR (SoapFwd AND SoapFwdTimer.Q AND NOT LimitEnd) OR (RinseRev AND RinseRevTimer.Q AND NOT LimitHome) OR (DryFwd AND DryFwdTimer.Q AND NOT LimitEnd) OR (ReturnRev AND ReturnRevTimer.Q AND NOT LimitHome)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT CarInPlace))) → coil normal Alarm.

## r13

Condition (NOT StopOK OR NOT OverloadOK OR NOT CarInPlace OR ResetPB OR Alarm) → coil normal Abort.

## r14

Condition (Idle AND (StartPulse AND LimitHome AND NOT LimitEnd) AND NOT Abort) → coil normal GoStart.

## r15

Condition (SoapFwd AND LimitEnd AND NOT Abort) → coil normal Go0.

## r16

Condition (Pause1 AND Pause1Timer.Q AND NOT Abort) → coil normal Go1.

## r17

Condition (RinseRev AND LimitHome AND NOT Abort) → coil normal Go2.

## r18

Condition (Pause2 AND Pause2Timer.Q AND NOT Abort) → coil normal Go3.

## r19

Condition (DryFwd AND LimitEnd AND NOT Abort) → coil normal Go4.

## r20

Condition (Pause3 AND Pause3Timer.Q AND NOT Abort) → coil normal Go5.

## r21

Condition (ReturnRev AND LimitHome AND NOT Abort) → coil normal Go6.

## r22

Condition GoStart → coil set SoapFwd.

## r23

Condition GoStart → coil reset Idle.

## r24

Condition Go0 → coil set Pause1.

## r25

Condition Go0 → coil reset SoapFwd.

## r26

Condition Go1 → coil set RinseRev.

## r27

Condition Go1 → coil reset Pause1.

## r28

Condition Go2 → coil set Pause2.

## r29

Condition Go2 → coil reset RinseRev.

## r30

Condition Go3 → coil set DryFwd.

## r31

Condition Go3 → coil reset Pause2.

## r32

Condition Go4 → coil set Pause3.

## r33

Condition Go4 → coil reset DryFwd.

## r34

Condition Go5 → coil set ReturnRev.

## r35

Condition Go5 → coil reset Pause3.

## r36

Condition Go6 → coil set Complete.

## r37

Condition Go6 → coil reset ReturnRev.

## r38

Condition Abort → coil set Idle.

## r39

Condition Abort → coil reset SoapFwd.

## r40

Condition Abort → coil reset Pause1.

## r41

Condition Abort → coil reset RinseRev.

## r42

Condition Abort → coil reset Pause2.

## r43

Condition Abort → coil reset DryFwd.

## r44

Condition Abort → coil reset Pause3.

## r45

Condition Abort → coil reset ReturnRev.

## r46

Condition Abort → coil reset Complete.

## r47

Condition ((SoapFwd OR DryFwd) AND NOT Abort AND NOT LimitEnd AND NOT GantryRev) → coil normal GantryFwd.

## r48

Condition ((RinseRev OR ReturnRev) AND NOT Abort AND NOT LimitHome AND NOT GantryFwd) → coil normal GantryRev.

## r49

Condition (SoapFwd AND GantryFwd AND NOT RinseWater) → coil normal SoapPump.

## r50

Condition (RinseRev AND GantryRev AND NOT SoapPump) → coil normal RinseWater.

## r51

Condition (DryFwd AND GantryFwd) → coil normal DryFan.

## r52

Condition (Complete AND NOT Abort) → coil normal Done.

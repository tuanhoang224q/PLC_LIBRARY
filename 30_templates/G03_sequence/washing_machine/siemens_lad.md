# Siemens LAD mapping — Simple washing machine



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (NOT Idle AND NOT Fill AND NOT WashFwd AND NOT PauseFwd AND NOT WashRev AND NOT PauseRev AND NOT Drain AND NOT Spinning AND NOT Complete) → coil set Idle.

## r2

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Condition StartPB → coil normal StartPrev.

## r4

Condition (Fill OR WashFwd OR PauseFwd OR WashRev OR PauseRev OR Drain OR Spinning) → coil normal Active.

## r5

TON instance FillTimer: IN=(Fill AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#30000ms. Read Q in a subsequent network.

## r6

TON instance FwdTimer: IN=(WashFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#5000ms. Read Q in a subsequent network.

## r7

TON instance PauseFwdTimer: IN=(PauseFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Read Q in a subsequent network.

## r8

TON instance RevTimer: IN=(WashRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#5000ms. Read Q in a subsequent network.

## r9

TON instance PauseRevTimer: IN=(PauseRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Read Q in a subsequent network.

## r10

TON instance DrainTimer: IN=(Drain AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#30000ms. Read Q in a subsequent network.

## r11

TON instance SpinTimer: IN=(Spinning AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#10000ms. Read Q in a subsequent network.

## r12

Condition (((Active AND (NOT DoorClosed OR NOT OverloadOK)) OR (LevelFull AND LevelEmpty) OR (Fill AND FillTimer.Q AND NOT LevelFull) OR (Drain AND DrainTimer.Q AND NOT LevelEmpty) OR (Spinning AND NOT LevelEmpty)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT DoorClosed))) → coil normal Alarm.

## r13

Condition (NOT StopOK OR NOT OverloadOK OR NOT DoorClosed OR ResetPB OR Alarm) → coil normal Abort.

## r14

CTU instance WashCount: CU=(PauseRev AND PauseRevTimer.Q AND NOT Abort); R=(Idle OR Abort); PV=3. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r15

Condition (Idle AND StartPulse AND NOT Abort) → coil normal GoStart.

## r16

Condition (Fill AND LevelFull AND NOT Abort) → coil normal Go0.

## r17

Condition (WashFwd AND FwdTimer.Q AND NOT Abort) → coil normal Go1.

## r18

Condition (PauseFwd AND PauseFwdTimer.Q AND NOT Abort) → coil normal Go2.

## r19

Condition (WashRev AND RevTimer.Q AND NOT Abort) → coil normal Go3.

## r20

Condition (PauseRev AND (PauseRevTimer.Q AND NOT WashCount.Q) AND NOT Abort) → coil normal Go4.

## r21

Condition (PauseRev AND (PauseRevTimer.Q AND WashCount.Q) AND NOT Abort) → coil normal Go5.

## r22

Condition (Drain AND LevelEmpty AND NOT Abort) → coil normal Go6.

## r23

Condition (Spinning AND SpinTimer.Q AND NOT Abort) → coil normal Go7.

## r24

Condition GoStart → coil set Fill.

## r25

Condition GoStart → coil reset Idle.

## r26

Condition Go0 → coil set WashFwd.

## r27

Condition Go0 → coil reset Fill.

## r28

Condition Go1 → coil set PauseFwd.

## r29

Condition Go1 → coil reset WashFwd.

## r30

Condition Go2 → coil set WashRev.

## r31

Condition Go2 → coil reset PauseFwd.

## r32

Condition Go3 → coil set PauseRev.

## r33

Condition Go3 → coil reset WashRev.

## r34

Condition Go4 → coil set WashFwd.

## r35

Condition Go4 → coil reset PauseRev.

## r36

Condition Go5 → coil set Drain.

## r37

Condition Go5 → coil reset PauseRev.

## r38

Condition Go6 → coil set Spinning.

## r39

Condition Go6 → coil reset Drain.

## r40

Condition Go7 → coil set Complete.

## r41

Condition Go7 → coil reset Spinning.

## r42

Condition Abort → coil set Idle.

## r43

Condition Abort → coil reset Fill.

## r44

Condition Abort → coil reset WashFwd.

## r45

Condition Abort → coil reset PauseFwd.

## r46

Condition Abort → coil reset WashRev.

## r47

Condition Abort → coil reset PauseRev.

## r48

Condition Abort → coil reset Drain.

## r49

Condition Abort → coil reset Spinning.

## r50

Condition Abort → coil reset Complete.

## r51

Condition (Fill AND NOT Abort AND NOT LevelFull AND NOT DrainValve) → coil normal FillValve.

## r52

Condition (Drain AND NOT Abort AND NOT LevelEmpty AND NOT FillValve) → coil normal DrainValve.

## r53

Condition (WashFwd AND NOT Abort AND NOT MotorRev AND NOT Spin) → coil normal MotorFwd.

## r54

Condition (WashRev AND NOT Abort AND NOT MotorFwd AND NOT Spin) → coil normal MotorRev.

## r55

Condition (Spinning AND NOT Abort AND LevelEmpty AND NOT FillValve AND NOT MotorFwd AND NOT MotorRev) → coil normal Spin.

## r56

Condition (NOT Idle AND NOT Complete AND NOT Abort) → coil normal DoorLock.

## r57

Condition (Complete AND NOT Abort) → coil normal Done.

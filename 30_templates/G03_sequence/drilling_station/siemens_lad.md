# Siemens LAD mapping — Drilling station – clamping – drilling – dwell – lifting – release – counting



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition NOT Initialized → coil set Idle.

## r2

Condition (StartPB AND NOT StartPrev AND Initialized) → coil normal StartPulse.

## r3

Condition StartPB → coil normal StartPrev.

## r4

Condition (ResetPB AND NOT ResetPrev AND Initialized) → coil normal ResetPulse.

## r5

Condition ResetPB → coil normal ResetPrev.

## r6

Condition (StopOK AND OverloadOK) → coil normal Healthy.

## r7

TON instance StepClampTimer: IN=(StepClamp AND Healthy); PT=T#8000ms. Read Q in a subsequent network.

## r8

TON instance StepDownTimer: IN=(StepDown AND Healthy); PT=T#8000ms. Read Q in a subsequent network.

## r9

TON instance StepUpTimer: IN=(StepUp AND Healthy); PT=T#8000ms. Read Q in a subsequent network.

## r10

TON instance StepReleaseTimer: IN=(StepRelease AND Healthy); PT=T#8000ms. Read Q in a subsequent network.

## r11

TON instance StepRecoverTimer: IN=(StepRecover AND Healthy); PT=T#8000ms. Read Q in a subsequent network.

## r12

TON instance DwellTimer: IN=(StepDwell AND Healthy); PT=T#1000ms. Read Q in a subsequent network.

## r13

Condition (StepClampTimer.Q OR StepDownTimer.Q OR StepUpTimer.Q OR StepReleaseTimer.Q OR StepRecoverTimer.Q) → coil normal Timeout.

## r14

Condition ((StepDown OR StepDwell OR StepUp) AND NOT ClampedSensor) → coil normal LostClamp.

## r15

Condition (TopPosition AND DepthReached) → coil normal SensorFault.

## r16

Condition (LostClamp AND Healthy AND PartPresent AND NOT Alarm AND NOT Timeout AND NOT SensorFault) → coil normal EnterRecovery.

## r17

Condition (ResetPulse AND Idle AND Healthy AND TopPosition AND NOT ClampedSensor AND NOT DepthReached AND NOT StartPB) → coil reset Alarm.

## r18

Condition (Timeout OR LostClamp OR SensorFault OR NOT OverloadOK OR ((StepClamp OR StepDown OR StepDwell OR StepUp OR StepRecover) AND NOT PartPresent)) → coil set Alarm.

## r19

Condition (Healthy AND NOT Alarm) → coil normal Enabled.

## r20

Condition (Idle AND Enabled AND (StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached) AND NOT ResetPB) → coil normal Go1.

## r21

Condition (StepClamp AND Enabled AND (ClampedSensor AND PartPresent)) → coil normal Go2.

## r22

Condition (StepDown AND Enabled AND DepthReached) → coil normal Go3.

## r23

Condition (StepDwell AND Enabled AND DwellTimer.Q) → coil normal Go4.

## r24

Condition (StepUp AND Enabled AND TopPosition) → coil normal Go5.

## r25

Condition (StepRelease AND Enabled AND NOT ClampedSensor) → coil normal Go6.

## r26

Condition (StepDone AND Enabled AND NOT PartPresent) → coil normal Go7.

## r27

Condition (StepRecover AND Healthy AND TopPosition) → coil normal Go8.

## r28

Condition Go6 → coil normal CountPulse.

## r29

CTU instance ProductCount: CU=CountPulse; R=(CountResetPB AND (Idle OR StepDone) AND NOT StartPB); PV=3. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r30

Condition Go1 → coil set StepClamp.

## r31

Condition Go1 → coil reset Idle.

## r32

Condition Go2 → coil set StepDown.

## r33

Condition Go2 → coil reset StepClamp.

## r34

Condition Go3 → coil set StepDwell.

## r35

Condition Go3 → coil reset StepDown.

## r36

Condition Go4 → coil set StepUp.

## r37

Condition Go4 → coil reset StepDwell.

## r38

Condition Go5 → coil set StepRelease.

## r39

Condition Go5 → coil reset StepUp.

## r40

Condition Go6 → coil set StepDone.

## r41

Condition Go6 → coil reset StepRelease.

## r42

Condition Go7 → coil set Idle.

## r43

Condition Go7 → coil reset StepDone.

## r44

Condition Go8 → coil set Idle.

## r45

Condition Go8 → coil reset StepRecover.

## r46

Condition EnterRecovery → coil set StepRecover.

## r47

Condition EnterRecovery → coil reset Idle.

## r48

Condition EnterRecovery → coil reset StepClamp.

## r49

Condition EnterRecovery → coil reset StepDown.

## r50

Condition EnterRecovery → coil reset StepDwell.

## r51

Condition EnterRecovery → coil reset StepUp.

## r52

Condition EnterRecovery → coil reset StepRelease.

## r53

Condition EnterRecovery → coil reset StepDone.

## r54

Condition (NOT Healthy OR Timeout OR SensorFault OR (Alarm AND NOT EnterRecovery AND NOT StepRecover) OR (StepRecover AND NOT PartPresent)) → coil normal Abort.

## r55

Condition Abort → coil set Idle.

## r56

Condition Abort → coil reset StepClamp.

## r57

Condition Abort → coil reset StepDown.

## r58

Condition Abort → coil reset StepDwell.

## r59

Condition Abort → coil reset StepUp.

## r60

Condition Abort → coil reset StepRelease.

## r61

Condition Abort → coil reset StepDone.

## r62

Condition Abort → coil reset StepRecover.

## r63

Condition (Healthy AND NOT Alarm AND (StepClamp OR StepDown OR StepDwell OR StepUp)) → coil normal Clamp.

## r64

Condition (Healthy AND NOT Alarm AND ClampedSensor AND (StepDown OR StepDwell OR StepUp)) → coil normal DrillMotor.

## r65

Condition (Healthy AND NOT Alarm AND StepDown AND Clamp AND ClampedSensor AND DrillMotor AND NOT DrillUp) → coil normal DrillDown.

## r66

Condition (Healthy AND ((StepUp AND NOT Alarm) OR (StepRecover AND NOT TopPosition)) AND NOT DrillDown) → coil normal DrillUp.

## r67

Condition StepDone → coil normal Done.

## r68

Condition ProductCount.Q → coil normal BatchFull.

## r69

Condition (Initialized OR NOT Initialized) → coil normal Initialized.

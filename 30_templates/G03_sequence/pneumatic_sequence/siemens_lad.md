# Siemens LAD mapping — Two-cylinder sequence A+ B+ B− A−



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

Condition (StopOK AND PressureOK) → coil normal Healthy.

## r7

TON instance StepAExtTimer: IN=(StepAExt AND Healthy); PT=T#5000ms. Read Q in a subsequent network.

## r8

TON instance StepBExtTimer: IN=(StepBExt AND Healthy); PT=T#5000ms. Read Q in a subsequent network.

## r9

TON instance StepBRetTimer: IN=(StepBRet AND Healthy); PT=T#5000ms. Read Q in a subsequent network.

## r10

TON instance StepARetTimer: IN=(StepARet AND Healthy); PT=T#5000ms. Read Q in a subsequent network.

## r11

Condition ((a0 AND a1) OR (b0 AND b1)) → coil normal SensorFault.

## r12

Condition (StepAExtTimer.Q OR StepBExtTimer.Q OR StepBRetTimer.Q OR StepARetTimer.Q) → coil normal Timeout.

## r13

Condition (ResetPulse AND Idle AND Healthy AND a0 AND b0 AND NOT SensorFault AND NOT StartPB) → coil reset Alarm.

## r14

Condition (Timeout OR SensorFault OR NOT PressureOK) → coil set Alarm.

## r15

Condition (Healthy AND NOT Alarm) → coil normal Enabled.

## r16

Condition (Idle AND Enabled AND (StartPulse AND a0 AND b0) AND NOT ResetPB) → coil normal Go1.

## r17

Condition (StepAExt AND Enabled AND a1) → coil normal Go2.

## r18

Condition (StepBExt AND Enabled AND b1) → coil normal Go3.

## r19

Condition (StepBRet AND Enabled AND b0) → coil normal Go4.

## r20

Condition (StepARet AND Enabled AND (a0 AND b0 AND CycleMode)) → coil normal Go5.

## r21

Condition (StepARet AND Enabled AND (a0 AND b0 AND NOT CycleMode)) → coil normal Go6.

## r22

Condition Go1 → coil set StepAExt.

## r23

Condition Go1 → coil reset Idle.

## r24

Condition Go2 → coil set StepBExt.

## r25

Condition Go2 → coil reset StepAExt.

## r26

Condition Go3 → coil set StepBRet.

## r27

Condition Go3 → coil reset StepBExt.

## r28

Condition Go4 → coil set StepARet.

## r29

Condition Go4 → coil reset StepBRet.

## r30

Condition Go5 → coil set StepAExt.

## r31

Condition Go5 → coil reset StepARet.

## r32

Condition Go6 → coil set Idle.

## r33

Condition Go6 → coil reset StepARet.

## r34

Condition (NOT Healthy OR Alarm) → coil normal Abort.

## r35

Condition Abort → coil set Idle.

## r36

Condition Abort → coil reset StepAExt.

## r37

Condition Abort → coil reset StepBExt.

## r38

Condition Abort → coil reset StepBRet.

## r39

Condition Abort → coil reset StepARet.

## r40

Condition (Healthy AND NOT Alarm AND StepAExt AND NOT A_Ret) → coil normal A_Ext.

## r41

Condition (Healthy AND NOT Alarm AND StepARet AND NOT A_Ext) → coil normal A_Ret.

## r42

Condition (Healthy AND NOT Alarm AND StepBExt AND NOT B_Ret) → coil normal B_Ext.

## r43

Condition (Healthy AND NOT Alarm AND StepBRet AND NOT B_Ext) → coil normal B_Ret.

## r44

Condition (Initialized OR NOT Initialized) → coil normal Initialized.

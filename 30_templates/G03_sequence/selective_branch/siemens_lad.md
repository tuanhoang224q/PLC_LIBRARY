# Siemens LAD mapping — Selective branching and merging



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (ResetPB AND NOT ResetPrev) → coil normal ResetPulse.

## r4

Condition ResetPB → coil normal ResetPrev.

## r5

Condition (NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish) → coil set Idle.

## r6

Condition (ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB) → coil reset Alarm.

## r7

TON instance StartTimer: IN=(StartStep AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#1000ms. Read Q in a subsequent network.

## r8

TON instance A1Timer: IN=(A1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Read Q in a subsequent network.

## r9

TON instance A2Timer: IN=(A2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Read Q in a subsequent network.

## r10

TON instance B1Timer: IN=(B1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#4000ms. Read Q in a subsequent network.

## r11

TON instance FinishTimer: IN=(Finish AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#1000ms. Read Q in a subsequent network.

## r12

Condition NOT OverloadOK → coil set Alarm.

## r13

Condition (StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r14

Condition NOT Permit → coil normal Abort.

## r15

Condition (Permit AND Idle AND StartPulse) → coil normal GoStart.

## r16

Condition (Permit AND StartStep AND (StartTimer.Q AND RecipeA)) → coil normal ChooseA.

## r17

Condition (Permit AND StartStep AND (StartTimer.Q AND NOT RecipeA)) → coil normal ChooseB.

## r18

Condition (Permit AND A1 AND A1Timer.Q) → coil normal GoA2.

## r19

Condition (Permit AND A2 AND A2Timer.Q) → coil normal AJoin.

## r20

Condition (Permit AND B1 AND B1Timer.Q) → coil normal BJoin.

## r21

Condition (Permit AND Finish AND FinishTimer.Q) → coil normal GoIdle.

## r22

Condition GoStart → coil set StartStep.

## r23

Condition GoStart → coil reset Idle.

## r24

Condition ChooseA → coil set A1.

## r25

Condition ChooseA → coil reset StartStep.

## r26

Condition ChooseB → coil set B1.

## r27

Condition ChooseB → coil reset StartStep.

## r28

Condition GoA2 → coil set A2.

## r29

Condition GoA2 → coil reset A1.

## r30

Condition AJoin → coil set Finish.

## r31

Condition AJoin → coil reset A2.

## r32

Condition BJoin → coil set Finish.

## r33

Condition BJoin → coil reset B1.

## r34

Condition GoIdle → coil set Idle.

## r35

Condition GoIdle → coil reset Finish.

## r36

Condition Abort → coil reset StartStep.

## r37

Condition Abort → coil reset A1.

## r38

Condition Abort → coil reset A2.

## r39

Condition Abort → coil reset B1.

## r40

Condition Abort → coil reset Finish.

## r41

Condition Abort → coil set Idle.

## r42

Condition (Permit AND StartStep AND NOT Idle AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish) → coil normal OutStart.

## r43

Condition (Permit AND A1 AND NOT Idle AND NOT StartStep AND NOT A2 AND NOT B1 AND NOT Finish) → coil normal OutA1.

## r44

Condition (Permit AND A2 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT B1 AND NOT Finish) → coil normal OutA2.

## r45

Condition (Permit AND B1 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT Finish) → coil normal OutB1.

## r46

Condition (Permit AND Finish AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1) → coil normal OutFinish.

## r47

Condition (Permit AND (StartStep OR A1 OR A2 OR B1 OR Finish)) → coil normal Running.

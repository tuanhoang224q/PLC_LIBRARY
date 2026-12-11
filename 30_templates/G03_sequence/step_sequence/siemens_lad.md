# Siemens LAD mapping — Four-step sequential state machine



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

Condition (NOT Idle AND NOT S1 AND NOT S2 AND NOT S3 AND NOT S4) → coil set Idle.

## r6

Condition (ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB) → coil reset Alarm.

## r7

TON instance S2Timer: IN=(S2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#3000ms. Read Q in a subsequent network.

## r8

TON instance S4Timer: IN=(S4 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Read Q in a subsequent network.

## r9

TON instance Wait1Timeout: IN=(S1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#10000ms. Read Q in a subsequent network.

## r10

TON instance Wait3Timeout: IN=(S3 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#10000ms. Read Q in a subsequent network.

## r11

Condition (NOT OverloadOK OR Wait1Timeout.Q OR Wait3Timeout.Q) → coil set Alarm.

## r12

Condition (StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r13

Condition NOT Permit → coil normal Abort.

## r14

Condition (Permit AND Idle AND StartPulse) → coil normal GoStart.

## r15

Condition (Permit AND S1 AND Done1) → coil normal Go12.

## r16

Condition (Permit AND S2 AND S2Timer.Q) → coil normal Go23.

## r17

Condition (Permit AND S3 AND Done3) → coil normal Go34.

## r18

Condition (Permit AND S4 AND (S4Timer.Q AND CycleMode)) → coil normal Go41.

## r19

Condition (Permit AND S4 AND (S4Timer.Q AND NOT CycleMode)) → coil normal Go40.

## r20

Condition GoStart → coil set S1.

## r21

Condition GoStart → coil reset Idle.

## r22

Condition Go12 → coil set S2.

## r23

Condition Go12 → coil reset S1.

## r24

Condition Go23 → coil set S3.

## r25

Condition Go23 → coil reset S2.

## r26

Condition Go34 → coil set S4.

## r27

Condition Go34 → coil reset S3.

## r28

Condition Go41 → coil set S1.

## r29

Condition Go41 → coil reset S4.

## r30

Condition Go40 → coil set Idle.

## r31

Condition Go40 → coil reset S4.

## r32

Condition Abort → coil reset S1.

## r33

Condition Abort → coil reset S2.

## r34

Condition Abort → coil reset S3.

## r35

Condition Abort → coil reset S4.

## r36

Condition Abort → coil set Idle.

## r37

Condition (Permit AND S1 AND NOT Idle AND NOT S2 AND NOT S3 AND NOT S4) → coil normal Out1.

## r38

Condition (Permit AND S2 AND NOT Idle AND NOT S1 AND NOT S3 AND NOT S4) → coil normal Out2.

## r39

Condition (Permit AND S3 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S4) → coil normal Out3.

## r40

Condition (Permit AND S4 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S3) → coil normal Out4.

## r41

Condition (Permit AND (S1 OR S2 OR S3 OR S4)) → coil normal Running.

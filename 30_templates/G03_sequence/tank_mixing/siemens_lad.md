# Siemens LAD mapping — Mixing two liquids



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (NOT Idle AND NOT FillA AND NOT FillB AND NOT Mix AND NOT Drain AND NOT Tail) → coil set Idle.

## r2

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Condition StartPB → coil normal StartPrev.

## r4

TON instance FillATimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (FillA AND NOT LevelMid)); PT=T#30000ms. Read Q in a subsequent network.

## r5

TON instance FillBTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (FillB AND NOT LevelHigh)); PT=T#30000ms. Read Q in a subsequent network.

## r6

TON instance MixTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND Mix); PT=T#10000ms. Read Q in a subsequent network.

## r7

TON instance DrainTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow)); PT=T#30000ms. Read Q in a subsequent network.

## r8

TON instance TailTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Tail AND NOT LevelLow)); PT=T#2000ms. Read Q in a subsequent network.

## r9

Condition (NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR FillATimer.Q OR FillBTimer.Q OR DrainTimer.Q OR (Mix AND NOT LevelLow)) → coil normal Fault.

## r10

Condition (Fault OR (Alarm AND NOT ResetPB)) → coil normal Alarm.

## r11

Condition (StopOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r12

Condition (NOT StopOK OR Alarm OR ResetPB) → coil normal Abort.

## r13

Condition (Permit AND Idle AND StartPulse) → coil normal Tr0.

## r14

Condition (Permit AND FillA AND LevelMid) → coil normal Tr1.

## r15

Condition (Permit AND FillB AND LevelHigh) → coil normal Tr2.

## r16

Condition (Permit AND Mix AND MixTimer.Q) → coil normal Tr3.

## r17

Condition (Permit AND Drain AND NOT LevelLow) → coil normal Tr4.

## r18

Condition (Permit AND Tail AND (TailTimer.Q AND NOT CycleMode)) → coil normal Tr5.

## r19

Condition (Permit AND Tail AND (TailTimer.Q AND CycleMode)) → coil normal Tr6.

## r20

Condition Tr0 → coil set FillA.

## r21

Condition Tr0 → coil reset Idle.

## r22

Condition Tr1 → coil set FillB.

## r23

Condition Tr1 → coil reset FillA.

## r24

Condition Tr2 → coil set Mix.

## r25

Condition Tr2 → coil reset FillB.

## r26

Condition Tr3 → coil set Drain.

## r27

Condition Tr3 → coil reset Mix.

## r28

Condition Tr4 → coil set Tail.

## r29

Condition Tr4 → coil reset Drain.

## r30

Condition Tr5 → coil set Idle.

## r31

Condition Tr5 → coil reset Tail.

## r32

Condition Tr6 → coil set FillA.

## r33

Condition Tr6 → coil reset Tail.

## r34

Condition Abort → coil reset FillA.

## r35

Condition Abort → coil reset FillB.

## r36

Condition Abort → coil reset Mix.

## r37

Condition Abort → coil reset Drain.

## r38

Condition Abort → coil reset Tail.

## r39

Condition Abort → coil set Idle.

## r40

Condition (Permit AND FillA AND NOT LevelMid AND NOT ValveB AND NOT ValveDrain) → coil normal ValveA.

## r41

Condition (Permit AND FillB AND NOT LevelHigh AND NOT ValveA AND NOT ValveDrain) → coil normal ValveB.

## r42

Condition (Permit AND Mix AND LevelLow) → coil normal Mixer.

## r43

Condition (Permit AND (Drain OR Tail) AND NOT ValveA AND NOT ValveB) → coil normal ValveDrain.

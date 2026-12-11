# Siemens LAD mapping — Tank heating and mixing



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (NOT Idle AND NOT Fill AND NOT Heat AND NOT Hold AND NOT Drain) → coil set Idle.

## r2

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Condition StartPB → coil normal StartPrev.

## r4

TON instance FillTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Fill AND NOT LevelHigh)); PT=T#30000ms. Read Q in a subsequent network.

## r5

TON instance HeatTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Heat AND NOT TempReached)); PT=T#60000ms. Read Q in a subsequent network.

## r6

TON instance HoldTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND Hold); PT=T#15000ms. Read Q in a subsequent network.

## r7

TON instance DrainTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow)); PT=T#30000ms. Read Q in a subsequent network.

## r8

Condition (NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR NOT OverTempOK OR FillTimer.Q OR HeatTimer.Q OR DrainTimer.Q OR ((Heat OR Hold) AND NOT LevelMid)) → coil normal Fault.

## r9

Condition (Fault OR (Alarm AND NOT ResetPB)) → coil normal Alarm.

## r10

Condition (StopOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r11

Condition (NOT StopOK OR Alarm OR ResetPB) → coil normal Abort.

## r12

Condition (Permit AND Idle AND StartPulse) → coil normal Tr0.

## r13

Condition (Permit AND Fill AND LevelHigh) → coil normal Tr1.

## r14

Condition (Permit AND Heat AND TempReached) → coil normal Tr2.

## r15

Condition (Permit AND Hold AND HoldTimer.Q) → coil normal Tr3.

## r16

Condition (Permit AND Drain AND NOT LevelLow) → coil normal Tr4.

## r17

Condition Tr0 → coil set Fill.

## r18

Condition Tr0 → coil reset Idle.

## r19

Condition Tr1 → coil set Heat.

## r20

Condition Tr1 → coil reset Fill.

## r21

Condition Tr2 → coil set Hold.

## r22

Condition Tr2 → coil reset Heat.

## r23

Condition Tr3 → coil set Drain.

## r24

Condition Tr3 → coil reset Hold.

## r25

Condition Tr4 → coil set Idle.

## r26

Condition Tr4 → coil reset Drain.

## r27

Condition Abort → coil reset Fill.

## r28

Condition Abort → coil reset Heat.

## r29

Condition Abort → coil reset Hold.

## r30

Condition Abort → coil reset Drain.

## r31

Condition Abort → coil set Idle.

## r32

Condition (Permit AND Fill AND NOT LevelHigh AND NOT ValveDrain) → coil normal ValveFill.

## r33

Condition (Permit AND (Heat OR Hold) AND LevelLow) → coil normal Mixer.

## r34

Condition (Permit AND Heat AND NOT TempReached AND LevelMid AND Mixer AND OverTempOK) → coil normal Heater.

## r35

Condition (Permit AND Drain AND NOT ValveFill) → coil normal ValveDrain.

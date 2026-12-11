# Siemens LAD mapping — Ultrasonic Hopper Level Feeding Station



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (NOT SignalOK OR (Raw < INT#0) OR (Raw > INT#27648)) → coil normal SensorFault.

## r02

EN = NOT SensorFault; RawReal := INT_TO_REAL(Raw). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r03

EN = (NOT SensorFault AND (RawSpan > REAL#0.0)); Fraction := (RawReal / RawSpan). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r04

EN = NOT SensorFault; DistanceIn := (Fraction * REAL#9.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r05

EN = NOT SensorFault; DistanceIn := (DistanceIn + REAL#3.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r06

EN = NOT SensorFault; InstantLevel := (REAL#1.0 - Fraction). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r07

EN = NOT SensorFault; InstantLevel := (InstantLevel * REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r08

EN = NOT SensorFault; Delta := (InstantLevel - Level). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r09

EN = NOT SensorFault; WeightedDelta := (Delta * REAL#0.5). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = NOT SensorFault; Level := (Level + WeightedDelta). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = (NOT SensorFault AND NOT Initialized); Level := InstantLevel. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

Condition NOT SensorFault → coil set Initialized.

## r13

TON instance LowDelay: IN=(NOT SensorFault AND (Level < REAL#25.0)); PT=T#300ms. Read Q in a subsequent network.

## r14

TON instance HighDelay: IN=(NOT SensorFault AND (Level > REAL#75.0)); PT=T#300ms. Read Q in a subsequent network.

## r15

Condition LowDelay.Q → coil set LowAlarm.

## r16

Condition (NOT SensorFault AND (Level >= REAL#37.5)) → coil reset LowAlarm.

## r17

Condition HighDelay.Q → coil set HighAlarm.

## r18

Condition (NOT SensorFault AND (Level <= REAL#62.5)) → coil reset HighAlarm.

## r19

Condition ((Auto AND NOT PrevAuto) OR (NOT Auto AND PrevAuto)) → coil normal ModeChanged.

## r20

Condition (EStopOK AND StopOK AND OverloadOK AND NOT SensorFault AND HighSwitchOK) → coil normal Healthy.

## r21

Condition (Reset AND NOT PrevReset AND NOT Start AND NOT ManualFeed AND Healthy) → coil normal ResetAllowed.

## r22

Condition (ResetAllowed AND (InstantLevel <= REAL#75.0)) → coil reset HighTrip.

## r23

Condition (NOT HighSwitchOK OR (NOT SensorFault AND (InstantLevel >= REAL#87.5))) → coil set HighTrip.

## r24

EN = NOT SensorFault; RiseAmount := (InstantLevel - ProgressBase). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

Condition (RiseAmount >= REAL#2.0) → coil normal Progress.

## r26

EN = (NOT SensorFault AND (NOT FeedCmd OR Progress)); ProgressBase := InstantLevel. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

TON instance ProgressTimer: IN=(FeedCmd AND Healthy AND NOT Progress AND NOT ModeChanged AND NOT Reset); PT=T#2000ms. Read Q in a subsequent network.

## r28

Condition ResetAllowed → coil reset TimeoutFault.

## r29

Condition ProgressTimer.Q → coil set TimeoutFault.

## r30

Condition (Healthy AND NOT HighTrip AND NOT TimeoutFault AND NOT Reset) → coil normal MasterEnable.

## r31

Condition (MasterEnable AND NOT ModeChanged AND (RunEnabled OR (Start AND StartReleased))) → coil normal RunEnabled.

## r32

Condition (RunEnabled AND Auto AND ((Level < REAL#25.0) OR (AutoDemand AND (Level <= REAL#75.0)))) → coil normal AutoDemand.

## r33

Condition (MasterEnable AND RunEnabled AND (AutoDemand OR (NOT Auto AND ManualFeed AND (Level <= REAL#75.0)))) → coil normal FeedCmd.

## r34

Condition (SensorFault OR HighTrip OR TimeoutFault OR NOT EStopOK OR NOT OverloadOK) → coil normal AlarmLamp.

## r35

Condition FeedCmd → coil normal RunLamp.

## r36

Condition Auto → coil normal PrevAuto.

## r37

Condition NOT Start → coil normal StartReleased.

## r38

Condition Reset → coil normal PrevReset.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

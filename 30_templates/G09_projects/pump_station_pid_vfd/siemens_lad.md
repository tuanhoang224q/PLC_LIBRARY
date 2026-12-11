# Siemens LAD mapping — Pressure Pump Station with PI and VFD



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((Raw < INT#0) OR (Raw > INT#27648)) → coil normal SensorFault.

## r2

EN = NOT SensorFault; RawReal := INT_TO_REAL(Raw). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r3

EN = (NOT SensorFault AND (RawSpan > REAL#0.0)); Normalized := (RawReal / RawSpan). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

EN = NOT SensorFault; Pressure := (Normalized * REAL#16.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

Condition (EStopOK AND StopOK AND OverloadOK AND SumpOK AND HighSwitchOK AND CommOK AND NOT DrvFault AND NOT SensorFault) → coil normal HealthyBase.

## r6

TON instance FeedbackTimer: IN=(DrvRun AND NOT DrvRunning AND EStopOK AND StopOK); PT=T#1000ms. Read Q in a subsequent network.

## r7

TON instance LowTimer: IN=(DrvRun AND DrvRunning AND NOT SensorFault AND EStopOK AND StopOK AND (Pressure < REAL#4.0)); PT=T#10000ms. Read Q in a subsequent network.

## r8

Condition (Reset AND NOT PrevReset AND NOT Start AND NOT DrvRun AND HealthyBase) → coil normal ResetAllowed.

## r9

Condition (NOT HighSwitchOK OR (NOT SensorFault AND (Pressure >= REAL#12.0))) → coil normal HighCause.

## r10

Condition (ResetAllowed AND (Pressure <= REAL#11.5)) → coil normal HighReset.

## r11

Condition (HighCause OR (HighTrip AND NOT HighReset)) → coil normal HighTrip.

## r12

Condition (LowTimer.Q OR (LowTrip AND NOT ResetAllowed)) → coil normal LowTrip.

## r13

Condition (NOT OverloadOK OR NOT SumpOK OR NOT CommOK OR DrvFault OR SensorFault OR FeedbackTimer.Q) → coil normal FaultCause.

## r14

Condition (FaultCause OR (FaultTrip AND NOT ResetAllowed)) → coil normal FaultTrip.

## r15

Condition (HighTrip OR LowTrip OR FaultTrip) → coil normal Alarm.

## r16

Condition (HealthyBase AND NOT Alarm) → coil normal MasterEnable.

## r17

Condition (MasterEnable AND NOT Reset AND (DrvRun OR (Start AND Armed))) → coil normal DrvRun.

## r18

Condition (NOT Start AND MasterEnable AND NOT Reset) → coil normal Armed.

## r19

Condition Reset → coil normal PrevReset.

## r20

TON instance TickTimer: IN=(DrvRun AND Auto AND NOT Sample); PT=T#100ms. Read Q in a subsequent network.

## r21

Condition TickTimer.Q → coil normal Sample.

## r22

EN = DrvRun; Error := (REAL#6.0 - Pressure). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = DrvRun; P := (Error * REAL#8.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = NOT DrvRun; I := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = NOT DrvRun; TargetHz := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = (DrvRun AND NOT Auto); TargetRef := LIMIT(INT#1000, ManualRef, INT#5000). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

EN = (DrvRun AND NOT Auto); ManualReal := INT_TO_REAL(TargetRef). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

EN = (DrvRun AND NOT Auto); TargetHz := (ManualReal * REAL#0.01). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = Sample; Sum := (P + I). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

Condition (Sample AND (((Error > REAL#0.0) AND (Sum < REAL#50.0)) OR ((Error < REAL#0.0) AND (Sum > REAL#10.0)))) → coil normal Integrate.

## r31

EN = Integrate; DeltaI := (Error * REAL#1.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = Integrate; I := (I + DeltaI). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

EN = Sample; TargetHz := (P + I). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

EN = (DrvRun AND (TargetHz < REAL#10.0)); TargetHz := REAL#10.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = (DrvRun AND (TargetHz > REAL#50.0)); TargetHz := REAL#50.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = (DrvRun AND NOT Auto); I := (TargetHz - P). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

EN = (DrvRun AND Auto); Scaled := (TargetHz * REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r38

EN = (DrvRun AND Auto); TargetRef := DINT_TO_INT(TRUNC(Scaled)). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r39

EN = DrvRun; RampDelta := LINT_TO_INT((INT_TO_LINT(TargetRef) - INT_TO_LINT(FreqRef))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r40

EN = (DrvRun AND (RampDelta > INT#200)); FreqRef := LINT_TO_INT((INT_TO_LINT(FreqRef) + INT_TO_LINT(INT#200))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r41

EN = (DrvRun AND (RampDelta < INT#-200)); FreqRef := LINT_TO_INT((INT_TO_LINT(FreqRef) - INT_TO_LINT(INT#200))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r42

EN = (DrvRun AND (RampDelta >= INT#-200) AND (RampDelta <= INT#200)); FreqRef := TargetRef. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r43

EN = (DrvRun AND (FreqRef < INT#1000)); FreqRef := INT#1000. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r44

EN = NOT DrvRun; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

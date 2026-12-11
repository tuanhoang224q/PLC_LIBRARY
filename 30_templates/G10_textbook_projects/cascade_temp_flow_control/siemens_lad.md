# Siemens LAD mapping — Temperature and flow cascade



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((TempRaw < DINT#4000) OR (TempRaw > DINT#20000)) → coil normal TempFault.

## r2

Condition ((FlowRaw < DINT#4000) OR (FlowRaw > DINT#20000)) → coil normal FlowFault.

## r3

Condition (TempFault OR FlowFault) → coil normal SensorFault.

## r4

EN = NOT TempFault; TempOffset := LINT_TO_DINT((DINT_TO_LINT(TempRaw) - DINT_TO_LINT(DINT#4000))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = (NOT TempFault AND (TempDiv > DINT#0)); TempPV := LINT_TO_DINT((DINT_TO_LINT(TempOffset) / DINT_TO_LINT(TempDiv))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = NOT FlowFault; FlowOffset := LINT_TO_DINT((DINT_TO_LINT(FlowRaw) - DINT_TO_LINT(DINT#4000))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = (NOT FlowFault AND (FlowDiv > DINT#0)); FlowPV := LINT_TO_DINT((DINT_TO_LINT(FlowOffset) / DINT_TO_LINT(FlowDiv))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

Condition (SensorFault OR (Mode < DINT#0) OR (Mode > DINT#2)) → coil normal FaultCause.

## r9

Condition (NOT TempFault AND (TempPV >= DINT#120)) → coil normal HighCause.

## r10

Condition (Reset AND NOT PrevReset AND NOT Start AND EStopOK AND StopOK) → coil normal ResetAllowed.

## r11

Condition (ResetAllowed AND NOT TempFault AND (TempPV <= DINT#110)) → coil normal HighReset.

## r12

Condition (HighCause OR (HighTrip AND NOT HighReset)) → coil normal HighTrip.

## r13

Condition (FaultCause OR (FaultTrip AND NOT ResetAllowed)) → coil normal FaultTrip.

## r14

Condition (FaultTrip OR HighTrip) → coil normal Alarm.

## r15

Condition (EStopOK AND StopOK AND NOT HighTrip) → coil normal MasterEnable.

## r16

Condition (MasterEnable AND NOT Reset AND (Run OR (Armed AND Start AND NOT FaultTrip))) → coil normal Run.

## r17

Condition (MasterEnable AND NOT FaultTrip AND NOT Start AND NOT Reset) → coil normal Armed.

## r18

Condition (Run AND NOT FaultTrip) → coil normal ControlEnable.

## r19

Condition (ControlEnable AND (Mode = DINT#2)) → coil normal CascadeActive.

## r20

Condition (ControlEnable AND (Mode >= DINT#1)) → coil normal AutoActive.

## r21

Condition (ControlEnable AND (NOT PrevControl OR (Mode <> PrevMode))) → coil normal ModeChanged.

## r22

EN = (FlowMax > DINT#0); TempSetBound := LIMIT(DINT#0, TempSet, DINT#110). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = (FlowMax > DINT#0); LocalBound := LIMIT(DINT#0, LocalSet, FlowMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = (FlowMax > DINT#0); SafeBound := LIMIT(DINT#0, SafeValve, DINT#100). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

TON instance MasterTimer: IN=(CascadeActive AND NOT ModeChanged AND NOT MasterSample); PT=T#1000ms. Read Q in a subsequent network.

## r26

Condition MasterTimer.Q → coil normal MasterSample.

## r27

TON instance SlaveTimer: IN=(AutoActive AND NOT ModeChanged AND NOT SlaveSample); PT=T#100ms. Read Q in a subsequent network.

## r28

Condition SlaveTimer.Q → coil normal SlaveSample.

## r29

EN = CascadeActive; MasterE := LINT_TO_DINT((DINT_TO_LINT(TempSetBound) - DINT_TO_LINT(TempPV))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = CascadeActive; MasterP := LINT_TO_DINT((DINT_TO_LINT(MasterE) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = (CascadeActive AND ModeChanged); MasterSP := SlaveSP. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = (CascadeActive AND ModeChanged); MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterSP) - DINT_TO_LINT(MasterP))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

Condition (MasterSample AND (((MasterE > DINT#0) AND (Valve < DINT#100)) OR ((MasterE < DINT#0) AND (Valve > DINT#0)))) → coil normal MasterIntegrate.

## r34

EN = MasterIntegrate; MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterI) + DINT_TO_LINT(MasterE))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = MasterSample; MasterSP := LINT_TO_DINT((DINT_TO_LINT(MasterP) + DINT_TO_LINT(MasterI))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = MasterSample; MasterSP := LIMIT(DINT#0, MasterSP, FlowMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

EN = MasterSample; MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterSP) - DINT_TO_LINT(MasterP))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r38

EN = CascadeActive; SlaveSP := MasterSP. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r39

EN = (AutoActive AND NOT CascadeActive); SlaveSP := LocalBound. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r40

EN = NOT AutoActive; SlaveSP := FlowPV. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r41

EN = AutoActive; SlaveE := LINT_TO_DINT((DINT_TO_LINT(SlaveSP) - DINT_TO_LINT(FlowPV))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r42

EN = AutoActive; SlaveP := LINT_TO_DINT((DINT_TO_LINT(SlaveE) * DINT_TO_LINT(DINT#2))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r43

EN = (AutoActive AND ModeChanged); SlaveI := LINT_TO_DINT((DINT_TO_LINT(Valve) - DINT_TO_LINT(SlaveP))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r44

EN = SlaveSample; SlaveI := LINT_TO_DINT((DINT_TO_LINT(SlaveI) + DINT_TO_LINT(SlaveE))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r45

EN = SlaveSample; Valve := LINT_TO_DINT((DINT_TO_LINT(SlaveP) + DINT_TO_LINT(SlaveI))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r46

EN = SlaveSample; Valve := LIMIT(DINT#0, Valve, DINT#100). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r47

EN = SlaveSample; SlaveI := LINT_TO_DINT((DINT_TO_LINT(Valve) - DINT_TO_LINT(SlaveP))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r48

EN = (ControlEnable AND (Mode = DINT#0) AND NOT ModeChanged AND ManualApply AND NOT PrevApply); Valve := LIMIT(DINT#0, ManualValve, DINT#100). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r49

EN = (Run AND FaultTrip); Valve := SafeBound. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r50

EN = NOT Run; Valve := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r51

TON instance FlowTimer: IN=(AutoActive AND (Valve >= DINT#90) AND (SlaveSP >= DINT#30) AND (FlowPV < DINT#10)); PT=T#1000ms. Read Q in a subsequent network.

## r52

Condition FlowTimer.Q → coil normal FlowWarning.

## r53

Condition Reset → coil normal PrevReset.

## r54

Condition ManualApply → coil normal PrevApply.

## r55

Condition ControlEnable → coil normal PrevControl.

## r56

EN = (FlowMax > DINT#0); PrevMode := Mode. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

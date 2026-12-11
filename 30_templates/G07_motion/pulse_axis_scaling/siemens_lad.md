# Siemens LAD mapping — Pulse axis mechanical scaling and absolute request



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (Start AND NOT PrevStart) → coil normal StartEdge.

## r02

Condition ((PulsesPerRev >= DINT#1) AND (PulsesPerRev <= DINT#10000) AND (LeadMm >= DINT#1) AND (LeadMm <= DINT#1000) AND (TargetMm >= DINT#-100000) AND (TargetMm <= DINT#100000) AND (VelMmS >= DINT#1) AND (VelMmS <= DINT#100000) AND (MaxPulseHz >= DINT#10) AND (MaxPulseHz <= DINT#100000) AND (SoftMin >= DINT#-100000) AND (SoftMax <= DINT#100000) AND (SoftMin <= SoftMax) AND (AxActPulses >= DINT#-1000000) AND (AxActPulses <= DINT#1000000)) → coil normal ConfigOK.

## r03

EN = ConfigOK; ClampedMm := LIMIT(SoftMin, TargetMm, SoftMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r04

EN = ConfigOK; MulTarget := LINT_TO_DINT((DINT_TO_LINT(ClampedMm) * DINT_TO_LINT(PulsesPerRev))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r05

EN = ConfigOK; CalcPulses := LINT_TO_DINT((DINT_TO_LINT(MulTarget) / DINT_TO_LINT(LeadMm))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r06

EN = ConfigOK; MulVel := LINT_TO_DINT((DINT_TO_LINT(VelMmS) * DINT_TO_LINT(PulsesPerRev))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r07

EN = ConfigOK; CalcHz := LINT_TO_DINT((DINT_TO_LINT(MulVel) / DINT_TO_LINT(LeadMm))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r08

EN = ConfigOK; MulAct := LINT_TO_DINT((DINT_TO_LINT(AxActPulses) * DINT_TO_LINT(LeadMm))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r09

EN = ConfigOK; CalcMm := LINT_TO_DINT((DINT_TO_LINT(MulAct) / DINT_TO_LINT(PulsesPerRev))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

Condition (ConfigOK AND (CalcPulses >= DINT#-999999) AND (CalcPulses <= DINT#999999)) → coil normal CalcOK.

## r11

Condition NOT CalcOK → coil normal ConfigFault.

## r12

EN = ConfigOK; ActMm := CalcMm. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r13

EN = NOT ConfigOK; ActMm := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r14

Condition (Active AND (PulseError OR PulseAborted)) → coil set Alarm.

## r15

Condition (Active AND ConfigFault) → coil set Alarm.

## r16

TON instance MoveTimer: IN=Active; PT=T#5000ms. Read Q in a subsequent network.

## r17

Condition MoveTimer.Q → coil set Alarm.

## r18

Condition (Enable AND StopOK AND NOT AxError AND NOT Alarm AND NOT ConfigFault) → coil normal AxEnable.

## r19

Condition (AxEnable AND AxHomed AND NOT PulseError AND NOT PulseAborted) → coil normal Healthy.

## r20

Condition (((CalcPulses > AxActPulses) AND LimitPosOK) OR ((CalcPulses < AxActPulses) AND LimitNegOK) OR (CalcPulses = AxActPulses)) → coil normal DirectionOK.

## r21

Condition (Active AND (PulseDone OR PulseError OR PulseAborted OR Alarm OR NOT Healthy OR NOT DirectionOK)) → coil normal EndMove.

## r22

Condition (Active AND PulseDone AND Healthy AND NOT Alarm) → coil set MoveDone.

## r23

Condition EndMove → coil reset Active.

## r24

Condition (ResetPB AND AxStandstill AND NOT PulseBusy AND NOT Start AND NOT Active AND NOT PulseError AND NOT AxError) → coil reset Alarm.

## r25

Condition (StartEdge AND Healthy AND AxStandstill AND NOT PulseBusy AND NOT PulseDone AND NOT Active AND NOT Alarm AND DirectionOK) → coil normal NewMove.

## r26

Condition NewMove → coil reset MoveDone.

## r27

Condition NewMove → coil set Active.

## r28

EN = NewMove; TargetPulses := CalcPulses. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = NewMove; PulseHz := LIMIT(DINT#10, CalcHz, MaxPulseHz). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

Condition (Active AND Healthy AND DirectionOK AND NOT ConfigFault) → coil normal PulseExec.

## r31

Condition Start → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

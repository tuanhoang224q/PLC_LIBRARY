# Siemens LAD mapping — Paint blending control by flow ratio



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (NOT BaseSensorOK OR (BaseFlow < REAL#0.0) OR (BaseFlow > REAL#100.0)) → coil normal BaseFault.

## r02

Condition (NOT PigmentSensorOK OR (PigmentFlow < REAL#0.0) OR (PigmentFlow > REAL#60.0)) → coil normal PigmentFault.

## r03

Condition (Reset AND NOT PrevReset AND EStopOK AND StopOK AND NOT BaseFault AND NOT PigmentFault AND NOT Start) → coil normal ResetAllowed.

## r04

Condition ResetAllowed → coil reset Trip.

## r05

Condition (NOT EStopOK OR BaseFault OR PigmentFault) → coil set Trip.

## r06

Condition (EStopOK AND StopOK AND NOT Trip) → coil normal MasterEnable.

## r07

Condition (MasterEnable AND NOT Reset AND (RunRequest OR (Armed AND Start))) → coil normal RunRequest.

## r08

Condition (NOT Start AND MasterEnable AND NOT Reset) → coil normal Armed.

## r09

Condition Reset → coil normal PrevReset.

## r10

Condition (NOT BaseFault AND (BaseFlow > REAL#5.0)) → coil normal BaseFlowOK.

## r11

TON instance BaseTimer: IN=(RunRequest AND BaseFlowOK); PT=T#3000ms. Read Q in a subsequent network.

## r12

Condition BaseTimer.Q → coil normal BaseReady.

## r13

Condition (RunRequest AND BaseReady) → coil normal PigmentPermit.

## r14

Condition (BaseFlowOK AND NOT PigmentFault) → coil normal RatioValid.

## r15

EN = RatioValid; RatioSet := RatioRequest. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = NOT RatioValid; RatioSet := REAL#0.125. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = (RatioSet < REAL#0.125); RatioSet := REAL#0.125. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = (RatioSet > REAL#0.5); RatioSet := REAL#0.5. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = RatioValid; PigmentSP := (RatioSet * BaseFlow). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = NOT RatioValid; PigmentSP := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = (PigmentSP > REAL#30.0); PigmentSP := REAL#30.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = (RatioValid AND (BaseFlow > REAL#0.0)); ActualRatio := (PigmentFlow / BaseFlow). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = NOT RatioValid; ActualRatio := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = PigmentPermit; LowFlow := (PigmentSP - REAL#0.5). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = PigmentPermit; HighFlow := (PigmentSP + REAL#0.5). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

Condition (PigmentPermit AND Auto AND ((PigmentFlow < LowFlow) OR (AutoValve AND (PigmentFlow < HighFlow)))) → coil normal AutoValve.

## r27

Condition (PigmentPermit AND ((Auto AND AutoValve) OR (NOT Auto AND ManualOpen))) → coil normal PigmentValve.

## r28

EN = RatioValid; LowRatio := (RatioSet - REAL#0.0625). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = RatioValid; HighRatio := (RatioSet + REAL#0.0625). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

Condition (PigmentPermit AND ((ActualRatio < LowRatio) OR (ActualRatio > HighRatio))) → coil normal Deviation.

## r31

TON instance RatioTimer: IN=Deviation; PT=T#10000ms. Read Q in a subsequent network.

## r32

Condition RatioTimer.Q → coil normal RatioAlarm.

## r33

Condition (Trip OR RatioAlarm) → coil normal Alarm.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

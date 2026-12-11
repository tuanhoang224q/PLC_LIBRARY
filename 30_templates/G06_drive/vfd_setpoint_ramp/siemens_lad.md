# Siemens LAD mapping — PLC Frequency Setpoint Ramp for VFD



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND StopOK AND CommOK AND NOT DrvFault) → coil normal Healthy.

## r2

Condition (Healthy AND NOT StartReq AND NOT StopReq) → coil set Arm.

## r3

Condition (Healthy AND Arm AND StartReq AND NOT StopReq) → coil set Active.

## r4

Condition (NOT Healthy OR StartReq OR StopReq) → coil reset Arm.

## r5

Condition (Active AND StopReq) → coil set Stopping.

## r6

Condition NOT Active → coil reset Stopping.

## r7

Condition NOT Healthy → coil reset Active.

## r8

Condition (Active AND Stopping AND (RampOut <= REAL#0.01)) → coil reset Active.

## r9

Condition (Healthy AND Active) → coil normal DrvRun.

## r10

Condition (Healthy AND NOT Healthy) → coil normal DrvRev.

## r11

Condition (ResetReq AND NOT DrvRun AND NOT StartReq) → coil normal FaultReset.

## r12

TON instance SampleTimer: IN=(Healthy AND Active AND NOT TimerDone); PT=T#100ms. Read Q in a subsequent network.

## r13

Condition SampleTimer.Q → coil normal TimerDone.

## r14

Condition SampleTimer.Q → coil normal SamplePulse.

## r15

EN = Healthy; MaxSafe := FreqMax. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

EN = (Healthy AND (MaxSafe < REAL#0.0)); MaxSafe := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r17

EN = (Healthy AND (MaxSafe > REAL#300.0)); MaxSafe := REAL#300.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = Healthy; AccelSafe := AccelRate. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = (Healthy AND (AccelSafe < REAL#0.0)); AccelSafe := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = (Healthy AND (AccelSafe > REAL#100.0)); AccelSafe := REAL#100.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = Healthy; DecelSafe := DecelRate. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = (Healthy AND (DecelSafe < REAL#0.1)); DecelSafe := REAL#0.1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = (Healthy AND (DecelSafe > REAL#100.0)); DecelSafe := REAL#100.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

EN = Healthy; UpStep := (AccelSafe * REAL#0.3). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = Healthy; DownStep := (DecelSafe * REAL#0.3). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

EN = Healthy; Target := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r27

EN = (Healthy AND Active AND NOT Stopping AND NOT StopReq); Target := SetpointHz. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r28

EN = (Healthy AND (Target < REAL#0.0)); Target := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r29

EN = (Healthy AND (Target > MaxSafe)); Target := MaxSafe. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r30

EN = (Healthy AND SamplePulse); Delta := (Target - RampOut). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r31

EN = (Healthy AND SamplePulse AND (Delta > UpStep)); RampOut := (RampOut + UpStep). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r32

EN = Healthy; DownLimit := (REAL#0.0 - DownStep). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

EN = (Healthy AND SamplePulse AND (Delta < DownLimit)); RampOut := (RampOut - DownStep). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

EN = (Healthy AND SamplePulse AND (Delta <= UpStep) AND (Delta >= DownLimit)); RampOut := Target. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r35

EN = (Healthy AND (RampOut < REAL#0.0)); RampOut := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r36

EN = (Healthy AND (RampOut > MaxSafe)); RampOut := MaxSafe. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

EN = NOT Healthy; RampOut := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r38

EN = Healthy; Scaled := (RampOut * REAL#100.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r39

EN = Healthy; FreqRef := DINT_TO_INT(TRUNC(Scaled)). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r40

EN = NOT Healthy; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

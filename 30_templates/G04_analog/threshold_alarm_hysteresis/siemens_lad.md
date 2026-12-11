# Siemens LAD mapping — High/low threshold alarm with delay and hysteresis



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

EN = Enable; HighRelease := (High - Hyst). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r2

EN = Enable; LowRelease := (Low + Hyst). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r3

TON instance HighDelay: IN=(Enable AND (PV > High) AND NOT AlarmHigh); PT=T#2000ms. Read Q in a subsequent network.

## r4

TON instance LowDelay: IN=(Enable AND (PV < Low) AND NOT AlarmLow); PT=T#2000ms. Read Q in a subsequent network.

## r5

Condition HighDelay.Q → coil set AlarmHigh.

## r6

Condition (Enable AND (PV < HighRelease)) → coil reset AlarmHigh.

## r7

Condition LowDelay.Q → coil set AlarmLow.

## r8

Condition (Enable AND (PV > LowRelease)) → coil reset AlarmLow.

## r9

Condition ((AlarmHigh OR AlarmLow) AND NOT PreviousAlarm) → coil normal NewAlarm.

## r10

Condition (AlarmHigh OR AlarmLow) → coil normal PreviousAlarm.

## r11

Condition NewAlarm → coil set AlarmUnacked.

## r12

Condition Ack → coil reset AlarmUnacked.

## r13

TON instance BlinkTimer: IN=(Enable AND NOT BlinkReset); PT=T#500ms. Read Q in a subsequent network.

## r14

Condition BlinkTimer.Q → coil normal BlinkReset.

## r15

Condition (BlinkTimer.Q AND NOT BlinkPhase) → coil normal BlinkRise.

## r16

Condition (BlinkTimer.Q AND BlinkPhase) → coil normal BlinkFall.

## r17

Condition BlinkRise → coil set BlinkPhase.

## r18

Condition BlinkFall → coil reset BlinkPhase.

## r19

Condition (Enable AND (AlarmHigh OR AlarmLow) AND (NOT AlarmUnacked OR BlinkPhase)) → coil normal AlarmLamp.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

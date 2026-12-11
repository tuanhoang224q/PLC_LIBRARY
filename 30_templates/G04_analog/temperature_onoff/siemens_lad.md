# Siemens LAD mapping — Two-threshold heating control with overtemperature lockout



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

EN = Enable; SPUsed := SP. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r2

EN = (Enable AND (SPUsed < REAL#0.0)); SPUsed := REAL#0.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r3

EN = (Enable AND (SPUsed > REAL#150.0)); SPUsed := REAL#150.0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r4

Condition ((Band > REAL#0.0) AND (Band <= REAL#100.0)) → coil normal BandOK.

## r5

Condition ((Temp >= REAL#-50.0) AND (Temp <= REAL#200.0)) → coil normal TempOK.

## r6

Condition ((Raw >= INT#0) AND (Raw <= INT#4000)) → coil normal RawOK.

## r7

EN = Enable; HalfBand := (Band / REAL#2.0). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = Enable; LowThreshold := (SPUsed - HalfBand). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = Enable; HighThreshold := (SPUsed + HalfBand). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

Condition (Reset AND NOT SensorFault AND (Temp < OverTempLimit)) → coil reset OverTempTrip.

## r11

Condition (Temp >= OverTempLimit) → coil set OverTempTrip.

## r12

Condition (Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK AND (OverTempLimit > SPUsed) AND ((Temp < LowThreshold) OR (HeatDemand AND (Temp <= HighThreshold)))) → coil normal HeatDemand.

## r13

Condition (HeatDemand AND Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK) → coil normal Heater.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

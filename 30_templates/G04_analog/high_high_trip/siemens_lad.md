# Siemens LAD mapping — High-high level trip with latch and output lockout



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

EN = Enable; ResetBelow := (HighHigh - Hyst). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r2

Condition (Enable AND Reset AND NOT SensorFault AND (PV < ResetBelow)) → coil reset Trip.

## r3

Condition (SensorFault OR (Enable AND (PV > HighHigh))) → coil set Trip.

## r4

Condition (Enable AND RunCmd AND NOT Trip AND NOT SensorFault) → coil normal PumpRun.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

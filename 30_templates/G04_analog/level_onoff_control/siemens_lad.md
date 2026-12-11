# Siemens LAD mapping — Two-threshold pump level control



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition ((Level >= REAL#0.0) AND (Level <= REAL#100.0) AND (StartLevel >= REAL#0.0) AND (StartLevel < StopLevel) AND (StopLevel <= REAL#100.0) AND (HighLevel >= REAL#0.0) AND (HighLevel <= REAL#100.0)) → coil normal RangeOK.

## r2

Condition ((Raw >= INT#0) AND (Raw <= INT#4000)) → coil normal RawOK.

## r3

Condition ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Level < StartLevel) OR (AutoDemand AND (Level <= StopLevel)))) → coil normal AutoDemand.

## r4

Condition ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Auto AND AutoDemand) OR (NOT Auto AND ManualRequest))) → coil normal Pump.

## r5

Condition ((Level > HighLevel) OR (Level > REAL#100.0)) → coil normal HighAlarm.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

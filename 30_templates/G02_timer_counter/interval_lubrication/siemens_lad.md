# Siemens LAD mapping — Interval lubrication, 60 s wait / 5 s pump



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance IntervalTimer: IN=(MachineRun AND PressureOK AND NOT CycleDone); PT=T#60000ms. Read Q in a subsequent network.

## r2

TON instance PumpTimer: IN=IntervalTimer.Q; PT=T#5000ms. Read Q in a subsequent network.

## r3

Condition PumpTimer.Q → coil normal CycleDone.

## r4

Condition (PressureOK AND ((MachineRun AND IntervalTimer.Q) OR (NOT MachineRun AND LubeTestPB))) → coil normal LubePump.

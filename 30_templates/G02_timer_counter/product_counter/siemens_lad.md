# Siemens LAD mapping — Count products in batches of 10 and stop the conveyor



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (PartSensor AND NOT PartPrev) → coil normal PartPulse.

## r4

Condition PartSensor → coil normal PartPrev.

## r5

CTU instance BatchCount: CU=(PartPulse AND ConveyorRun AND StopOK AND NOT ResetPB); R=ResetPB; PV=10. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r6

Condition BatchCount.Q → coil normal BatchDone.

## r7

Condition (StopOK AND NOT ResetPB AND NOT BatchDone AND (StartPulse OR ConveyorRun)) → coil normal ConveyorRun.

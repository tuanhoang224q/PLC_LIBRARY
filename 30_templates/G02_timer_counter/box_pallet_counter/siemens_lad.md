# Siemens LAD mapping — Count 6 products per box and 4 boxes per pallet



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (PartSensor AND NOT PartPrev) → coil normal PartPulse.

## r2

Condition PartSensor → coil normal PartPrev.

## r3

CTU instance BoxCount: CU=(PartPulse AND NOT BoxFull AND NOT PalletFull AND NOT ResetPB); R=(ResetPB OR BoxFull); PV=6. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r4

Condition BoxCount.Q → coil normal BoxFull.

## r5

CTU instance PalletCount: CU=(BoxFull AND NOT ResetPB); R=ResetPB; PV=4. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r6

Condition PalletCount.Q → coil normal PalletFull.

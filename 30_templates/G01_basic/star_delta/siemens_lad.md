# Siemens LAD mapping — Star-delta starting with a switching dead time



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StopOK AND OverloadOK AND (StartPB OR Run)) → coil normal Run.

## r2

TON instance StarTimer: IN=Run; PT=T#5000ms. Read Q in a subsequent network.

## r3

TON instance GapTimer: IN=StarTimer.Q; PT=T#200ms. Read Q in a subsequent network.

## r4

Condition (Run AND NOT StarTimer.Q AND NOT KM_Delta) → coil normal KM_Star.

## r5

Condition (Run AND GapTimer.Q AND NOT KM_Star) → coil normal KM_Delta.

## r6

Condition Run → coil normal KM_Main.

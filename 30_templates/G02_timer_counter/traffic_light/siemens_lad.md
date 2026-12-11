# Siemens LAD mapping — Single-direction cyclic traffic light



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance GreenTimer: IN=(Run AND NOT CycleDone); PT=T#10000ms. Read Q in a subsequent network.

## r2

TON instance YellowTimer: IN=GreenTimer.Q; PT=T#3000ms. Read Q in a subsequent network.

## r3

TON instance RedTimer: IN=YellowTimer.Q; PT=T#10000ms. Read Q in a subsequent network.

## r4

Condition RedTimer.Q → coil normal CycleDone.

## r5

Condition (Run AND NOT GreenTimer.Q) → coil normal Green.

## r6

Condition (Run AND GreenTimer.Q AND NOT YellowTimer.Q) → coil normal Yellow.

## r7

Condition (Run AND NOT Green AND NOT Yellow) → coil normal Red.

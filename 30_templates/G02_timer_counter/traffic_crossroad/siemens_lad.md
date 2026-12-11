# Siemens LAD mapping — Two-way A/B intersection traffic lights with an all-red interval



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance AGreenTimer: IN=(Run AND NOT CycleDone); PT=T#10000ms. Read Q in a subsequent network.

## r2

TON instance AYellowTimer: IN=AGreenTimer.Q; PT=T#3000ms. Read Q in a subsequent network.

## r3

TON instance ClearABTimer: IN=AYellowTimer.Q; PT=T#1000ms. Read Q in a subsequent network.

## r4

TON instance BGreenTimer: IN=ClearABTimer.Q; PT=T#10000ms. Read Q in a subsequent network.

## r5

TON instance BYellowTimer: IN=BGreenTimer.Q; PT=T#3000ms. Read Q in a subsequent network.

## r6

TON instance ClearBATimer: IN=BYellowTimer.Q; PT=T#1000ms. Read Q in a subsequent network.

## r7

Condition ClearBATimer.Q → coil normal CycleDone.

## r8

Condition (Run AND NOT AGreenTimer.Q) → coil normal AGreen.

## r9

Condition (Run AND AGreenTimer.Q AND NOT AYellowTimer.Q) → coil normal AYellow.

## r10

Condition (NOT AGreen AND NOT AYellow) → coil normal ARed.

## r11

Condition (Run AND ClearABTimer.Q AND NOT BGreenTimer.Q AND NOT AGreen AND NOT AYellow) → coil normal BGreen.

## r12

Condition (Run AND BGreenTimer.Q AND NOT BYellowTimer.Q AND NOT AGreen AND NOT AYellow) → coil normal BYellow.

## r13

Condition (NOT BGreen AND NOT BYellow) → coil normal BRed.

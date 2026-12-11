# Siemens LAD mapping — Flashing with two TON timers (0,5 s OFF / 0,5 s ON)



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance OffTimer: IN=(Enable AND NOT CycleDone); PT=T#500ms. Read Q in a subsequent network.

## r2

TON instance OnTimer: IN=OffTimer.Q; PT=T#500ms. Read Q in a subsequent network.

## r3

Condition OnTimer.Q → coil normal CycleDone.

## r4

Condition OffTimer.Q → coil normal Lamp.

# Siemens LAD mapping — Non-retentive TON, 2-second delay



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance Delay: IN=Enable; PT=T#2000ms. Read Q in a subsequent network.

## r2

Condition Delay.Q → coil normal Done.

# Siemens LAD mapping — Cooling fan with a 30-second off-delay based on Heater



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance OffTimer: IN=(NOT Heater AND Fan AND FanOverloadOK); PT=T#30000ms. Read Q in a subsequent network.

## r2

Condition (FanOverloadOK AND (Heater OR (Fan AND NOT OffTimer.Q))) → coil normal Fan.

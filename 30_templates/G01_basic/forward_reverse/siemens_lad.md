# Siemens LAD mapping — Motor forward/reverse with interlocking and minimum stop time



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance IdleTimer: IN=(NOT KM_Fwd AND NOT KM_Rev); PT=T#1000ms. Read Q in a subsequent network.

## r2

Condition (StopOK AND OverloadOK AND NOT KM_Rev AND ((FwdPB AND NOT RevPB AND IdleTimer.Q) OR KM_Fwd)) → coil normal KM_Fwd.

## r3

Condition (StopOK AND OverloadOK AND NOT KM_Fwd AND ((RevPB AND NOT FwdPB AND IdleTimer.Q) OR KM_Rev)) → coil normal KM_Rev.

# Siemens LAD mapping — Jog (jog) operation and continuous run



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StopOK AND OverloadOK AND NOT JogPB AND (StartPB OR RunLatch)) → coil normal RunLatch.

## r2

Condition (StopOK AND OverloadOK AND (RunLatch OR JogPB)) → coil normal KM.

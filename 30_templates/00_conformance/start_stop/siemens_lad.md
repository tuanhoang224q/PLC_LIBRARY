# Siemens LAD mapping — Start-stop seal-in with StopOK and Fault



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StopOK AND NOT Fault AND (Start OR Run)) → coil normal Run.

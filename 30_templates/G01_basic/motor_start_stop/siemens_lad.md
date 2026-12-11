# Siemens LAD mapping — Motor start/stop with seal-in, thermal overload relay, and indicator lamps



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StopOK AND OverloadOK AND (StartPB OR KM)) → coil normal KM.

## r2

Condition KM → coil normal RunLamp.

## r3

Condition NOT OverloadOK → coil normal TripLamp.

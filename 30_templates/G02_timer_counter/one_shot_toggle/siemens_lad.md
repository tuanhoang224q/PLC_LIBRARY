# Siemens LAD mapping — Toggle a light with one pushbutton (one-shot toggle)



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (PushPB AND NOT InPrev) → coil normal Pulse.

## r2

Condition PushPB → coil normal InPrev.

## r3

Condition ((Pulse AND NOT Light) OR (NOT Pulse AND Light)) → coil normal Light.

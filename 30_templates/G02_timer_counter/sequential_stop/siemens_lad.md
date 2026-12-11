# Siemens LAD mapping — Sequential stopping of three conveyor motors for material discharge



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (StopOK AND Overload1OK AND Overload2OK AND Overload3OK) → coil normal Healthy.

## r4

Condition (Healthy AND Motor3 AND (StopReqPB OR Drain)) → coil normal Drain.

## r5

Condition (Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3))) → coil normal Run.

## r6

TON instance Stop2Timer: IN=Drain; PT=T#5000ms. Read Q in a subsequent network.

## r7

TON instance Stop3Timer: IN=(Drain AND Stop2Timer.Q); PT=T#5000ms. Read Q in a subsequent network.

## r8

Condition (Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q))) → coil normal Motor3.

## r9

TON instance Start2Timer: IN=(Run AND Motor3); PT=T#5000ms. Read Q in a subsequent network.

## r10

Condition (Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q))) → coil normal Motor2.

## r11

TON instance Start1Timer: IN=(Run AND Motor2); PT=T#5000ms. Read Q in a subsequent network.

## r12

Condition (Run AND Motor2 AND Start1Timer.Q) → coil normal Motor1.

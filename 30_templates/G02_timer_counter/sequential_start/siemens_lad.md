# Siemens LAD mapping — Sequential startup of three conveyor motors



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (StopOK AND Overload3OK AND (StartPulse OR Motor3)) → coil normal Motor3.

## r4

Condition (Motor3 AND Overload2OK AND (StartPulse OR Arm2)) → coil normal Arm2.

## r5

TON instance Start2Timer: IN=(Motor3 AND Arm2); PT=T#5000ms. Read Q in a subsequent network.

## r6

Condition (Motor3 AND Arm2 AND Start2Timer.Q) → coil normal Motor2.

## r7

Condition (Motor3 AND Overload2OK AND Overload1OK AND (StartPulse OR Arm1)) → coil normal Arm1.

## r8

TON instance Start1Timer: IN=(Motor2 AND Arm1); PT=T#5000ms. Read Q in a subsequent network.

## r9

Condition (Motor2 AND Arm1 AND Start1Timer.Q) → coil normal Motor1.

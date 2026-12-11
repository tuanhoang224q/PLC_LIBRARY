# Siemens LAD mapping — Conveyor jam monitoring with an 8 s watchdog



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (AckPB AND NOT AckPrev) → coil normal AckPulse.

## r4

Condition AckPB → coil normal AckPrev.

## r5

Condition ((PartSensor AND NOT SensorPrev) OR (NOT PartSensor AND SensorPrev)) → coil normal SensorChanged.

## r6

Condition PartSensor → coil normal SensorPrev.

## r7

Condition (AckPulse AND NOT ConveyorRun AND StopOK AND NOT StartPB) → coil reset JamAlarm.

## r8

Condition (StopOK AND NOT JamAlarm AND ((StartPulse AND NOT AckPB) OR ConveyorRun)) → coil normal RunRequest.

## r9

TON instance Watchdog: IN=(RunRequest AND NOT SensorChanged); PT=T#8000ms. Read Q in a subsequent network.

## r10

Condition Watchdog.Q → coil set JamAlarm.

## r11

Condition (RunRequest AND NOT JamAlarm) → coil normal ConveyorRun.

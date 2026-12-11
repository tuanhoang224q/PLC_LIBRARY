# Siemens LAD mapping — Single-zone Auto/Manual conveyor and jam monitoring



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (StopOK AND EStopOK) → coil normal MasterEnable.

## r02

Condition ((ModeAuto AND NOT PrevModeAuto) OR (NOT ModeAuto AND PrevModeAuto)) → coil normal ModeChanged.

## r03

Condition (StartPB AND StartReleased) → coil normal StartPulse.

## r04

Condition (ResetPB AND ResetReleased) → coil normal ResetPulse.

## r05

Condition (ResetPulse AND MasterEnable AND JamOK AND (NOT TimeoutFault OR ExitSensor)) → coil normal ResetAllowed.

## r06

TON instance JamTimer: IN=NOT JamOK; PT=T#3000ms. Read Q in a subsequent network.

## r07

Condition (MasterEnable AND NOT ModeChanged AND NOT ResetPB AND NOT Fault AND (RunLatch OR StartPulse)) → coil normal RunRequest.

## r08

Condition (RunRequest AND ModeAuto AND NOT ExitSensor AND (AutoRunCmd OR (EntrySensor AND NOT EntryConsumed))) → coil normal AutoDemand.

## r09

TON instance AutoTimeout: IN=AutoDemand; PT=T#15000ms. Read Q in a subsequent network.

## r10

Condition (AutoTimeout.Q OR (TimeoutFault AND NOT ResetAllowed)) → coil normal TimeoutFault.

## r11

Condition (JamTimer.Q OR TimeoutFault OR (Fault AND NOT ResetAllowed)) → coil normal Fault.

## r12

Condition (RunRequest AND NOT Fault) → coil normal RunLatch.

## r13

Condition (AutoDemand AND RunLatch) → coil normal AutoRunCmd.

## r14

Condition (EntrySensor AND RunLatch AND (EntryConsumed OR AutoRunCmd)) → coil normal EntryConsumed.

## r15

Condition (RunLatch AND (AutoRunCmd OR (NOT ModeAuto AND StartPB))) → coil normal MotorCmd.

## r16

Condition MotorCmd → coil normal RunLamp.

## r17

Condition (Fault OR NOT EStopOK) → coil normal AlarmLamp.

## r18

Condition ModeAuto → coil normal AutoLamp.

## r19

Condition ModeAuto → coil normal PrevModeAuto.

## r20

Condition NOT StartPB → coil normal StartReleased.

## r21

Condition NOT ResetPB → coil normal ResetReleased.

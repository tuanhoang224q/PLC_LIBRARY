# Siemens LAD mapping — Tank Level, Fill Pump and Drain Valve Control



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Reset AND NOT PrevReset) → coil normal ResetRise.

## r2

Condition Reset → coil normal PrevReset.

## r3

Condition ((LevelLow AND NOT LevelLowLow) OR (LevelHigh AND NOT LevelLow) OR (LevelHighHigh AND NOT LevelHigh)) → coil normal SensorInvalid.

## r4

Condition (StopOK AND SupplyLowOK AND OverloadOK AND NOT LevelHighHigh AND NOT SensorInvalid) → coil normal Healthy.

## r5

Condition (ResetRise AND Healthy AND NOT ManFill AND NOT ManDrain) → coil normal ResetOK.

## r6

Condition (MasterEnable AND Healthy AND NOT Reset) → coil normal Permit.

## r7

Condition (Permit AND NOT ModeAuto AND (ManualReady OR (NOT ManFill AND NOT ManDrain))) → coil normal ManualReady.

## r8

Condition (Permit AND ModeAuto AND NOT LevelHigh AND (NOT LevelLow OR AutoDemand)) → coil normal AutoDemand.

## r9

Condition (NOT DrainValve AND (AutoDemand OR (ManualReady AND ManFill AND NOT ManDrain AND NOT LevelHigh))) → coil normal FillRequest.

## r10

Condition (ManualReady AND ManDrain AND NOT ManFill AND LevelLowLow AND NOT PumpCmd) → coil normal DrainRequest.

## r11

TON instance FillTimer: IN=FillRequest; PT=T#120000ms. Read Q in a subsequent network.

## r12

TON instance DrainTimer: IN=DrainRequest; PT=T#180000ms. Read Q in a subsequent network.

## r13

Condition (LevelHighHigh OR (FaultOverflow AND NOT ResetOK)) → coil normal FaultOverflow.

## r14

Condition (NOT SupplyLowOK OR (FaultDryRun AND NOT ResetOK)) → coil normal FaultDryRun.

## r15

Condition (SensorInvalid OR (FaultSensor AND NOT ResetOK)) → coil normal FaultSensor.

## r16

Condition (NOT OverloadOK OR (FaultOverload AND NOT ResetOK)) → coil normal FaultOverload.

## r17

Condition (FillTimer.Q OR (FaultFillTimeout AND NOT ResetOK)) → coil normal FaultFillTimeout.

## r18

Condition (DrainTimer.Q OR (FaultDrainTimeout AND NOT ResetOK)) → coil normal FaultDrainTimeout.

## r19

Condition (FaultOverflow OR FaultDryRun OR FaultSensor OR FaultOverload OR FaultFillTimeout OR FaultDrainTimeout) → coil normal FaultAny.

## r20

Condition (Healthy AND NOT FaultAny AND (MasterEnable OR ResetOK)) → coil normal MasterEnable.

## r21

Condition (MasterEnable AND FillRequest AND NOT DrainValve) → coil normal PumpCmd.

## r22

Condition PumpCmd → coil normal FillValve.

## r23

Condition (MasterEnable AND DrainRequest AND NOT PumpCmd) → coil normal DrainValve.

## r24

Condition PumpCmd → coil normal RunLamp.

## r25

Condition (FaultAny OR NOT StopOK) → coil normal AlarmLamp.

## r26

Condition DrainValve → coil normal DrainLamp.

## r27

Condition (MasterEnable AND ModeAuto) → coil normal AutoMode.

## r28

Condition (MasterEnable AND NOT ModeAuto) → coil normal ManualMode.

## r29

Condition PumpCmd → coil normal FillActive.

## r30

Condition DrainValve → coil normal DrainActive.

## r31

Condition NOT LevelLowLow → coil normal TankEmpty.

## r32

Condition LevelHigh → coil normal TankFull.

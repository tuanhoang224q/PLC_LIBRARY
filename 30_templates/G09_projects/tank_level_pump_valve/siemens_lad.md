# Siemens LAD mapping — Điều khiển mức bồn, bơm cấp và van xả



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Reset AND NOT PrevReset) → coil normal ResetRise.

## r2

Điều kiện Reset → coil normal PrevReset.

## r3

Điều kiện ((LevelLow AND NOT LevelLowLow) OR (LevelHigh AND NOT LevelLow) OR (LevelHighHigh AND NOT LevelHigh)) → coil normal SensorInvalid.

## r4

Điều kiện (StopOK AND SupplyLowOK AND OverloadOK AND NOT LevelHighHigh AND NOT SensorInvalid) → coil normal Healthy.

## r5

Điều kiện (ResetRise AND Healthy AND NOT ManFill AND NOT ManDrain) → coil normal ResetOK.

## r6

Điều kiện (MasterEnable AND Healthy AND NOT Reset) → coil normal Permit.

## r7

Điều kiện (Permit AND NOT ModeAuto AND (ManualReady OR (NOT ManFill AND NOT ManDrain))) → coil normal ManualReady.

## r8

Điều kiện (Permit AND ModeAuto AND NOT LevelHigh AND (NOT LevelLow OR AutoDemand)) → coil normal AutoDemand.

## r9

Điều kiện (NOT DrainValve AND (AutoDemand OR (ManualReady AND ManFill AND NOT ManDrain AND NOT LevelHigh))) → coil normal FillRequest.

## r10

Điều kiện (ManualReady AND ManDrain AND NOT ManFill AND LevelLowLow AND NOT PumpCmd) → coil normal DrainRequest.

## r11

TON instance FillTimer: IN=FillRequest; PT=T#120000ms. Đọc Q ở network sau.

## r12

TON instance DrainTimer: IN=DrainRequest; PT=T#180000ms. Đọc Q ở network sau.

## r13

Điều kiện (LevelHighHigh OR (FaultOverflow AND NOT ResetOK)) → coil normal FaultOverflow.

## r14

Điều kiện (NOT SupplyLowOK OR (FaultDryRun AND NOT ResetOK)) → coil normal FaultDryRun.

## r15

Điều kiện (SensorInvalid OR (FaultSensor AND NOT ResetOK)) → coil normal FaultSensor.

## r16

Điều kiện (NOT OverloadOK OR (FaultOverload AND NOT ResetOK)) → coil normal FaultOverload.

## r17

Điều kiện (FillTimer.Q OR (FaultFillTimeout AND NOT ResetOK)) → coil normal FaultFillTimeout.

## r18

Điều kiện (DrainTimer.Q OR (FaultDrainTimeout AND NOT ResetOK)) → coil normal FaultDrainTimeout.

## r19

Điều kiện (FaultOverflow OR FaultDryRun OR FaultSensor OR FaultOverload OR FaultFillTimeout OR FaultDrainTimeout) → coil normal FaultAny.

## r20

Điều kiện (Healthy AND NOT FaultAny AND (MasterEnable OR ResetOK)) → coil normal MasterEnable.

## r21

Điều kiện (MasterEnable AND FillRequest AND NOT DrainValve) → coil normal PumpCmd.

## r22

Điều kiện PumpCmd → coil normal FillValve.

## r23

Điều kiện (MasterEnable AND DrainRequest AND NOT PumpCmd) → coil normal DrainValve.

## r24

Điều kiện PumpCmd → coil normal RunLamp.

## r25

Điều kiện (FaultAny OR NOT StopOK) → coil normal AlarmLamp.

## r26

Điều kiện DrainValve → coil normal DrainLamp.

## r27

Điều kiện (MasterEnable AND ModeAuto) → coil normal AutoMode.

## r28

Điều kiện (MasterEnable AND NOT ModeAuto) → coil normal ManualMode.

## r29

Điều kiện PumpCmd → coil normal FillActive.

## r30

Điều kiện DrainValve → coil normal DrainActive.

## r31

Điều kiện NOT LevelLowLow → coil normal TankEmpty.

## r32

Điều kiện LevelHigh → coil normal TankFull.

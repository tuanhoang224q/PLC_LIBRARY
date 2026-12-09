# Siemens LAD mapping — Băng tải một vùng Auto/Manual và giám sát kẹt



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (StopOK AND EStopOK) → coil normal MasterEnable.

## r02

Điều kiện ((ModeAuto AND NOT PrevModeAuto) OR (NOT ModeAuto AND PrevModeAuto)) → coil normal ModeChanged.

## r03

Điều kiện (StartPB AND StartReleased) → coil normal StartPulse.

## r04

Điều kiện (ResetPB AND ResetReleased) → coil normal ResetPulse.

## r05

Điều kiện (ResetPulse AND MasterEnable AND JamOK AND (NOT TimeoutFault OR ExitSensor)) → coil normal ResetAllowed.

## r06

TON instance JamTimer: IN=NOT JamOK; PT=T#3000ms. Đọc Q ở network sau.

## r07

Điều kiện (MasterEnable AND NOT ModeChanged AND NOT ResetPB AND NOT Fault AND (RunLatch OR StartPulse)) → coil normal RunRequest.

## r08

Điều kiện (RunRequest AND ModeAuto AND NOT ExitSensor AND (AutoRunCmd OR (EntrySensor AND NOT EntryConsumed))) → coil normal AutoDemand.

## r09

TON instance AutoTimeout: IN=AutoDemand; PT=T#15000ms. Đọc Q ở network sau.

## r10

Điều kiện (AutoTimeout.Q OR (TimeoutFault AND NOT ResetAllowed)) → coil normal TimeoutFault.

## r11

Điều kiện (JamTimer.Q OR TimeoutFault OR (Fault AND NOT ResetAllowed)) → coil normal Fault.

## r12

Điều kiện (RunRequest AND NOT Fault) → coil normal RunLatch.

## r13

Điều kiện (AutoDemand AND RunLatch) → coil normal AutoRunCmd.

## r14

Điều kiện (EntrySensor AND RunLatch AND (EntryConsumed OR AutoRunCmd)) → coil normal EntryConsumed.

## r15

Điều kiện (RunLatch AND (AutoRunCmd OR (NOT ModeAuto AND StartPB))) → coil normal MotorCmd.

## r16

Điều kiện MotorCmd → coil normal RunLamp.

## r17

Điều kiện (Fault OR NOT EStopOK) → coil normal AlarmLamp.

## r18

Điều kiện ModeAuto → coil normal AutoLamp.

## r19

Điều kiện ModeAuto → coil normal PrevModeAuto.

## r20

Điều kiện NOT StartPB → coil normal StartReleased.

## r21

Điều kiện NOT ResetPB → coil normal ResetReleased.

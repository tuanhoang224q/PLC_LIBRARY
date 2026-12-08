# Siemens LAD mapping — Giám sát kẹt băng tải bằng watchdog 8 s



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (AckPB AND NOT AckPrev) → coil normal AckPulse.

## r4

Điều kiện AckPB → coil normal AckPrev.

## r5

Điều kiện ((PartSensor AND NOT SensorPrev) OR (NOT PartSensor AND SensorPrev)) → coil normal SensorChanged.

## r6

Điều kiện PartSensor → coil normal SensorPrev.

## r7

Điều kiện (AckPulse AND NOT ConveyorRun AND StopOK AND NOT StartPB) → coil reset JamAlarm.

## r8

Điều kiện (StopOK AND NOT JamAlarm AND ((StartPulse AND NOT AckPB) OR ConveyorRun)) → coil normal RunRequest.

## r9

TON instance Watchdog: IN=(RunRequest AND NOT SensorChanged); PT=T#8000ms. Đọc Q ở network sau.

## r10

Điều kiện Watchdog.Q → coil set JamAlarm.

## r11

Điều kiện (RunRequest AND NOT JamAlarm) → coil normal ConveyorRun.

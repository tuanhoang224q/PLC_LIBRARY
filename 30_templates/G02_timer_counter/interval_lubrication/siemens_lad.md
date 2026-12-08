# Siemens LAD mapping — Bôi trơn định kỳ 60 s chờ / 5 s bơm



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance IntervalTimer: IN=(MachineRun AND PressureOK AND NOT CycleDone); PT=T#60000ms. Đọc Q ở network sau.

## r2

TON instance PumpTimer: IN=IntervalTimer.Q; PT=T#5000ms. Đọc Q ở network sau.

## r3

Điều kiện PumpTimer.Q → coil normal CycleDone.

## r4

Điều kiện (PressureOK AND ((MachineRun AND IntervalTimer.Q) OR (NOT MachineRun AND LubeTestPB))) → coil normal LubePump.

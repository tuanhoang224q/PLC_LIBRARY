# Siemens LAD mapping — Quạt làm mát trễ tắt 30 giây theo Heater



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance OffTimer: IN=(NOT Heater AND Fan AND FanOverloadOK); PT=T#30000ms. Đọc Q ở network sau.

## r2

Điều kiện (FanOverloadOK AND (Heater OR (Fan AND NOT OffTimer.Q))) → coil normal Fan.

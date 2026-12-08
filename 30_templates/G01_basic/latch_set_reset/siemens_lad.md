# Siemens LAD mapping — Tự giữ bằng SET/RST, reset ưu tiên



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện StartPB → coil set Pump.

## r2

Điều kiện (NOT StopOK OR NOT FaultOK) → coil reset Pump.

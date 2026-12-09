# Siemens LAD mapping — Trip mức rất cao tự giữ và khoá đầu ra



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

EN = Enable; ResetBelow := (HighHigh - Hyst). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r2

Điều kiện (Enable AND Reset AND NOT SensorFault AND (PV < ResetBelow)) → coil reset Trip.

## r3

Điều kiện (SensorFault OR (Enable AND (PV > HighHigh))) → coil set Trip.

## r4

Điều kiện (Enable AND RunCmd AND NOT Trip AND NOT SensorFault) → coil normal PumpRun.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

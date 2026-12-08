# Siemens LAD mapping — Nhấp nháy bằng hai TON (0,5 s tắt / 0,5 s sáng)



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance OffTimer: IN=(Enable AND NOT CycleDone); PT=T#500ms. Đọc Q ở network sau.

## r2

TON instance OnTimer: IN=OffTimer.Q; PT=T#500ms. Đọc Q ở network sau.

## r3

Điều kiện OnTimer.Q → coil normal CycleDone.

## r4

Điều kiện OffTimer.Q → coil normal Lamp.

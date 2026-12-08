# Siemens LAD mapping — Một nút nhấn đảo trạng thái đèn (one-shot toggle)



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (PushPB AND NOT InPrev) → coil normal Pulse.

## r2

Điều kiện PushPB → coil normal InPrev.

## r3

Điều kiện ((Pulse AND NOT Light) OR (NOT Pulse AND Light)) → coil normal Light.

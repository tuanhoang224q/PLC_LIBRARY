# Siemens LAD mapping — Khởi động/dừng động cơ tự giữ, có rơ-le nhiệt và đèn báo



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM)) → coil normal KM.

## r2

Điều kiện NOT StartPB → coil normal StartReleasedPrev.

## r3

Điều kiện KM → coil normal RunLamp.

## r4

Điều kiện NOT OverloadOK → coil normal TripLamp.

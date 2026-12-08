# Siemens LAD mapping — Chạy nhấp (jog) và chạy liên tục



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StopOK AND OverloadOK AND NOT JogPB AND (StartPB OR RunLatch)) → coil normal RunLatch.

## r2

Điều kiện (StopOK AND OverloadOK AND (RunLatch OR JogPB)) → coil normal KM.

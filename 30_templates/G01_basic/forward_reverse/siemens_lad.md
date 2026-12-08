# Siemens LAD mapping — Đảo chiều động cơ có khoá chéo và thời gian dừng tối thiểu



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance IdleTimer: IN=(NOT KM_Fwd AND NOT KM_Rev); PT=T#1000ms. Đọc Q ở network sau.

## r2

Điều kiện (StopOK AND OverloadOK AND NOT KM_Rev AND ((FwdPB AND NOT RevPB AND IdleTimer.Q) OR KM_Fwd)) → coil normal KM_Fwd.

## r3

Điều kiện (StopOK AND OverloadOK AND NOT KM_Fwd AND ((RevPB AND NOT FwdPB AND IdleTimer.Q) OR KM_Rev)) → coil normal KM_Rev.

# Siemens LAD mapping — Khởi động sao-tam giác có khoảng hở chuyển mạch



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StopOK AND OverloadOK AND (StartPB OR Run)) → coil normal Run.

## r2

TON instance StarTimer: IN=Run; PT=T#5000ms. Đọc Q ở network sau.

## r3

TON instance GapTimer: IN=StarTimer.Q; PT=T#200ms. Đọc Q ở network sau.

## r4

Điều kiện (Run AND NOT StarTimer.Q AND NOT KM_Delta) → coil normal KM_Star.

## r5

Điều kiện (Run AND GapTimer.Q AND NOT KM_Star) → coil normal KM_Delta.

## r6

Điều kiện Run → coil normal KM_Main.

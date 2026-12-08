# Siemens LAD mapping — Đèn giao thông ngã tư hai hướng A/B có toàn đỏ



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance AGreenTimer: IN=(Run AND NOT CycleDone); PT=T#10000ms. Đọc Q ở network sau.

## r2

TON instance AYellowTimer: IN=AGreenTimer.Q; PT=T#3000ms. Đọc Q ở network sau.

## r3

TON instance ClearABTimer: IN=AYellowTimer.Q; PT=T#1000ms. Đọc Q ở network sau.

## r4

TON instance BGreenTimer: IN=ClearABTimer.Q; PT=T#10000ms. Đọc Q ở network sau.

## r5

TON instance BYellowTimer: IN=BGreenTimer.Q; PT=T#3000ms. Đọc Q ở network sau.

## r6

TON instance ClearBATimer: IN=BYellowTimer.Q; PT=T#1000ms. Đọc Q ở network sau.

## r7

Điều kiện ClearBATimer.Q → coil normal CycleDone.

## r8

Điều kiện (Run AND NOT AGreenTimer.Q) → coil normal AGreen.

## r9

Điều kiện (Run AND AGreenTimer.Q AND NOT AYellowTimer.Q) → coil normal AYellow.

## r10

Điều kiện (NOT AGreen AND NOT AYellow) → coil normal ARed.

## r11

Điều kiện (Run AND ClearABTimer.Q AND NOT BGreenTimer.Q AND NOT AGreen AND NOT AYellow) → coil normal BGreen.

## r12

Điều kiện (Run AND BGreenTimer.Q AND NOT BYellowTimer.Q AND NOT AGreen AND NOT AYellow) → coil normal BYellow.

## r13

Điều kiện (NOT BGreen AND NOT BYellow) → coil normal BRed.

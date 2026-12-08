# Siemens LAD mapping — Đèn giao thông một hướng theo chu kỳ



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance GreenTimer: IN=(Run AND NOT CycleDone); PT=T#10000ms. Đọc Q ở network sau.

## r2

TON instance YellowTimer: IN=GreenTimer.Q; PT=T#3000ms. Đọc Q ở network sau.

## r3

TON instance RedTimer: IN=YellowTimer.Q; PT=T#10000ms. Đọc Q ở network sau.

## r4

Điều kiện RedTimer.Q → coil normal CycleDone.

## r5

Điều kiện (Run AND NOT GreenTimer.Q) → coil normal Green.

## r6

Điều kiện (Run AND GreenTimer.Q AND NOT YellowTimer.Q) → coil normal Yellow.

## r7

Điều kiện (Run AND NOT Green AND NOT Yellow) → coil normal Red.

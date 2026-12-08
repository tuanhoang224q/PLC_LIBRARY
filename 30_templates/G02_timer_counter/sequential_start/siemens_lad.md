# Siemens LAD mapping — Khởi động tuần tự ba động cơ băng tải



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (StopOK AND Overload3OK AND (StartPulse OR Motor3)) → coil normal Motor3.

## r4

Điều kiện (Motor3 AND Overload2OK AND (StartPulse OR Arm2)) → coil normal Arm2.

## r5

TON instance Start2Timer: IN=(Motor3 AND Arm2); PT=T#5000ms. Đọc Q ở network sau.

## r6

Điều kiện (Motor3 AND Arm2 AND Start2Timer.Q) → coil normal Motor2.

## r7

Điều kiện (Motor3 AND Overload2OK AND Overload1OK AND (StartPulse OR Arm1)) → coil normal Arm1.

## r8

TON instance Start1Timer: IN=(Motor2 AND Arm1); PT=T#5000ms. Đọc Q ở network sau.

## r9

Điều kiện (Motor2 AND Arm1 AND Start1Timer.Q) → coil normal Motor1.

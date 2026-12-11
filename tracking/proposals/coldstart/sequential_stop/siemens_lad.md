# Siemens LAD mapping — Dừng tuần tự ba động cơ băng tải để xả hàng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev AND Initialized) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r2_init

Điều kiện (StartPB OR NOT StartPB) → coil normal Initialized.

## r3

Điều kiện (StopOK AND Overload1OK AND Overload2OK AND Overload3OK) → coil normal Healthy.

## r4

Điều kiện (Healthy AND Motor3 AND (StopReqPB OR Drain)) → coil normal Drain.

## r5

Điều kiện (Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3))) → coil normal Run.

## r6

TON instance Stop2Timer: IN=Drain; PT=T#5000ms. Đọc Q ở network sau.

## r7

TON instance Stop3Timer: IN=(Drain AND Stop2Timer.Q); PT=T#5000ms. Đọc Q ở network sau.

## r8

Điều kiện (Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q))) → coil normal Motor3.

## r9

TON instance Start2Timer: IN=(Run AND Motor3); PT=T#5000ms. Đọc Q ở network sau.

## r10

Điều kiện (Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q))) → coil normal Motor2.

## r11

TON instance Start1Timer: IN=(Run AND Motor2); PT=T#5000ms. Đọc Q ở network sau.

## r12

Điều kiện (Run AND Motor2 AND Start1Timer.Q) → coil normal Motor1.

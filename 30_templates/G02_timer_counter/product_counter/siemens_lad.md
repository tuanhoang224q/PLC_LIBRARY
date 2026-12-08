# Siemens LAD mapping — Đếm sản phẩm theo lô 10 và dừng băng tải



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (PartSensor AND NOT PartPrev) → coil normal PartPulse.

## r4

Điều kiện PartSensor → coil normal PartPrev.

## r5

CTU instance BatchCount: CU=(PartPulse AND ConveyorRun AND StopOK AND NOT ResetPB); R=ResetPB; PV=10. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r6

Điều kiện BatchCount.Q → coil normal BatchDone.

## r7

Điều kiện (StopOK AND NOT ResetPB AND NOT BatchDone AND (StartPulse OR ConveyorRun)) → coil normal ConveyorRun.

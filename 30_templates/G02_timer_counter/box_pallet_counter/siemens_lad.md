# Siemens LAD mapping — Đếm 6 sản phẩm/thùng và 4 thùng/pallet



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (PartSensor AND NOT PartPrev) → coil normal PartPulse.

## r2

Điều kiện PartSensor → coil normal PartPrev.

## r3

CTU instance BoxCount: CU=(PartPulse AND NOT BoxFull AND NOT PalletFull AND NOT ResetPB); R=(ResetPB OR BoxFull); PV=6. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r4

Điều kiện BoxCount.Q → coil normal BoxFull.

## r5

CTU instance PalletCount: CU=(BoxFull AND NOT ResetPB); R=ResetPB; PV=4. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r6

Điều kiện PalletCount.Q → coil normal PalletFull.

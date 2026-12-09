# Siemens LAD mapping — Điều khiển bơm theo mức hai ngưỡng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((Level >= REAL#0.0) AND (Level <= REAL#100.0) AND (StartLevel >= REAL#0.0) AND (StartLevel < StopLevel) AND (StopLevel <= REAL#100.0) AND (HighLevel >= REAL#0.0) AND (HighLevel <= REAL#100.0)) → coil normal RangeOK.

## r2

Điều kiện ((Raw >= INT#0) AND (Raw <= INT#4000)) → coil normal RawOK.

## r3

Điều kiện ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Level < StartLevel) OR (AutoDemand AND (Level <= StopLevel)))) → coil normal AutoDemand.

## r4

Điều kiện ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Auto AND AutoDemand) OR (NOT Auto AND ManualRequest))) → coil normal Pump.

## r5

Điều kiện ((Level > HighLevel) OR (Level > REAL#100.0)) → coil normal HighAlarm.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

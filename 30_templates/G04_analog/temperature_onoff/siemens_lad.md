# Siemens LAD mapping — Gia nhiệt hai ngưỡng có khóa quá nhiệt



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

EN = Enable; SPUsed := SP. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r2

EN = (Enable AND (SPUsed < REAL#0.0)); SPUsed := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r3

EN = (Enable AND (SPUsed > REAL#150.0)); SPUsed := REAL#150.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

Điều kiện ((Band > REAL#0.0) AND (Band <= REAL#100.0)) → coil normal BandOK.

## r5

Điều kiện ((Temp >= REAL#-50.0) AND (Temp <= REAL#200.0)) → coil normal TempOK.

## r6

Điều kiện ((Raw >= INT#0) AND (Raw <= INT#4000)) → coil normal RawOK.

## r7

EN = Enable; HalfBand := (Band / REAL#2.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = Enable; LowThreshold := (SPUsed - HalfBand). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = Enable; HighThreshold := (SPUsed + HalfBand). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

Điều kiện (Reset AND NOT SensorFault AND (Temp < OverTempLimit)) → coil reset OverTempTrip.

## r11

Điều kiện (Temp >= OverTempLimit) → coil set OverTempTrip.

## r12

Điều kiện (Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK AND (OverTempLimit > SPUsed) AND ((Temp < LowThreshold) OR (HeatDemand AND (Temp <= HighThreshold)))) → coil normal HeatDemand.

## r13

Điều kiện (HeatDemand AND Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK) → coil normal Heater.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

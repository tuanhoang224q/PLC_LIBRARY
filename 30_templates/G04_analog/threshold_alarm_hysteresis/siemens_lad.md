# Siemens LAD mapping — Cảnh báo ngưỡng cao/thấp có trễ và hysteresis



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

EN = Enable; HighRelease := (High - Hyst). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r2

EN = Enable; LowRelease := (Low + Hyst). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r3

TON instance HighDelay: IN=(Enable AND (PV > High) AND NOT AlarmHigh); PT=T#2000ms. Đọc Q ở network sau.

## r4

TON instance LowDelay: IN=(Enable AND (PV < Low) AND NOT AlarmLow); PT=T#2000ms. Đọc Q ở network sau.

## r5

Điều kiện HighDelay.Q → coil set AlarmHigh.

## r6

Điều kiện (Enable AND (PV < HighRelease)) → coil reset AlarmHigh.

## r7

Điều kiện LowDelay.Q → coil set AlarmLow.

## r8

Điều kiện (Enable AND (PV > LowRelease)) → coil reset AlarmLow.

## r9

Điều kiện ((AlarmHigh OR AlarmLow) AND NOT PreviousAlarm) → coil normal NewAlarm.

## r10

Điều kiện (AlarmHigh OR AlarmLow) → coil normal PreviousAlarm.

## r11

Điều kiện NewAlarm → coil set AlarmUnacked.

## r12

Điều kiện Ack → coil reset AlarmUnacked.

## r13

TON instance BlinkTimer: IN=(Enable AND NOT BlinkReset); PT=T#500ms. Đọc Q ở network sau.

## r14

Điều kiện BlinkTimer.Q → coil normal BlinkReset.

## r15

Điều kiện (BlinkTimer.Q AND NOT BlinkPhase) → coil normal BlinkRise.

## r16

Điều kiện (BlinkTimer.Q AND BlinkPhase) → coil normal BlinkFall.

## r17

Điều kiện BlinkRise → coil set BlinkPhase.

## r18

Điều kiện BlinkFall → coil reset BlinkPhase.

## r19

Điều kiện (Enable AND (AlarmHigh OR AlarmLow) AND (NOT AlarmUnacked OR BlinkPhase)) → coil normal AlarmLamp.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

# Siemens LAD mapping — Đếm giờ chạy và bảo trì động cơ



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (RestoreReq AND NOT Initialized) → coil normal RestoreActive.

## r2

Điều kiện (RestoreActive AND ((RestoreHours < DINT#0) OR (RestoreSinceService < DINT#0) OR (RestoreSeconds < INT#0) OR (RestoreSeconds > INT#3599))) → coil set RestoreFault.

## r3

EN = RestoreActive; Hours := LIMIT(DINT#0, RestoreHours, DINT#2147483647). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = RestoreActive; HoursSinceService := LIMIT(DINT#0, RestoreSinceService, DINT#2147483647). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = RestoreActive; Seconds := LIMIT(INT#0, RestoreSeconds, INT#3599). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

Điều kiện (ServiceInterval <= DINT#0) → coil normal ConfigFault.

## r7

TON instance SecondTimer: IN=(MotorRunning AND Initialized AND NOT Tick); PT=T#1000ms. Đọc Q ở network sau.

## r8

Điều kiện (SecondTimer.Q AND MotorRunning) → coil normal Tick.

## r9

Điều kiện (Tick AND (Seconds >= INT#3599)) → coil normal Rollover.

## r10

EN = (Tick AND NOT Rollover); Seconds := LINT_TO_INT((INT_TO_LINT(Seconds) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = Rollover; Seconds := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = (Rollover AND (Hours < DINT#2147483647)); Hours := LINT_TO_DINT((DINT_TO_LINT(Hours) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = (Rollover AND (HoursSinceService < DINT#2147483647)); HoursSinceService := LINT_TO_DINT((DINT_TO_LINT(HoursSinceService) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

Điều kiện (Initialized AND ServiceAck AND NOT PrevServiceAck AND AckAuthorized) → coil normal AckPulse.

## r15

EN = AckPulse; HoursSinceService := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = (Initialized OR RestoreActive); Minutes := LINT_TO_INT((INT_TO_LINT(Seconds) / INT_TO_LINT(INT#60))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

Điều kiện (HoursSinceService >= ServiceInterval) → coil normal ServiceDue.

## r18

Điều kiện ServiceAck → coil normal PrevServiceAck.

## r19

Điều kiện NOT Initialized → coil set Initialized.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

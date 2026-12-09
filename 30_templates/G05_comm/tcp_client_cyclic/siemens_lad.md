# Siemens LAD mapping — Modbus TCP client đọc holding register chu kỳ



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện Enable → coil normal ConnReq.

## r2

Điều kiện NOT Enable → coil normal DisconnectReq.

## r3

TON instance CycleTimer: IN=(Enable AND Connected AND NOT CycleReset); PT=T#500ms. Đọc Q ở network sau.

## r4

Điều kiện CycleTimer.Q → coil normal CycleReset.

## r5

Điều kiện (Enable AND Connected AND NOT DrvBusy AND CycleTimer.Q) → coil normal DrvReq.

## r6

Điều kiện (DrvDone AND NOT DonePrev) → coil normal DoneRise.

## r7

Điều kiện (DrvError AND NOT ErrorPrev) → coil normal ErrorRise.

## r8

Điều kiện DrvDone → coil normal DonePrev.

## r9

Điều kiện DrvError → coil normal ErrorPrev.

## r10

EN = (Enable AND DoneRise); AppData := DrvData. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (Enable AND ErrorRise AND (ErrorStreak < INT#3)); ErrorStreak := LINT_TO_INT((INT_TO_LINT(ErrorStreak) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = (Enable AND ErrorRise); LastError := DrvErrCode. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = (Enable AND DoneRise); ErrorStreak := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = NOT Enable; ErrorStreak := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

Điều kiện (Enable AND (ErrorStreak >= INT#3)) → coil normal LinkFault.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

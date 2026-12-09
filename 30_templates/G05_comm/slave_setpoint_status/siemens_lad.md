# Siemens LAD mapping — slave setpoint status



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((SpRequest >= INT#0) AND (SpRequest <= INT#1000)) → coil normal InRange.

## r2

Điều kiện (Enable AND Remote AND InRange) → coil normal Accept.

## r3

Điều kiện (Enable AND Remote AND NOT InRange) → coil normal RejectRange.

## r4

Điều kiện (Enable AND NOT Remote) → coil normal RejectLocal.

## r5

Điều kiện (RejectRange OR RejectLocal) → coil normal SpReject.

## r6

EN = Accept; SpApplied := SpRequest. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = (Enable OR NOT Enable); StatusWord := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = (Enable AND Running); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (Enable AND Fault); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (Enable AND Remote); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#4))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (Enable AND SpReject); StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#8))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

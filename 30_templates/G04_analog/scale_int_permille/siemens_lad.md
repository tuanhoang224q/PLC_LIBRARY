# Siemens LAD mapping — scale_int_permille



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND (RawMax <= RawMin)) → coil set ConfigFault.

## r2

Điều kiện (Enable AND (RawMax > RawMin)) → coil reset ConfigFault.

## r3

EN = Enable; RawWide := INT_TO_DINT(Raw). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = Enable; MinWide := INT_TO_DINT(RawMin). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = Enable; MaxWide := INT_TO_DINT(RawMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = Enable; Delta := LINT_TO_DINT((DINT_TO_LINT(RawWide) - DINT_TO_LINT(MinWide))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = Enable; Span := LINT_TO_DINT((DINT_TO_LINT(MaxWide) - DINT_TO_LINT(MinWide))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Numerator := LINT_TO_DINT((DINT_TO_LINT(Delta) * DINT_TO_LINT(DINT#1000))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Quotient := LINT_TO_DINT((DINT_TO_LINT(Numerator) / DINT_TO_LINT(Span))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (Enable AND NOT ConfigFault AND (Span <> DINT#0)); Permille := LIMIT(DINT#0, Quotient, DINT#1000). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

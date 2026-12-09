# Siemens LAD mapping — analog_compare_alarm



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND ((Level > REAL#100.0) OR (Count > DINT#100))) → coil normal GT.

## r2

Điều kiện (Enable AND ((Level >= REAL#100.0) OR (Count >= DINT#100))) → coil normal GE.

## r3

Điều kiện (Enable AND ((Level < REAL#100.0) OR (Count < DINT#100))) → coil normal LT.

## r4

Điều kiện (Enable AND ((Level <= REAL#100.0) OR (Count <= DINT#100))) → coil normal LE.

## r5

Điều kiện (Enable AND (Raw = INT#100)) → coil normal EQ.

## r6

Điều kiện (Enable AND (Raw <> INT#100)) → coil normal NE.

## r7

EN = Enable; Clamp := Level. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = (Enable AND (Clamp < REAL#0.0)); Clamp := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (Enable AND (Clamp > REAL#100.0)); Clamp := REAL#100.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

TON instance Timed: IN=(Level >= REAL#100.0); PT=T#100ms. Đọc Q ở network sau.

## r11

Điều kiện Timed.Q → coil normal Done.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

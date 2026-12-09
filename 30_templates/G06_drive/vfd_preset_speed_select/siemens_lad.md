# Siemens LAD mapping — VFD four preset speed selection



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((Sel >= INT#1) AND (Sel <= INT#4)) → coil normal SelValid.

## r2

Điều kiện NOT SelValid → coil normal SelFault.

## r3

Điều kiện ((FreqMin >= REAL#0.0) AND (FreqMax >= FreqMin) AND (FreqMax <= REAL#300.0)) → coil normal BoundsOK.

## r4

Điều kiện NOT BoundsOK → coil normal ConfigFault.

## r5

Điều kiện (Enable AND StopOK AND OverloadOK AND CommOK AND NOT DrvFault AND BoundsOK) → coil normal Safe.

## r6

Điều kiện (Safe AND NOT RunRequest) → coil set Armed.

## r7

Điều kiện NOT Safe → coil reset Armed.

## r8

EN = (SelValid AND (Sel = INT#1)); SelectedHz := Preset1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (SelValid AND (Sel = INT#2)); SelectedHz := Preset2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (SelValid AND (Sel = INT#3)); SelectedHz := Preset3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (SelValid AND (Sel = INT#4)); SelectedHz := Preset4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = BoundsOK; ClampedHz := SelectedHz. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = (BoundsOK AND (ClampedHz < FreqMin)); ClampedHz := FreqMin. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = (BoundsOK AND (ClampedHz > FreqMax)); ClampedHz := FreqMax. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = BoundsOK; HundredHz := (ClampedHz * REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = BoundsOK; FreqRef := DINT_TO_INT(TRUNC(HundredHz)). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = NOT BoundsOK; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

Điều kiện (Safe AND Armed AND RunRequest) → coil normal DrvRun.

## r19

Điều kiện (DrvRun AND NOT RunRequest) → coil normal DrvRev.

## r20

Điều kiện (ResetReq AND NOT RunRequest AND CommOK AND Enable AND StopOK) → coil normal FaultReset.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

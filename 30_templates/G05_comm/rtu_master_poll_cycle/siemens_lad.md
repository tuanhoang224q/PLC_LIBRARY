# Siemens LAD mapping — RTU master: poll vòng tròn ba request



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND Active AND DrvDone AND NOT DrvError) → coil normal Good.

## r2

Điều kiện (Enable AND Active AND DrvError) → coil normal Bad.

## r3

Điều kiện (Good OR Bad) → coil normal Complete.

## r4

Điều kiện (Good AND (ReqIndex = INT#1)) → coil set DataValid_1.

## r5

Điều kiện (Bad AND (ReqIndex = INT#1)) → coil reset DataValid_1.

## r6

Điều kiện NOT Enable → coil reset DataValid_1.

## r7

Điều kiện (Good AND (ReqIndex = INT#2)) → coil set DataValid_2.

## r8

Điều kiện (Bad AND (ReqIndex = INT#2)) → coil reset DataValid_2.

## r9

Điều kiện NOT Enable → coil reset DataValid_2.

## r10

Điều kiện (Good AND (ReqIndex = INT#3)) → coil set DataValid_3.

## r11

Điều kiện (Bad AND (ReqIndex = INT#3)) → coil reset DataValid_3.

## r12

Điều kiện NOT Enable → coil reset DataValid_3.

## r13

EN = (ReqIndex = INT#1); NextIndex := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = (ReqIndex = INT#2); NextIndex := INT#3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = (ReqIndex = INT#3); NextIndex := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = Complete; ReqIndex := NextIndex. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

Điều kiện Complete → coil reset Active.

## r18

TON instance GapTimer: IN=(Enable AND Gap); PT=T#200ms. Đọc Q ở network sau.

## r19

Điều kiện GapTimer.Q → coil normal GapReady.

## r20

Điều kiện GapReady → coil reset Gap.

## r21

Điều kiện Complete → coil set Gap.

## r22

EN = (Enable AND (ReqIndex < INT#1)); ReqIndex := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

Điều kiện (Enable AND NOT Active AND NOT Gap AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError) → coil set Active.

## r24

EN = NOT Enable; ReqIndex := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

Điều kiện NOT Enable → coil reset Active.

## r26

Điều kiện NOT Enable → coil reset Gap.

## r27

EN = (Enable AND (ReqIndex = INT#3)); WriteWord := Setpoint. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

Điều kiện (Enable AND Active) → coil normal DrvReq.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

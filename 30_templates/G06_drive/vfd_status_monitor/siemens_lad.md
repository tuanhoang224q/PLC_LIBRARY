# Siemens LAD mapping — Giám sát tần số, dòng và cảnh báo VFD



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable OR NOT Enable) → coil normal Always.

## r2

Điều kiện (Enable AND StopOK AND CommOK AND NOT DrvFault) → coil normal Healthy.

## r3

EN = Always; FreqOutHz := INT_TO_REAL(FreqOut). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = Always; FreqOutHz := (FreqOutHz / REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = Always; CurrentAmp := INT_TO_REAL(CurrentOut). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = Always; CurrentAmp := (CurrentAmp / REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = Always; FreqOutD := INT_TO_DINT(FreqOut). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = Always; FreqRefD := INT_TO_DINT(FreqRef). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = Always; Diff := LINT_TO_DINT((DINT_TO_LINT(FreqOutD) - DINT_TO_LINT(FreqRefD))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = Always; AbsDiff := Diff. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (Diff < DINT#0); AbsDiff := LINT_TO_DINT((DINT_TO_LINT(DINT#0) - DINT_TO_LINT(Diff))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

TON instance AtSpeedTimer: IN=(Healthy AND DrvRunning AND (AbsDiff < DINT#50)); PT=T#1000ms. Đọc Q ở network sau.

## r13

Điều kiện (Healthy AND AtSpeedTimer.Q) → coil normal AtSpeed.

## r14

EN = Always; FreqRefReal := INT_TO_REAL(FreqRef). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = Always; FreqRefReal := (FreqRefReal / REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = Always; StallLimit := (FreqRefReal * REAL#0.2). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

Điều kiện (Healthy AND DrvRunning AND (FreqRef > INT#0) AND (FreqOutHz < StallLimit)) → coil normal StallCondition.

## r18

TON instance StallTimer: IN=StallCondition; PT=T#5000ms. Đọc Q ở network sau.

## r19

Điều kiện (Healthy AND DrvRunning AND (CurrentOut > INT#1000)) → coil normal OverCondition.

## r20

TON instance CurrentTimer: IN=OverCondition; PT=T#2000ms. Đọc Q ở network sau.

## r21

Điều kiện (Ack AND NOT PrevAck) → coil normal AckEdge.

## r22

Điều kiện Ack → coil normal PrevAck.

## r23

Điều kiện StallTimer.Q → coil set StallAlarm.

## r24

Điều kiện (AckEdge AND NOT StallCondition) → coil reset StallAlarm.

## r25

Điều kiện CurrentTimer.Q → coil set OverCurrentWarn.

## r26

Điều kiện (AckEdge AND NOT OverCondition) → coil reset OverCurrentWarn.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

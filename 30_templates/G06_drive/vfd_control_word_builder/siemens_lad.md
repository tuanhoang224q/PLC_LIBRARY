# Siemens LAD mapping — vfd_control_word_builder



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT Off2Req AND NOT Off3Req) → coil normal Permissive.

## r2

Điều kiện (RunReq AND NOT PrevRun) → coil normal StartEdge.

## r3

Điều kiện NOT Permissive → coil reset RunLatched.

## r4

Điều kiện NOT RunReq → coil reset RunLatched.

## r5

Điều kiện (StartEdge AND Permissive) → coil set RunLatched.

## r6

Điều kiện (DrvRun AND ((RevReq AND NOT PrevRev) OR (NOT RevReq AND PrevRev))) → coil normal DirectionChanged.

## r7

Điều kiện DirectionChanged → coil reset RunLatched.

## r8

Điều kiện (RunLatched AND Permissive) → coil normal DrvRun.

## r9

Điều kiện (DrvRun AND RevReq) → coil normal DrvRev.

## r10

Điều kiện (ResetReq AND NOT PrevReset) → coil normal AckEdge.

## r11

Điều kiện (AckEdge AND NOT DrvRun AND NOT RunReq AND Enable AND StopOK AND CommOK) → coil normal FaultReset.

## r12

Điều kiện (Enable AND StopOK AND CommOK AND NOT Off2Req) → coil normal Off2OK.

## r13

Điều kiện (Enable AND StopOK AND CommOK AND NOT Off3Req) → coil normal Off3OK.

## r14

Điều kiện DrvRun → coil normal OnBit.

## r15

Điều kiện Permissive → coil normal EnableBit.

## r16

Điều kiện DrvRev → coil normal DirBit.

## r17

EN = Always; FreqRef := LIMIT(INT#0, FreqMax, INT#5000). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = Always; FreqRef := LIMIT(INT#0, FreqCmd, FreqRef). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = NOT DrvRun; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = Always; WOn := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = OnBit; WOn := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = Always; WOff2 := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = Off2OK; WOff2 := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = Always; WOff3 := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = Off3OK; WOff3 := INT#4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = Always; WEnable := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

EN = EnableBit; WEnable := INT#8. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

EN = Always; WAck := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = FaultReset; WAck := INT#16. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = Always; WDir := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = DirBit; WDir := INT#32. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(WOn) + INT_TO_LINT(WOff2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WOff3))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WEnable))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WAck))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = Always; CtrlWord := LINT_TO_INT((INT_TO_LINT(CtrlWord) + INT_TO_LINT(WDir))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

Điều kiện RunReq → coil normal PrevRun.

## r38

Điều kiện ResetReq → coil normal PrevReset.

## r39

Điều kiện RevReq → coil normal PrevRev.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

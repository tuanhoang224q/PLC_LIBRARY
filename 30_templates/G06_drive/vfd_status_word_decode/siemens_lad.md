# Siemens LAD mapping — vfd_status_word_decode



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

EN = Always; UnsignedStatus := INT_TO_DINT(StatusWord). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r2

EN = (UnsignedStatus < DINT#0); UnsignedStatus := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) + DINT_TO_LINT(DINT#65536))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r3

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Ready.

## r8

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Running.

## r13

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#4))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Fault.

## r18

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#8))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Warning.

## r23

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#16))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal AtSetpoint.

## r28

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#32))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit5.

## r33

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#64))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit6.

## r38

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#128))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r39

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r40

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r41

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r42

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit7.

## r43

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#256))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r44

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r45

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r46

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r47

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit8.

## r48

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#512))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r49

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r50

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r51

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r52

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit9.

## r53

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#1024))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r54

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r55

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r56

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r57

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit10.

## r58

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#2048))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r59

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r60

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r61

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r62

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit11.

## r63

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#4096))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r64

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r65

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r66

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r67

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit12.

## r68

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#8192))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r69

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r70

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r71

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r72

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit13.

## r73

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#16384))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r74

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r75

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r76

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r77

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit14.

## r78

EN = Always; Quotient := LINT_TO_DINT((DINT_TO_LINT(UnsignedStatus) / DINT_TO_LINT(DINT#32768))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r79

EN = Always; Half := LINT_TO_DINT((DINT_TO_LINT(Quotient) / DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r80

EN = Always; Twice := LINT_TO_DINT((DINT_TO_LINT(Half) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r81

EN = Always; Remainder := LINT_TO_DINT((DINT_TO_LINT(Quotient) - DINT_TO_LINT(Twice))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r82

Điều kiện (CommOK AND (Remainder = DINT#1)) → coil normal Bit15.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

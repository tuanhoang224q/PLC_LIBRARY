# Siemens LAD mapping — Chẩn đoán lỗi driver Modbus chuẩn hóa



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (ResetPB AND NOT ResetPrev) → coil normal ResetRise.

## r2

Điều kiện ResetPB → coil normal ResetPrev.

## r3

Điều kiện (DrvError AND NOT ErrorPrev) → coil normal ErrorRise.

## r4

Điều kiện (DrvDone AND NOT DonePrev) → coil normal DoneRise.

## r5

Điều kiện DrvError → coil normal ErrorPrev.

## r6

Điều kiện DrvDone → coil normal DonePrev.

## r7

Điều kiện (Enable AND NOT ResetRise AND ErrorRise AND NOT DrvDone) → coil normal CountEvent.

## r8

Điều kiện (Enable AND NOT ResetRise AND DoneRise) → coil normal SuccessEvent.

## r9

EN = (AlarmN < INT#1); ClampedN := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (AlarmN > INT#10); ClampedN := INT#10. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = ((AlarmN >= INT#1) AND (AlarmN <= INT#10)); ClampedN := AlarmN. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

Điều kiện (CountEvent AND (ErrClass >= INT#1) AND (ErrClass <= INT#4)) → coil normal IsException.

## r13

Điều kiện (CountEvent AND (ErrClass = INT#10)) → coil normal IsTimeout.

## r14

Điều kiện (CountEvent AND (ErrClass = INT#11)) → coil normal IsFrame.

## r15

Điều kiện (CountEvent AND (ErrClass = INT#20)) → coil normal IsConfig.

## r16

Điều kiện (CountEvent AND NOT IsException AND NOT IsTimeout AND NOT IsFrame AND NOT IsConfig) → coil normal IsUnknown.

## r17

EN = (CountEvent AND (TotalErrors < INT#32767)); TotalErrors := LINT_TO_INT((INT_TO_LINT(TotalErrors) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = (IsException AND (ExceptionCount < INT#32767)); ExceptionCount := LINT_TO_INT((INT_TO_LINT(ExceptionCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = (IsTimeout AND (TimeoutCount < INT#32767)); TimeoutCount := LINT_TO_INT((INT_TO_LINT(TimeoutCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = (IsFrame AND (FrameCount < INT#32767)); FrameCount := LINT_TO_INT((INT_TO_LINT(FrameCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = (IsConfig AND (ConfigCount < INT#32767)); ConfigCount := LINT_TO_INT((INT_TO_LINT(ConfigCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = (IsUnknown AND (UnknownCount < INT#32767)); UnknownCount := LINT_TO_INT((INT_TO_LINT(UnknownCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = (CountEvent AND (ConsecErr < INT#32767)); ConsecErr := LINT_TO_INT((INT_TO_LINT(ConsecErr) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = CountEvent; LastErrClass := ErrClass. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = SuccessEvent; ConsecErr := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

Điều kiện (CountEvent AND (ConsecErr >= ClampedN)) → coil set CommAlarm.

## r27

Điều kiện SuccessEvent → coil reset CommAlarm.

## r28

Điều kiện IsConfig → coil set ConfigAlarm.

## r29

EN = ResetRise; TotalErrors := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = ResetRise; ExceptionCount := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = ResetRise; TimeoutCount := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = ResetRise; FrameCount := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

EN = ResetRise; ConfigCount := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

EN = ResetRise; UnknownCount := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = ResetRise; ConsecErr := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = ResetRise; LastErrClass := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

Điều kiện ResetRise → coil reset CommAlarm.

## r38

Điều kiện ResetRise → coil reset ConfigAlarm.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

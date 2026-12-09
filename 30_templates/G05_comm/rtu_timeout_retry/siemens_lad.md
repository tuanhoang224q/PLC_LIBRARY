# Siemens LAD mapping — RTU master: watchdog timeout và retry ba lần



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND Active AND DrvDone AND NOT DrvError) → coil normal Good.

## r2

Điều kiện (Enable AND Active AND DrvError) → coil normal Bad.

## r3

TON instance Watchdog: IN=(Enable AND Active AND NOT DrvDone AND NOT DrvError); PT=T#500ms. Đọc Q ở network sau.

## r4

Điều kiện (Enable AND Active AND Watchdog.Q AND NOT DrvDone AND NOT DrvError) → coil normal TimedOut.

## r5

Điều kiện Bad → coil normal DriverFailure.

## r6

Điều kiện TimedOut → coil normal AppTimeout.

## r7

Điều kiện (Bad OR TimedOut) → coil normal FailEvent.

## r8

Điều kiện (Good OR FailEvent) → coil normal Complete.

## r9

CTU instance Attempts: CU=FailEvent; R=(Good OR NOT Enable OR CommFault); PV=3. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r10

Điều kiện (FailEvent AND Attempts.Q) → coil normal Trip.

## r11

Điều kiện Trip → coil set CommFault.

## r12

Điều kiện Good → coil set Recovered.

## r13

Điều kiện Trip → coil reset Recovered.

## r14

Điều kiện (Ack AND Recovered AND Enable) → coil reset CommFault.

## r15

Điều kiện (Ack AND Recovered AND Enable) → coil reset Recovered.

## r16

Điều kiện NOT Enable → coil reset Recovered.

## r17

Điều kiện Good → coil set DataValid.

## r18

Điều kiện FailEvent → coil reset DataValid.

## r19

Điều kiện NOT Enable → coil reset DataValid.

## r20

EN = (FailEvent AND (FailureCount < INT#32767)); FailureCount := LINT_TO_INT((INT_TO_LINT(FailureCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = (Bad AND (DriverErrorCount < INT#32767)); DriverErrorCount := LINT_TO_INT((INT_TO_LINT(DriverErrorCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = (TimedOut AND (TimeoutCount < INT#32767)); TimeoutCount := LINT_TO_INT((INT_TO_LINT(TimeoutCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = Bad; LastErrCode := DrvErrCode. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = TimedOut; LastErrCode := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = Bad; LastFailure := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = TimedOut; LastFailure := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

Điều kiện Complete → coil reset Active.

## r28

TON instance GapTimer: IN=(Enable AND Gap); PT=T#200ms. Đọc Q ở network sau.

## r29

Điều kiện GapTimer.Q → coil reset Gap.

## r30

Điều kiện Complete → coil set Gap.

## r31

Điều kiện (Enable AND NOT Active AND NOT Gap AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError) → coil set Active.

## r32

Điều kiện NOT Enable → coil reset Active.

## r33

Điều kiện NOT Enable → coil reset Gap.

## r34

EN = Enable; ReqIndex := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

Điều kiện (Enable AND Active) → coil normal DrvReq.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

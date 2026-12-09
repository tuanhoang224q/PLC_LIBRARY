# Siemens LAD mapping — Trạm bơm áp suất PI và biến tần



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((Raw < INT#0) OR (Raw > INT#27648)) → coil normal SensorFault.

## r2

EN = NOT SensorFault; RawReal := INT_TO_REAL(Raw). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r3

EN = (NOT SensorFault AND (RawSpan > REAL#0.0)); Normalized := (RawReal / RawSpan). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = NOT SensorFault; Pressure := (Normalized * REAL#16.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

Điều kiện (EStopOK AND StopOK AND OverloadOK AND SumpOK AND HighSwitchOK AND CommOK AND NOT DrvFault AND NOT SensorFault) → coil normal HealthyBase.

## r6

TON instance FeedbackTimer: IN=(DrvRun AND NOT DrvRunning AND EStopOK AND StopOK); PT=T#1000ms. Đọc Q ở network sau.

## r7

TON instance LowTimer: IN=(DrvRun AND DrvRunning AND NOT SensorFault AND EStopOK AND StopOK AND (Pressure < REAL#4.0)); PT=T#10000ms. Đọc Q ở network sau.

## r8

Điều kiện (Reset AND NOT PrevReset AND NOT Start AND NOT DrvRun AND HealthyBase) → coil normal ResetAllowed.

## r9

Điều kiện (NOT HighSwitchOK OR (NOT SensorFault AND (Pressure >= REAL#12.0))) → coil normal HighCause.

## r10

Điều kiện (ResetAllowed AND (Pressure <= REAL#11.5)) → coil normal HighReset.

## r11

Điều kiện (HighCause OR (HighTrip AND NOT HighReset)) → coil normal HighTrip.

## r12

Điều kiện (LowTimer.Q OR (LowTrip AND NOT ResetAllowed)) → coil normal LowTrip.

## r13

Điều kiện (NOT OverloadOK OR NOT SumpOK OR NOT CommOK OR DrvFault OR SensorFault OR FeedbackTimer.Q) → coil normal FaultCause.

## r14

Điều kiện (FaultCause OR (FaultTrip AND NOT ResetAllowed)) → coil normal FaultTrip.

## r15

Điều kiện (HighTrip OR LowTrip OR FaultTrip) → coil normal Alarm.

## r16

Điều kiện (HealthyBase AND NOT Alarm) → coil normal MasterEnable.

## r17

Điều kiện (MasterEnable AND NOT Reset AND (DrvRun OR (Start AND Armed))) → coil normal DrvRun.

## r18

Điều kiện (NOT Start AND MasterEnable AND NOT Reset) → coil normal Armed.

## r19

Điều kiện Reset → coil normal PrevReset.

## r20

TON instance TickTimer: IN=(DrvRun AND Auto AND NOT Sample); PT=T#100ms. Đọc Q ở network sau.

## r21

Điều kiện TickTimer.Q → coil normal Sample.

## r22

EN = DrvRun; Error := (REAL#6.0 - Pressure). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = DrvRun; P := (Error * REAL#8.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = NOT DrvRun; I := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = NOT DrvRun; TargetHz := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = (DrvRun AND NOT Auto); TargetRef := LIMIT(INT#1000, ManualRef, INT#5000). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

EN = (DrvRun AND NOT Auto); ManualReal := INT_TO_REAL(TargetRef). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

EN = (DrvRun AND NOT Auto); TargetHz := (ManualReal * REAL#0.01). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = Sample; Sum := (P + I). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

Điều kiện (Sample AND (((Error > REAL#0.0) AND (Sum < REAL#50.0)) OR ((Error < REAL#0.0) AND (Sum > REAL#10.0)))) → coil normal Integrate.

## r31

EN = Integrate; DeltaI := (Error * REAL#1.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = Integrate; I := (I + DeltaI). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

EN = Sample; TargetHz := (P + I). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

EN = (DrvRun AND (TargetHz < REAL#10.0)); TargetHz := REAL#10.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = (DrvRun AND (TargetHz > REAL#50.0)); TargetHz := REAL#50.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = (DrvRun AND NOT Auto); I := (TargetHz - P). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

EN = (DrvRun AND Auto); Scaled := (TargetHz * REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r38

EN = (DrvRun AND Auto); TargetRef := DINT_TO_INT(TRUNC(Scaled)). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r39

EN = DrvRun; RampDelta := LINT_TO_INT((INT_TO_LINT(TargetRef) - INT_TO_LINT(FreqRef))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r40

EN = (DrvRun AND (RampDelta > INT#200)); FreqRef := LINT_TO_INT((INT_TO_LINT(FreqRef) + INT_TO_LINT(INT#200))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r41

EN = (DrvRun AND (RampDelta < INT#-200)); FreqRef := LINT_TO_INT((INT_TO_LINT(FreqRef) - INT_TO_LINT(INT#200))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r42

EN = (DrvRun AND (RampDelta >= INT#-200) AND (RampDelta <= INT#200)); FreqRef := TargetRef. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r43

EN = (DrvRun AND (FreqRef < INT#1000)); FreqRef := INT#1000. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r44

EN = NOT DrvRun; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

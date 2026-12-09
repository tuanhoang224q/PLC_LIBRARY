# Siemens LAD mapping — Trạm cấp liệu phễu đo mức siêu âm



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (NOT SignalOK OR (Raw < INT#0) OR (Raw > INT#27648)) → coil normal SensorFault.

## r02

EN = NOT SensorFault; RawReal := INT_TO_REAL(Raw). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r03

EN = (NOT SensorFault AND (RawSpan > REAL#0.0)); Fraction := (RawReal / RawSpan). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r04

EN = NOT SensorFault; DistanceIn := (Fraction * REAL#9.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r05

EN = NOT SensorFault; DistanceIn := (DistanceIn + REAL#3.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r06

EN = NOT SensorFault; InstantLevel := (REAL#1.0 - Fraction). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r07

EN = NOT SensorFault; InstantLevel := (InstantLevel * REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r08

EN = NOT SensorFault; Delta := (InstantLevel - Level). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r09

EN = NOT SensorFault; WeightedDelta := (Delta * REAL#0.5). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = NOT SensorFault; Level := (Level + WeightedDelta). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (NOT SensorFault AND NOT Initialized); Level := InstantLevel. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

Điều kiện NOT SensorFault → coil set Initialized.

## r13

TON instance LowDelay: IN=(NOT SensorFault AND (Level < REAL#25.0)); PT=T#300ms. Đọc Q ở network sau.

## r14

TON instance HighDelay: IN=(NOT SensorFault AND (Level > REAL#75.0)); PT=T#300ms. Đọc Q ở network sau.

## r15

Điều kiện LowDelay.Q → coil set LowAlarm.

## r16

Điều kiện (NOT SensorFault AND (Level >= REAL#37.5)) → coil reset LowAlarm.

## r17

Điều kiện HighDelay.Q → coil set HighAlarm.

## r18

Điều kiện (NOT SensorFault AND (Level <= REAL#62.5)) → coil reset HighAlarm.

## r19

Điều kiện ((Auto AND NOT PrevAuto) OR (NOT Auto AND PrevAuto)) → coil normal ModeChanged.

## r20

Điều kiện (EStopOK AND StopOK AND OverloadOK AND NOT SensorFault AND HighSwitchOK) → coil normal Healthy.

## r21

Điều kiện (Reset AND NOT PrevReset AND NOT Start AND NOT ManualFeed AND Healthy) → coil normal ResetAllowed.

## r22

Điều kiện (ResetAllowed AND (InstantLevel <= REAL#75.0)) → coil reset HighTrip.

## r23

Điều kiện (NOT HighSwitchOK OR (NOT SensorFault AND (InstantLevel >= REAL#87.5))) → coil set HighTrip.

## r24

EN = NOT SensorFault; RiseAmount := (InstantLevel - ProgressBase). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

Điều kiện (RiseAmount >= REAL#2.0) → coil normal Progress.

## r26

EN = (NOT SensorFault AND (NOT FeedCmd OR Progress)); ProgressBase := InstantLevel. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

TON instance ProgressTimer: IN=(FeedCmd AND Healthy AND NOT Progress AND NOT ModeChanged AND NOT Reset); PT=T#2000ms. Đọc Q ở network sau.

## r28

Điều kiện ResetAllowed → coil reset TimeoutFault.

## r29

Điều kiện ProgressTimer.Q → coil set TimeoutFault.

## r30

Điều kiện (Healthy AND NOT HighTrip AND NOT TimeoutFault AND NOT Reset) → coil normal MasterEnable.

## r31

Điều kiện (MasterEnable AND NOT ModeChanged AND (RunEnabled OR (Start AND StartReleased))) → coil normal RunEnabled.

## r32

Điều kiện (RunEnabled AND Auto AND ((Level < REAL#25.0) OR (AutoDemand AND (Level <= REAL#75.0)))) → coil normal AutoDemand.

## r33

Điều kiện (MasterEnable AND RunEnabled AND (AutoDemand OR (NOT Auto AND ManualFeed AND (Level <= REAL#75.0)))) → coil normal FeedCmd.

## r34

Điều kiện (SensorFault OR HighTrip OR TimeoutFault OR NOT EStopOK OR NOT OverloadOK) → coil normal AlarmLamp.

## r35

Điều kiện FeedCmd → coil normal RunLamp.

## r36

Điều kiện Auto → coil normal PrevAuto.

## r37

Điều kiện NOT Start → coil normal StartReleased.

## r38

Điều kiện Reset → coil normal PrevReset.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

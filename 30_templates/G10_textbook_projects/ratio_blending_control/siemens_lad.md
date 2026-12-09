# Siemens LAD mapping — Điều khiển pha trộn sơn theo tỷ lệ lưu lượng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (NOT BaseSensorOK OR (BaseFlow < REAL#0.0) OR (BaseFlow > REAL#100.0)) → coil normal BaseFault.

## r02

Điều kiện (NOT PigmentSensorOK OR (PigmentFlow < REAL#0.0) OR (PigmentFlow > REAL#60.0)) → coil normal PigmentFault.

## r03

Điều kiện (Reset AND NOT PrevReset AND EStopOK AND StopOK AND NOT BaseFault AND NOT PigmentFault AND NOT Start) → coil normal ResetAllowed.

## r04

Điều kiện ResetAllowed → coil reset Trip.

## r05

Điều kiện (NOT EStopOK OR BaseFault OR PigmentFault) → coil set Trip.

## r06

Điều kiện (EStopOK AND StopOK AND NOT Trip) → coil normal MasterEnable.

## r07

Điều kiện (MasterEnable AND NOT Reset AND (RunRequest OR (Armed AND Start))) → coil normal RunRequest.

## r08

Điều kiện (NOT Start AND MasterEnable AND NOT Reset) → coil normal Armed.

## r09

Điều kiện Reset → coil normal PrevReset.

## r10

Điều kiện (NOT BaseFault AND (BaseFlow > REAL#5.0)) → coil normal BaseFlowOK.

## r11

TON instance BaseTimer: IN=(RunRequest AND BaseFlowOK); PT=T#3000ms. Đọc Q ở network sau.

## r12

Điều kiện BaseTimer.Q → coil normal BaseReady.

## r13

Điều kiện (RunRequest AND BaseReady) → coil normal PigmentPermit.

## r14

Điều kiện (BaseFlowOK AND NOT PigmentFault) → coil normal RatioValid.

## r15

EN = RatioValid; RatioSet := RatioRequest. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = NOT RatioValid; RatioSet := REAL#0.125. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = (RatioSet < REAL#0.125); RatioSet := REAL#0.125. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = (RatioSet > REAL#0.5); RatioSet := REAL#0.5. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = RatioValid; PigmentSP := (RatioSet * BaseFlow). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = NOT RatioValid; PigmentSP := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = (PigmentSP > REAL#30.0); PigmentSP := REAL#30.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = (RatioValid AND (BaseFlow > REAL#0.0)); ActualRatio := (PigmentFlow / BaseFlow). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = NOT RatioValid; ActualRatio := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = PigmentPermit; LowFlow := (PigmentSP - REAL#0.5). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = PigmentPermit; HighFlow := (PigmentSP + REAL#0.5). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

Điều kiện (PigmentPermit AND Auto AND ((PigmentFlow < LowFlow) OR (AutoValve AND (PigmentFlow < HighFlow)))) → coil normal AutoValve.

## r27

Điều kiện (PigmentPermit AND ((Auto AND AutoValve) OR (NOT Auto AND ManualOpen))) → coil normal PigmentValve.

## r28

EN = RatioValid; LowRatio := (RatioSet - REAL#0.0625). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = RatioValid; HighRatio := (RatioSet + REAL#0.0625). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

Điều kiện (PigmentPermit AND ((ActualRatio < LowRatio) OR (ActualRatio > HighRatio))) → coil normal Deviation.

## r31

TON instance RatioTimer: IN=Deviation; PT=T#10000ms. Đọc Q ở network sau.

## r32

Điều kiện RatioTimer.Q → coil normal RatioAlarm.

## r33

Điều kiện (Trip OR RatioAlarm) → coil normal Alarm.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

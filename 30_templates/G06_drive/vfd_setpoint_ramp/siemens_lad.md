# Siemens LAD mapping — Dốc đặt tần số PLC cho VFD



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND StopOK AND CommOK AND NOT DrvFault) → coil normal Healthy.

## r2

Điều kiện (Healthy AND NOT StartReq AND NOT StopReq) → coil set Arm.

## r3

Điều kiện (Healthy AND Arm AND StartReq AND NOT StopReq) → coil set Active.

## r4

Điều kiện (NOT Healthy OR StartReq OR StopReq) → coil reset Arm.

## r5

Điều kiện (Active AND StopReq) → coil set Stopping.

## r6

Điều kiện NOT Active → coil reset Stopping.

## r7

Điều kiện NOT Healthy → coil reset Active.

## r8

Điều kiện (Active AND Stopping AND (RampOut <= REAL#0.01)) → coil reset Active.

## r9

Điều kiện (Healthy AND Active) → coil normal DrvRun.

## r10

Điều kiện (Healthy AND NOT Healthy) → coil normal DrvRev.

## r11

Điều kiện (ResetReq AND NOT DrvRun AND NOT StartReq) → coil normal FaultReset.

## r12

TON instance SampleTimer: IN=(Healthy AND Active AND NOT TimerDone); PT=T#100ms. Đọc Q ở network sau.

## r13

Điều kiện SampleTimer.Q → coil normal TimerDone.

## r14

Điều kiện SampleTimer.Q → coil normal SamplePulse.

## r15

EN = Healthy; MaxSafe := FreqMax. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = (Healthy AND (MaxSafe < REAL#0.0)); MaxSafe := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = (Healthy AND (MaxSafe > REAL#300.0)); MaxSafe := REAL#300.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = Healthy; AccelSafe := AccelRate. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = (Healthy AND (AccelSafe < REAL#0.0)); AccelSafe := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = (Healthy AND (AccelSafe > REAL#100.0)); AccelSafe := REAL#100.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = Healthy; DecelSafe := DecelRate. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = (Healthy AND (DecelSafe < REAL#0.1)); DecelSafe := REAL#0.1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = (Healthy AND (DecelSafe > REAL#100.0)); DecelSafe := REAL#100.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = Healthy; UpStep := (AccelSafe * REAL#0.3). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = Healthy; DownStep := (DecelSafe * REAL#0.3). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = Healthy; Target := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

EN = (Healthy AND Active AND NOT Stopping AND NOT StopReq); Target := SetpointHz. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

EN = (Healthy AND (Target < REAL#0.0)); Target := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = (Healthy AND (Target > MaxSafe)); Target := MaxSafe. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = (Healthy AND SamplePulse); Delta := (Target - RampOut). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = (Healthy AND SamplePulse AND (Delta > UpStep)); RampOut := (RampOut + UpStep). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = Healthy; DownLimit := (REAL#0.0 - DownStep). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

EN = (Healthy AND SamplePulse AND (Delta < DownLimit)); RampOut := (RampOut - DownStep). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

EN = (Healthy AND SamplePulse AND (Delta <= UpStep) AND (Delta >= DownLimit)); RampOut := Target. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = (Healthy AND (RampOut < REAL#0.0)); RampOut := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = (Healthy AND (RampOut > MaxSafe)); RampOut := MaxSafe. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

EN = NOT Healthy; RampOut := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r38

EN = Healthy; Scaled := (RampOut * REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r39

EN = Healthy; FreqRef := DINT_TO_INT(TRUNC(Scaled)). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r40

EN = NOT Healthy; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

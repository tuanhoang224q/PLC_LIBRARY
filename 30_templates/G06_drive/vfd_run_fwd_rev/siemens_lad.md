# Siemens LAD mapping — Khởi động/dừng và đảo chiều VFD có khoá chéo



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable OR NOT Enable) → coil normal Always.

## r2

Điều kiện (Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT StopPB) → coil normal Healthy.

## r3

Điều kiện (StartFwd AND NOT PrevFwd) → coil normal FwdEdge.

## r4

Điều kiện (StartRev AND NOT PrevRev) → coil normal RevEdge.

## r5

Điều kiện (ResetPB AND NOT PrevReset) → coil normal ResetEdge.

## r6

Điều kiện StartFwd → coil normal PrevFwd.

## r7

Điều kiện StartRev → coil normal PrevRev.

## r8

Điều kiện ResetPB → coil normal PrevReset.

## r9

EN = Always; SpeedSafe := SpeedHz. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (SpeedSafe < REAL#0.0); SpeedSafe := REAL#0.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (SpeedSafe > REAL#50.0); SpeedSafe := REAL#50.0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = Always; SpeedScaled := (SpeedSafe * REAL#100.0). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = Always; FreqRef := DINT_TO_INT(TRUNC(SpeedScaled)). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

Điều kiện (FreqOut <= INT#50) → coil normal ZeroSpeed.

## r15

Điều kiện (Healthy AND ((RunFwd AND RevEdge) OR (RunRev AND FwdEdge))) → coil normal SwitchReq.

## r16

Điều kiện NOT Healthy → coil reset PendingRev.

## r17

Điều kiện NOT Healthy → coil reset PendingFwd.

## r18

Điều kiện (Healthy AND RunFwd AND RevEdge) → coil set PendingRev.

## r19

Điều kiện (Healthy AND RunRev AND FwdEdge) → coil set PendingFwd.

## r20

Điều kiện (NOT Healthy OR SwitchReq OR PendingRev) → coil reset RunFwd.

## r21

Điều kiện (NOT Healthy OR SwitchReq OR PendingFwd) → coil reset RunRev.

## r22

Điều kiện (Healthy AND FwdEdge AND NOT RevEdge AND NOT RunRev AND NOT PendingRev AND NOT PendingFwd AND ZeroSpeed) → coil set RunFwd.

## r23

Điều kiện (Healthy AND RevEdge AND NOT FwdEdge AND NOT RunFwd AND NOT PendingFwd AND NOT PendingRev AND ZeroSpeed) → coil set RunRev.

## r24

TON instance WaitZero: IN=(Healthy AND NOT RunFwd AND NOT RunRev AND ZeroSpeed AND (PendingFwd OR PendingRev)); PT=T#1000ms. Đọc Q ở network sau.

## r25

Điều kiện (Healthy AND PendingFwd AND WaitZero.Q) → coil set RunFwd.

## r26

Điều kiện (Healthy AND PendingRev AND WaitZero.Q) → coil set RunRev.

## r27

Điều kiện WaitZero.Q → coil reset PendingFwd.

## r28

Điều kiện WaitZero.Q → coil reset PendingRev.

## r29

Điều kiện (Healthy AND (RunFwd OR RunRev)) → coil normal DrvRun.

## r30

Điều kiện (DrvRun AND RunRev) → coil normal DrvRev.

## r31

Điều kiện (ResetEdge AND NOT DrvRun AND StopOK AND CommOK AND NOT StopPB) → coil normal FaultReset.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

# Siemens LAD mapping — VFD fault latch / 3 reset attempts in 60 s



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (DrvFault AND NOT PrevFault) → coil normal FaultRise.

## r2

Điều kiện (ResetPB AND NOT RunCmd AND NOT DrvFault AND CommOK) → coil normal ManualClear.

## r3

TON instance WindowTimer: IN=WindowActive; PT=T#60000ms. Đọc Q ở network sau.

## r4

Điều kiện WindowTimer.Q → coil reset WindowActive.

## r5

Điều kiện ManualClear → coil reset WindowActive.

## r6

Điều kiện (FaultRise AND NOT WindowActive) → coil set WindowActive.

## r7

Điều kiện (FaultRise AND AttemptLimit) → coil set Lockout.

## r8

Điều kiện ManualClear → coil reset Lockout.

## r9

Điều kiện FaultRise → coil set PendingReset.

## r10

Điều kiện DrvFault → coil set FaultLatched.

## r11

TON instance ClearTimer: IN=(FaultLatched AND PendingReset AND NOT DrvFault AND CommOK AND NOT Lockout AND Enable AND StopOK); PT=T#5000ms. Đọc Q ở network sau.

## r12

Điều kiện (ClearTimer.Q AND PendingReset AND NOT AttemptLimit AND NOT Lockout AND NOT DrvFault AND NOT DrvRun AND CommOK) → coil normal FaultReset.

## r13

CTU instance Attempts: CU=FaultReset; R=(WindowTimer.Q OR ManualClear); PV=3. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r14

Điều kiện Attempts.Q → coil normal AttemptLimit.

## r15

Điều kiện FaultReset → coil reset PendingReset.

## r16

Điều kiện FaultReset → coil reset FaultLatched.

## r17

Điều kiện (DrvFault OR FaultLatched OR Lockout OR NOT CommOK OR NOT StopOK OR NOT Enable OR NOT RunCmd) → coil reset StartPermit.

## r18

Điều kiện (RunCmd AND NOT PrevRunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT FaultLatched AND NOT Lockout) → coil set StartPermit.

## r19

Điều kiện (FaultReset AND AutoRestart AND RunCmd AND Enable AND StopOK AND CommOK AND NOT Lockout) → coil set StartPermit.

## r20

Điều kiện (RunCmd AND NOT PrevRunCmd AND RevCmd AND NOT DrvRunning) → coil set LatchedRev.

## r21

Điều kiện (RunCmd AND NOT PrevRunCmd AND NOT RevCmd AND NOT DrvRunning) → coil reset LatchedRev.

## r22

Điều kiện (StartPermit AND RunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT FaultLatched AND NOT Lockout AND NOT FaultReset) → coil normal DrvRun.

## r23

Điều kiện (DrvRun AND LatchedRev) → coil normal DrvRev.

## r24

EN = Enable; FreqRef := LIMIT(INT#0, FreqCmd, FreqCeiling). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = NOT Enable; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

Điều kiện DrvFault → coil normal PrevFault.

## r27

Điều kiện RunCmd → coil normal PrevRunCmd.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

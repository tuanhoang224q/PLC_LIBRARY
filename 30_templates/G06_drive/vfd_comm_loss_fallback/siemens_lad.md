# Siemens LAD mapping — VFD communication loss stop and restart interlock



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (RunCmd AND NOT PrevRunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault) → coil set StartPermit.

## r2

Điều kiện (NOT CommOK OR DrvFault OR NOT StopOK OR NOT Enable OR NOT RunCmd) → coil reset StartPermit.

## r3

Điều kiện (RunCmd AND NOT PrevRunCmd AND RevCmd AND NOT DrvRunning) → coil set LatchedRev.

## r4

Điều kiện (RunCmd AND NOT PrevRunCmd AND NOT RevCmd AND NOT DrvRunning) → coil reset LatchedRev.

## r5

Điều kiện (NOT CommOK AND WasRunning) → coil set LossWatch.

## r6

Điều kiện CommOK → coil reset LossWatch.

## r7

TON instance LossTimer: IN=(NOT CommOK AND (WasRunning OR LossWatch)); PT=T#1000ms. Đọc Q ở network sau.

## r8

Điều kiện LossTimer.Q → coil set CommLoss.

## r9

Điều kiện (CommOK AND NOT RunCmd) → coil reset CommLoss.

## r10

Điều kiện CommLoss → coil normal CommAlarm.

## r11

Điều kiện (StartPermit AND RunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT CommLoss) → coil normal DrvRun.

## r12

Điều kiện (DrvRun AND LatchedRev) → coil normal DrvRev.

## r13

Điều kiện (DrvRun AND NOT DrvRun) → coil normal FaultReset.

## r14

EN = Enable; FreqRef := LIMIT(INT#0, FreqCmd, FreqCeiling). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = NOT Enable; FreqRef := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

Điều kiện DrvRun → coil normal WasRunning.

## r17

Điều kiện RunCmd → coil normal PrevRunCmd.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

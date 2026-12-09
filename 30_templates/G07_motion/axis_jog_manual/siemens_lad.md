# Siemens LAD mapping — axis jog manual



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((Enable AND StopOK AND Manual AND AxPowered AND NOT AxError AND NOT Alarm) AND (SoftMin <= SoftMax)) → coil normal JogAllowed.

## r2

Điều kiện (JogFwdBtn AND NOT PrevFwd AND NOT JogRevBtn AND JogAllowed AND LimitPosOK AND (NOT AxHomed OR (AxActPos < SoftMax))) → coil set FwdArmed.

## r3

Điều kiện (JogRevBtn AND NOT PrevRev AND NOT JogFwdBtn AND JogAllowed AND LimitNegOK AND (NOT AxHomed OR (AxActPos > SoftMin))) → coil set RevArmed.

## r4

Điều kiện (NOT JogFwdBtn OR JogRevBtn OR NOT JogAllowed OR NOT LimitPosOK OR (AxHomed AND (AxActPos >= SoftMax))) → coil reset FwdArmed.

## r5

Điều kiện (NOT JogRevBtn OR JogFwdBtn OR NOT JogAllowed OR NOT LimitNegOK OR (AxHomed AND (AxActPos <= SoftMin))) → coil reset RevArmed.

## r6

TON instance FwdWatch: IN=FwdArmed; PT=T#60000ms. Đọc Q ở network sau.

## r7

TON instance RevWatch: IN=RevArmed; PT=T#60000ms. Đọc Q ở network sau.

## r8

Điều kiện (AxError OR FwdWatch.Q OR RevWatch.Q) → coil set Alarm.

## r9

Điều kiện (Ack AND NOT AxError AND NOT JogFwdBtn AND NOT JogRevBtn AND NOT AxJogFwd AND NOT AxJogRev) → coil reset Alarm.

## r10

Điều kiện (FwdArmed AND JogAllowed AND NOT JogRevBtn AND NOT Alarm) → coil normal AxJogFwd.

## r11

Điều kiện (RevArmed AND JogAllowed AND NOT JogFwdBtn AND NOT Alarm) → coil normal AxJogRev.

## r12

EN = (NOT FastSelect AND Enable); SpeedRequest := JogSlow. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = (FastSelect AND Enable); SpeedRequest := JogFast. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = Enable; AxVelocity := LIMIT(DINT#1, SpeedRequest, DINT#2000). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = (NOT AxJogFwd AND NOT AxJogRev); AxVelocity := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

Điều kiện JogFwdBtn → coil normal PrevFwd.

## r17

Điều kiện JogRevBtn → coil normal PrevRev.

## r18

Điều kiện (Enable AND NOT Enable) → coil normal AxEnable.

## r19

Điều kiện (Enable AND NOT Enable) → coil normal AxResetExec.

## r20

Điều kiện (Enable AND NOT Enable) → coil normal AxHomeExec.

## r21

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveAbsExec.

## r22

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r23

Điều kiện (Enable AND NOT Enable) → coil normal AxVelExec.

## r24

Điều kiện (Enable AND NOT Enable) → coil normal AxStopExec.

## r25

Điều kiện (Enable AND NOT Enable) → coil normal AxHaltExec.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

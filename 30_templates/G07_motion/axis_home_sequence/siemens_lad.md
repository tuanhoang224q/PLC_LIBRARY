# Siemens LAD mapping — axis home sequence



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Gap AND NOT Active AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil reset Gap.

## r2

Điều kiện (HomeCmd AND NOT PrevCmd) → coil normal StartEdge.

## r3

Điều kiện HomeCmd → coil normal PrevCmd.

## r4

Điều kiện (Enable AND StopOK AND AxPowered AND NOT AxError AND NOT Alarm) → coil normal Permit.

## r5

Điều kiện (AxError OR AxAborted) → coil normal Failed.

## r6

Điều kiện (AxDone OR Failed) → coil normal Finished.

## r7

Điều kiện (Ack AND NOT HomeCmd AND AxStandstill AND NOT Active AND NOT AxError) → coil reset Alarm.

## r8

Điều kiện (Ack AND NOT HomeCmd AND NOT Active) → coil reset RejectFault.

## r9

Điều kiện (Enable AND StopOK AND NOT AxError AND NOT Alarm) → coil normal AxEnable.

## r10

Điều kiện (Enable AND NOT Enable) → coil normal AxResetExec.

## r11

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r12

Điều kiện (Enable AND NOT Enable) → coil normal AxVelExec.

## r13

Điều kiện (Enable AND NOT Enable) → coil normal AxStopExec.

## r14

Điều kiện (Enable AND NOT Enable) → coil normal AxHaltExec.

## r15

Điều kiện (Enable AND NOT Enable) → coil normal AxJogFwd.

## r16

Điều kiện (Enable AND NOT Enable) → coil normal AxJogRev.

## r17

EN = NOT Enable; AxDistance := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = Enable; AxVelocity := DINT#1000. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

Điều kiện (Permit AND AxStandstill AND NOT AxBusy AND NOT Gap AND NOT Active AND LimitNegOK AND LimitPosOK) → coil normal HomeReady.

## r20

Điều kiện (NOT Enable OR NOT AxPowered OR AxError) → coil reset HomedLatch.

## r21

Điều kiện (Active AND AxDone AND AxHomed AND Permit) → coil set HomedLatch.

## r22

Điều kiện (Active AND AxDone AND NOT AxHomed) → coil reset HomedLatch.

## r23

Điều kiện (StartEdge AND HomeReady) → coil set Active.

## r24

TON instance Watchdog: IN=(Active AND NOT Finished AND Permit); PT=T#30000ms. Đọc Q ở network sau.

## r25

Điều kiện (Watchdog.Q AND Active) → coil set Alarm.

## r26

Điều kiện (Active AND Failed) → coil set Alarm.

## r27

Điều kiện (Finished OR Watchdog.Q OR NOT Permit OR NOT LimitPosOK OR NOT LimitNegOK) → coil reset Active.

## r28

Điều kiện (Finished OR Watchdog.Q OR NOT Permit OR NOT LimitPosOK OR NOT LimitNegOK) → coil set Gap.

## r29

Điều kiện (Active AND Permit AND NOT Finished AND NOT Watchdog.Q AND LimitPosOK AND LimitNegOK) → coil normal AxHomeExec.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

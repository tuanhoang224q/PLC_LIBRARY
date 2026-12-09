# Siemens LAD mapping — axis power reset



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (PowerReq AND NOT PrevPower AND (Enable AND StopOK AND NOT Alarm) AND NOT AxError) → coil set PowerArmed.

## r2

Điều kiện (NOT PowerReq OR NOT Enable OR NOT StopOK OR AxError OR Alarm) → coil reset PowerArmed.

## r3

TON instance PowerWatch: IN=(PowerArmed AND PowerReq AND Enable AND StopOK AND NOT AxError AND NOT Alarm AND NOT AxPowered); PT=T#3000ms. Đọc Q ở network sau.

## r4

Điều kiện PowerWatch.Q → coil set PowerTimeout.

## r5

Điều kiện (AxError OR PowerWatch.Q) → coil set Alarm.

## r6

Điều kiện (PowerArmed AND PowerReq AND (Enable AND StopOK AND NOT Alarm) AND NOT AxError) → coil normal AxEnable.

## r7

Điều kiện (ResetReq AND NOT PrevReset AND Enable AND StopOK AND AxStandstill AND NOT AxBusy AND NOT ResetActive AND NOT ResetGap AND NOT AxMoveAbsExecIn AND NOT AxMoveRelExecIn AND NOT AxVelExecIn) → coil normal ResetStart.

## r8

Điều kiện ResetStart → coil set ResetActive.

## r9

TON instance ResetWatch: IN=(ResetActive AND NOT AxDone AND NOT AxAborted); PT=T#2000ms. Đọc Q ở network sau.

## r10

Điều kiện (ResetActive AND (AxDone OR AxAborted OR ResetWatch.Q OR NOT StopOK OR NOT Enable)) → coil normal ResetComplete.

## r11

Điều kiện (ResetComplete AND (AxAborted OR ResetWatch.Q OR NOT AxDone OR AxError)) → coil normal ResetFailure.

## r12

EN = (ResetFailure AND (ResetFailCount < INT#32767)); ResetFailCount := LINT_TO_INT((INT_TO_LINT(ResetFailCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

Điều kiện ResetFailure → coil set Alarm.

## r14

Điều kiện (Ack AND NOT AxError AND AxStandstill AND NOT ResetActive AND NOT PowerReq) → coil reset Alarm.

## r15

Điều kiện (Ack AND NOT AxError AND NOT PowerReq) → coil reset PowerTimeout.

## r16

Điều kiện ResetComplete → coil reset ResetActive.

## r17

Điều kiện (NOT StopOK OR NOT Enable) → coil reset ResetActive.

## r18

Điều kiện (ResetActive AND NOT ResetComplete AND Enable AND StopOK) → coil normal AxResetExec.

## r19

Điều kiện ResetComplete → coil set ResetGap.

## r20

Điều kiện (NOT ResetComplete AND NOT AxResetExec) → coil reset ResetGap.

## r21

Điều kiện (AxPowered AND NOT AxError) → coil normal Ready.

## r22

Điều kiện PowerReq → coil normal PrevPower.

## r23

Điều kiện ResetReq → coil normal PrevReset.

## r24

Điều kiện (Enable AND NOT Enable) → coil normal AxHomeExec.

## r25

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveAbsExec.

## r26

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r27

Điều kiện (Enable AND NOT Enable) → coil normal AxVelExec.

## r28

Điều kiện (Enable AND NOT Enable) → coil normal AxStopExec.

## r29

Điều kiện (Enable AND NOT Enable) → coil normal AxHaltExec.

## r30

Điều kiện (Enable AND NOT Enable) → coil normal AxJogFwd.

## r31

Điều kiện (Enable AND NOT Enable) → coil normal AxJogRev.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

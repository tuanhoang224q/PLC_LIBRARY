# Siemens LAD mapping — axis soft limits guard



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (SoftMin < SoftMax) → coil normal ConfigOK.

## r2

Điều kiện (ConfigOK AND (RequestedPos >= SoftMin) AND (RequestedPos <= SoftMax)) → coil normal TargetOK.

## r3

Điều kiện (Enable AND StopOK AND AxPowered AND AxHomed AND ConfigOK AND LimitPosOK AND NOT AxError AND NOT Alarm AND (AxActPos < SoftMax)) → coil normal MoveAllowedFwd.

## r4

Điều kiện (Enable AND StopOK AND AxPowered AND AxHomed AND ConfigOK AND LimitNegOK AND NOT AxError AND NOT Alarm AND (AxActPos > SoftMin)) → coil normal MoveAllowedRev.

## r5

Điều kiện (Enable AND StopOK AND NOT AxHomed) → coil normal WarningUnhomed.

## r6

Điều kiện (StartAbs AND NOT PrevStart) → coil normal StartRise.

## r7

Điều kiện ((AxBusy AND AxHomed AND ((AxActPos < SoftMin) OR (AxActPos > SoftMax))) OR NOT LimitPosOK OR NOT LimitNegOK OR NOT ConfigOK) → coil normal UnsafeMotion.

## r8

TON instance MoveTimer: IN=(MovePending AND NOT AxDone AND NOT AxAborted AND NOT AxError); PT=T#5000ms. Đọc Q ở network sau.

## r9

TON instance StopTimer: IN=(StopPending AND NOT AxStandstill); PT=T#3000ms. Đọc Q ở network sau.

## r10

Điều kiện StopTimer.Q → coil normal StopTimeout.

## r11

Điều kiện (AlarmAck AND AxStandstill AND NOT StartAbs AND NOT JogFwdPB AND NOT JogRevPB AND NOT UnsafeMotion AND NOT AxError AND StopOK AND Enable) → coil reset Alarm.

## r12

Điều kiện (UnsafeMotion OR AxError OR MoveTimer.Q OR StopTimeout OR AxAborted) → coil set Alarm.

## r13

Điều kiện (AxDone OR AxAborted OR AxError OR MoveTimer.Q OR Alarm OR NOT Enable OR NOT StopOK) → coil reset MovePending.

## r14

Điều kiện (StartRise AND TargetOK AND NOT MovePending AND NOT StopPending AND NOT Alarm AND AxHomed AND AxStandstill AND AxPowered AND Enable AND StopOK AND NOT AxError AND (((RequestedPos > AxActPos) AND MoveAllowedFwd) OR ((RequestedPos < AxActPos) AND MoveAllowedRev))) → coil set MovePending.

## r15

EN = (StartRise AND MovePending); AxTargetPos := RequestedPos. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

Điều kiện (StopPending AND (AxDone OR AxAborted OR AxError)) → coil reset StopPending.

## r17

Điều kiện (UnsafeMotion OR NOT StopOK OR AxError OR MoveTimer.Q OR AxAborted) → coil set StopPending.

## r18

Điều kiện (Enable AND StopOK AND NOT AxError AND NOT StopTimeout AND NOT Alarm) → coil normal AxEnable.

## r19

Điều kiện (MovePending AND NOT StopPending AND AxEnable AND AxHomed AND NOT AxError AND NOT Alarm AND TargetOK AND (((AxTargetPos > AxActPos) AND MoveAllowedFwd) OR ((AxTargetPos < AxActPos) AND MoveAllowedRev))) → coil normal AxMoveAbsExec.

## r20

Điều kiện (StopPending AND NOT StopTimeout AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil normal AxStopExec.

## r21

Điều kiện (AxEnable AND AxPowered AND NOT Alarm AND NOT MovePending AND NOT StopPending AND AxStandstill) → coil normal JogPermit.

## r22

Điều kiện (JogPermit AND JogFwdPB AND NOT JogRevPB AND LimitPosOK AND (NOT AxHomed OR MoveAllowedFwd)) → coil normal AxJogFwd.

## r23

Điều kiện (JogPermit AND JogRevPB AND NOT JogFwdPB AND LimitNegOK AND (NOT AxHomed OR MoveAllowedRev)) → coil normal AxJogRev.

## r24

EN = JogPermit; AxVelocity := DINT#100. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

Điều kiện StartAbs → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

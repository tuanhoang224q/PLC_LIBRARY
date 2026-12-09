# Siemens LAD mapping — axis stop halt



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT PrevStart) → coil normal StartRise.

## r2

TON instance RunTimer: IN=(RunPending AND NOT AxBusy AND NOT AxDone AND NOT AxError AND NOT AxAborted); PT=T#5000ms. Đọc Q ở network sau.

## r3

TON instance HaltTimer: IN=(HaltPending AND NOT AxDone AND NOT AxError AND NOT AxAborted); PT=T#3000ms. Đọc Q ở network sau.

## r4

TON instance StopTimer: IN=(StopLocked AND NOT AxStandstill); PT=T#3000ms. Đọc Q ở network sau.

## r5

Điều kiện StopTimer.Q → coil normal StopTimeout.

## r6

Điều kiện (AlarmAck AND AxStandstill AND NOT AxError AND StopOK AND Enable AND NOT StopPB AND NOT StartPB) → coil reset Alarm.

## r7

Điều kiện (RunTimer.Q OR HaltTimer.Q OR StopTimeout OR AxError OR AxAborted) → coil set Alarm.

## r8

Điều kiện (HaltPB AND RunPending AND NOT StopLocked AND NOT StopPending AND NOT Alarm AND Enable AND StopOK AND NOT AxError) → coil set HaltPending.

## r9

Điều kiện (AxDone OR AxError OR AxAborted OR StopPB OR NOT StopOK OR NOT Enable OR HaltPB OR Alarm OR NOT AxPowered OR NOT AxHomed OR NOT LimitPosOK) → coil reset RunPending.

## r10

Điều kiện (AxDone OR AxError OR AxAborted OR StopPB OR NOT StopOK OR NOT Enable OR Alarm) → coil reset HaltPending.

## r11

Điều kiện (StopPending AND (AxDone OR AxAborted OR AxError)) → coil reset StopPending.

## r12

Điều kiện (StopLocked AND NOT StopPB AND NOT StopPending AND AxStandstill AND StopOK AND NOT AxError) → coil reset StopLocked.

## r13

Điều kiện (StopPB OR NOT StopOK OR AxError OR StopTimeout) → coil set StopLocked.

## r14

Điều kiện (StopLocked AND NOT StopTimeout AND NOT AxStandstill AND NOT AxError AND NOT AxDone) → coil set StopPending.

## r15

Điều kiện (StartRise AND NOT HaltPB AND NOT StopPB AND NOT StopLocked AND NOT StopPending AND NOT HaltPending AND NOT Alarm AND AxStandstill AND AxPowered AND AxHomed AND Enable AND StopOK AND NOT AxError AND LimitPosOK) → coil set RunPending.

## r16

Điều kiện (Enable AND StopOK AND NOT AxError AND NOT StopTimeout AND NOT Alarm) → coil normal AxEnable.

## r17

Điều kiện (RunPending AND NOT HaltPending AND NOT StopLocked AND NOT StopPending AND AxEnable AND AxHomed AND LimitPosOK) → coil normal AxVelExec.

## r18

Điều kiện (HaltPending AND NOT StopLocked AND NOT StopPending AND AxEnable AND NOT AxDone AND NOT AxAborted) → coil normal AxHaltExec.

## r19

Điều kiện (StopPending AND NOT StopTimeout AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil normal AxStopExec.

## r20

EN = AxEnable; AxVelocity := DINT#500. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

Điều kiện StartPB → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

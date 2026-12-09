# Siemens LAD mapping — Đếm lần khởi động và cảnh báo bảo trì



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (RestoreReq AND NOT Initialized) → coil normal RestoreActive.

## r2

Điều kiện (RestoreActive AND ((RestoreTotal < DINT#0) OR (RestoreSinceService < DINT#0) OR (RestoreWindowStarts < INT#0))) → coil set RestoreFault.

## r3

EN = RestoreActive; TotalStarts := LIMIT(DINT#0, RestoreTotal, DINT#2147483647). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r4

EN = RestoreActive; StartsSinceService := LIMIT(DINT#0, RestoreSinceService, DINT#2147483647). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = RestoreActive; WindowStarts := LIMIT(INT#0, RestoreWindowStarts, INT#32767). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

Điều kiện (RestoreActive AND (WindowStarts > INT#0)) → coil set WindowOpen.

## r7

Điều kiện ((MaxStartsPerHour <= INT#0) OR (ServiceStartInterval <= DINT#0)) → coil normal ConfigFault.

## r8

Điều kiện (Initialized AND MotorRunning AND NOT PrevMotorRunning) → coil normal StartEdge.

## r9

Điều kiện (StartEdge AND (NOT StopOK OR NOT OverloadOK OR StartInhibit OR ConfigFault OR RestoreFault)) → coil set Alarm.

## r10

TON instance WindowHalf1: IN=(WindowOpen AND Initialized); PT=T#1800000ms. Đọc Q ở network sau.

## r11

TON instance WindowHalf2: IN=(WindowOpen AND WindowHalf1.Q AND Initialized); PT=T#1800000ms. Đọc Q ở network sau.

## r12

Điều kiện (WindowOpen AND WindowHalf2.Q) → coil normal WindowDone.

## r13

EN = WindowDone; WindowStarts := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

Điều kiện WindowDone → coil reset WindowOpen.

## r15

Điều kiện (StartEdge AND NOT WindowOpen) → coil set WindowOpen.

## r16

EN = (StartEdge AND (TotalStarts < DINT#2147483647)); TotalStarts := LINT_TO_DINT((DINT_TO_LINT(TotalStarts) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = (StartEdge AND (StartsSinceService < DINT#2147483647)); StartsSinceService := LINT_TO_DINT((DINT_TO_LINT(StartsSinceService) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = (StartEdge AND (WindowStarts < INT#32767)); WindowStarts := LINT_TO_INT((INT_TO_LINT(WindowStarts) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

Điều kiện (Initialized AND ServiceAck AND NOT PrevServiceAck AND AckAuthorized) → coil normal ServiceAckPulse.

## r20

EN = ServiceAckPulse; StartsSinceService := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

Điều kiện (WindowOpen AND (WindowStarts >= MaxStartsPerHour)) → coil normal StartInhibit.

## r22

Điều kiện (Initialized AND FaultAck AND NOT PrevFaultAck AND AckAuthorized) → coil normal FaultAckPulse.

## r23

Điều kiện (FaultAckPulse AND StopOK AND OverloadOK AND NOT MotorRunning AND NOT StartInhibit AND NOT ConfigFault AND NOT RestoreFault) → coil reset Alarm.

## r24

Điều kiện (StartsSinceService >= ServiceStartInterval) → coil normal ServiceDue.

## r25

Điều kiện (Initialized AND StopOK AND OverloadOK AND NOT StartInhibit AND NOT ConfigFault AND NOT RestoreFault AND NOT Alarm) → coil normal StartPermit.

## r26

Điều kiện MotorRunning → coil normal PrevMotorRunning.

## r27

Điều kiện ServiceAck → coil normal PrevServiceAck.

## r28

Điều kiện FaultAck → coil normal PrevFaultAck.

## r29

Điều kiện NOT Initialized → coil set Initialized.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

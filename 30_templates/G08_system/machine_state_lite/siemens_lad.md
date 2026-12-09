# Siemens LAD mapping — Máy trạng thái vận hành rút gọn kiểu PackML cho sa bàn



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Start AND NOT PrevStart) → coil normal StartRise.

## r2

Điều kiện (Stop AND NOT PrevStop) → coil normal StopRise.

## r3

Điều kiện (Reset AND NOT PrevReset) → coil normal ResetRise.

## r4

Điều kiện (Hold AND NOT PrevHold) → coil normal HoldRise.

## r5

Điều kiện (Unhold AND NOT PrevUnhold) → coil normal UnholdRise.

## r6

Điều kiện (Abort AND NOT PrevAbort) → coil normal AbortRise.

## r7

Điều kiện (Clear AND NOT PrevClear) → coil normal ClearRise.

## r8

Điều kiện (NOT Idle AND NOT Starting AND NOT Execute AND NOT Stopping AND NOT Aborted AND NOT Held) → coil normal WasStopped.

## r9

TON instance StartingWatch: IN=(Starting AND StopOK); PT=T#3000ms. Đọc Q ở network sau.

## r10

TON instance StoppingWatch: IN=(Stopping AND StopOK); PT=T#4000ms. Đọc Q ở network sau.

## r11

Điều kiện StartingWatch.Q → coil normal StartTimeout.

## r12

Điều kiện StoppingWatch.Q → coil normal StopTimeout.

## r13

Điều kiện (NOT StopOK OR AbortRise OR StartTimeout OR StopTimeout) → coil normal ToAborted.

## r14

Điều kiện (NOT ToAborted AND ((Stopping AND StopDone) OR (Aborted AND ClearRise AND StopOK AND NOT Abort))) → coil normal ToStopped.

## r15

Điều kiện (WasStopped AND ResetRise AND StopOK AND NOT ToAborted) → coil normal ToIdle.

## r16

Điều kiện (Idle AND StartRise AND NOT ToAborted) → coil normal ToStarting.

## r17

Điều kiện ((Starting OR Execute OR Held) AND StopRise AND NOT ToAborted) → coil normal ToStopping.

## r18

Điều kiện (Execute AND HoldRise AND NOT StopRise AND NOT ToAborted) → coil normal ToHeld.

## r19

Điều kiện (NOT ToAborted AND NOT StopRise AND ((Starting AND StartReady) OR (Held AND UnholdRise))) → coil normal ToExecute.

## r20

Điều kiện (StartTimeout OR StopTimeout) → coil set Alarm.

## r21

Điều kiện (Aborted AND ToStopped) → coil reset Alarm.

## r22

Điều kiện (ToStarting OR ToAborted) → coil reset Idle.

## r23

Điều kiện ToIdle → coil set Idle.

## r24

Điều kiện (ToExecute OR ToStopping OR ToAborted) → coil reset Starting.

## r25

Điều kiện ToStarting → coil set Starting.

## r26

Điều kiện (ToStopping OR ToHeld OR ToAborted) → coil reset Execute.

## r27

Điều kiện ToExecute → coil set Execute.

## r28

Điều kiện (ToStopped OR ToAborted) → coil reset Stopping.

## r29

Điều kiện ToStopping → coil set Stopping.

## r30

Điều kiện (ToExecute OR ToStopping OR ToAborted) → coil reset Held.

## r31

Điều kiện ToHeld → coil set Held.

## r32

Điều kiện ToStopped → coil reset Aborted.

## r33

Điều kiện ToAborted → coil set Aborted.

## r34

Điều kiện (NOT Idle AND NOT Starting AND NOT Execute AND NOT Stopping AND NOT Aborted AND NOT Held) → coil normal Stopped.

## r35

Điều kiện (Execute AND StopOK AND NOT Alarm) → coil normal RunEnable.

## r36

EN = Stopped; StateCode := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

EN = Idle; StateCode := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r38

EN = Starting; StateCode := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r39

EN = Execute; StateCode := INT#3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r40

EN = Stopping; StateCode := INT#4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r41

EN = Aborted; StateCode := INT#5. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r42

EN = Held; StateCode := INT#6. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r43

Điều kiện Start → coil normal PrevStart.

## r44

Điều kiện Stop → coil normal PrevStop.

## r45

Điều kiện Reset → coil normal PrevReset.

## r46

Điều kiện Hold → coil normal PrevHold.

## r47

Điều kiện Unhold → coil normal PrevUnhold.

## r48

Điều kiện Abort → coil normal PrevAbort.

## r49

Điều kiện Clear → coil normal PrevClear.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

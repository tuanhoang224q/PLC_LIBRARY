# Siemens LAD mapping — slave command handshake



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND (CmdSeq <> PrevSeq)) → coil normal NewCommand.

## r2

Điều kiện (Enable AND (Heartbeat <> PrevHeartbeat)) → coil normal NewHeartbeat.

## r3

Điều kiện (NewCommand OR NewHeartbeat) → coil normal Activity.

## r4

TON instance Watchdog: IN=(Enable AND NOT Activity); PT=T#3000ms. Đọc Q ở network sau.

## r5

Điều kiện (Enable AND Watchdog.Q) → coil normal MasterLost.

## r6

Điều kiện (NewCommand AND (CmdCode = INT#1)) → coil normal IsStart.

## r7

Điều kiện (NewCommand AND (CmdCode = INT#2)) → coil normal IsStop.

## r8

Điều kiện (NewCommand AND (CmdCode = INT#3)) → coil normal IsReset.

## r9

Điều kiện (IsStart OR IsStop OR IsReset) → coil normal ValidCode.

## r10

Điều kiện (IsStart AND NOT Fault AND LocalStopOK) → coil normal StartAllowed.

## r11

Điều kiện (IsStart AND (Fault OR NOT LocalStopOK)) → coil normal Blocked.

## r12

Điều kiện (NewCommand AND NOT ValidCode) → coil normal Invalid.

## r13

Điều kiện StartAllowed → coil set Running.

## r14

Điều kiện IsStop → coil reset Running.

## r15

Điều kiện (MasterLost AND StopOnLoss) → coil reset Running.

## r16

Điều kiện IsReset → coil normal ResetFaultPulse.

## r17

EN = NewCommand; AckSeq := CmdSeq. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = NewCommand; CmdResult := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = Invalid; CmdResult := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = Blocked; CmdResult := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = NewCommand; PrevSeq := CmdSeq. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = NewHeartbeat; PrevHeartbeat := Heartbeat. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

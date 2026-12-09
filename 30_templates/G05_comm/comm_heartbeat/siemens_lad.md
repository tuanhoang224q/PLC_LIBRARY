# Siemens LAD mapping — Heartbeat Modbus với giám sát đối tác



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance TickTimer: IN=(Enable AND NOT TickReset); PT=T#1000ms. Đọc Q ở network sau.

## r2

Điều kiện TickTimer.Q → coil normal TickReset.

## r3

Điều kiện (Enable AND TickTimer.Q AND NOT DrvBusy) → coil normal DrvReq.

## r4

EN = (Enable AND TickTimer.Q AND (TxHeartbeat < INT#1000)); TxHeartbeat := LINT_TO_INT((INT_TO_LINT(TxHeartbeat) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = (Enable AND TickTimer.Q AND (TxHeartbeat >= INT#1000)); TxHeartbeat := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

Điều kiện (Enable AND DrvDone AND (NOT PeerValid OR (PeerHb <> LastPeer))) → coil normal PeerChanged.

## r7

EN = (Enable AND DrvDone); LastPeer := PeerHb. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

Điều kiện (Enable AND DrvDone) → coil set PeerValid.

## r9

Điều kiện NOT Enable → coil reset PeerValid.

## r10

TON instance WatchTimer: IN=(Enable AND PeerValid AND NOT PeerChanged); PT=T#3000ms. Đọc Q ở network sau.

## r11

Điều kiện (Enable AND WatchTimer.Q) → coil normal LinkLost.

## r12

Điều kiện LinkLost → coil normal SafeStateReq.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

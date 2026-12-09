# Siemens LAD mapping — Lọc thông thấp IIR bậc một theo xung TON



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance SampleTimer: IN=(Enable AND SignalValid AND NOT Reset AND NOT TimerDone); PT=T#100ms. Đọc Q ở network sau.

## r2

Điều kiện SampleTimer.Q → coil normal TimerDone.

## r3

Điều kiện (Enable AND SignalValid AND NOT Reset AND SampleTimer.Q) → coil normal SamplePulse.

## r4

Điều kiện (Reset OR NOT Initialized) → coil normal InitNow.

## r5

EN = (InitNow AND SignalValid); Y := X. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = Enable; Alpha := AlphaRequest. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); Delta := (X - Y). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); WeightedDelta := (Alpha * Delta). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)); Y := (Y + WeightedDelta). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

Điều kiện (InitNow AND SignalValid) → coil set Initialized.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

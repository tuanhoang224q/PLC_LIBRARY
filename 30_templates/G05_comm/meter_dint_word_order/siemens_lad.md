# Siemens LAD mapping — Ghép DINT từ hai thanh ghi đồng hồ Modbus RTU có chọn thứ tự word



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Enable AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError AND NOT ReqPrev) → coil normal DrvReq.

## r2

Điều kiện DrvReq → coil normal ReqPrev.

## r3

Điều kiện (Enable AND DrvDone AND NOT DonePrev AND NOT DrvError) → coil normal DonePulse.

## r4

Điều kiện DrvDone → coil normal DonePrev.

## r5

Điều kiện DrvError → coil set CommFault.

## r6

Điều kiện DonePulse → coil reset CommFault.

## r7

TON instance StaleTimer: IN=(Enable AND NOT DonePulse); PT=T#2000ms. Đọc Q ở network sau.

## r8

EN = (DonePulse AND NOT WordSwap); HiWord := RegHi. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (DonePulse AND NOT WordSwap); LoWord := RegLo. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (DonePulse AND WordSwap); HiWord := RegLo. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (DonePulse AND WordSwap); LoWord := RegHi. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = DonePulse; Hi32 := INT_TO_DINT(HiWord). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = DonePulse; Lo32 := INT_TO_DINT(LoWord). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = DonePulse; HiShift := LINT_TO_DINT((DINT_TO_LINT(Hi32) * DINT_TO_LINT(DINT#65536))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = DonePulse; UnsignedLo := Lo32. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = (DonePulse AND (LoWord < INT#0)); UnsignedLo := LINT_TO_DINT((DINT_TO_LINT(UnsignedLo) + DINT_TO_LINT(DINT#65536))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = DonePulse; Candidate := LINT_TO_DINT((DINT_TO_LINT(HiShift) + DINT_TO_LINT(UnsignedLo))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

Điều kiện (DonePulse AND (NOT Valid OR (Candidate >= EnergyCount))) → coil normal Accept.

## r19

Điều kiện (DonePulse AND Valid AND (Candidate < EnergyCount)) → coil set CounterRollback.

## r20

Điều kiện Accept → coil reset CounterRollback.

## r21

EN = Accept; EnergyCount := Candidate. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

Điều kiện Accept → coil set Valid.

## r23

EN = Accept; CountReal := DINT_TO_REAL(EnergyCount). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = Accept; EnergyKWh := (CountReal * REAL#0.01). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

Điều kiện (NOT Enable OR NOT Valid OR StaleTimer.Q) → coil normal Stale.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

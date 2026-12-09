# Siemens LAD mapping — Báo trip first-out bốn nguồn



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Reset AND NOT PrevReset) → coil normal ResetPulse.

## r2

Điều kiện (StartBtn AND NOT PrevStart) → coil normal StartPulse.

## r3

Điều kiện (NOT Src1 AND NOT Src2 AND NOT Src3 AND NOT Src4) → coil normal AllClear.

## r4

Điều kiện (ResetPulse AND AllClear) → coil reset Active1.

## r5

Điều kiện (ResetPulse AND AllClear) → coil reset FirstOut1.

## r6

Điều kiện (ResetPulse AND AllClear) → coil reset Active2.

## r7

Điều kiện (ResetPulse AND AllClear) → coil reset FirstOut2.

## r8

Điều kiện (ResetPulse AND AllClear) → coil reset Active3.

## r9

Điều kiện (ResetPulse AND AllClear) → coil reset FirstOut3.

## r10

Điều kiện (ResetPulse AND AllClear) → coil reset Active4.

## r11

Điều kiện (ResetPulse AND AllClear) → coil reset FirstOut4.

## r12

Điều kiện (Src1 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut1.

## r13

Điều kiện Src1 → coil set Active1.

## r14

Điều kiện (Src2 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut2.

## r15

Điều kiện Src2 → coil set Active2.

## r16

Điều kiện (Src3 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut3.

## r17

Điều kiện Src3 → coil set Active3.

## r18

Điều kiện (Src4 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) → coil set FirstOut4.

## r19

Điều kiện Src4 → coil set Active4.

## r20

Điều kiện (Active1 OR Active2 OR Active3 OR Active4) → coil normal AnyTrip.

## r21

Điều kiện (NOT Active1 AND NOT Active2 AND NOT Active3 AND NOT Active4) → coil normal TripOK.

## r22

Điều kiện ((MachineRun OR StartPulse) AND StopOK AND TripOK) → coil normal MachineRun.

## r23

EN = (StopOK OR NOT StopOK); FirstOutCode := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = FirstOut1; FirstOutCode := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = FirstOut2; FirstOutCode := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = FirstOut3; FirstOutCode := INT#3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

EN = FirstOut4; FirstOutCode := INT#4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

Điều kiện Reset → coil normal PrevReset.

## r29

Điều kiện StartBtn → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

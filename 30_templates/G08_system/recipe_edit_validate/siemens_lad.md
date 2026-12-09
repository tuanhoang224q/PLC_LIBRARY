# Siemens LAD mapping — Chỉnh sửa và kiểm tra ba công thức HMI



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (SaveReq AND NOT PrevSaveReq) → coil normal SavePulse.

## r2

Điều kiện (ReadReq AND NOT PrevReadReq) → coil normal ReadPulse.

## r3

Điều kiện ((RecipeNo >= INT#1) AND (RecipeNo <= INT#3)) → coil normal RecipeValid.

## r4

Điều kiện (ReadPulse AND RecipeValid) → coil normal ReadAllowed.

## r5

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_Temp := R1_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_MixTime := R1_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = (ReadAllowed AND (RecipeNo = INT#1)); Buffer_Speed := R1_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_Temp := R2_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_MixTime := R2_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = (ReadAllowed AND (RecipeNo = INT#2)); Buffer_Speed := R2_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_Temp := R3_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_MixTime := R3_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = (ReadAllowed AND (RecipeNo = INT#3)); Buffer_Speed := R3_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

EN = SavePulse; ErrorCode := INT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r15

EN = (SavePulse AND (ErrorCode = INT#0) AND MachineRunning); ErrorCode := INT#5. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r16

EN = (SavePulse AND (ErrorCode = INT#0) AND NOT EditEnable); ErrorCode := INT#4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r17

EN = (SavePulse AND (ErrorCode = INT#0) AND NOT RecipeValid); ErrorCode := INT#6. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = (SavePulse AND (ErrorCode = INT#0) AND ReadPulse); ErrorCode := INT#7. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_Temp < INT#0) OR (Edit_Temp > INT#1500))); ErrorCode := INT#1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r20

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_MixTime < DINT#1) OR (Edit_MixTime > DINT#36000))); ErrorCode := INT#2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = (SavePulse AND (ErrorCode = INT#0) AND ((Edit_Speed < INT#0) OR (Edit_Speed > INT#5000))); ErrorCode := INT#3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

Điều kiện (SavePulse AND (ErrorCode = INT#0)) → coil normal SaveAllowed.

## r23

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_Temp := Edit_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_MixTime := Edit_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

EN = (SaveAllowed AND (RecipeNo = INT#1)); R1_Speed := Edit_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_Temp := Edit_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r27

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_MixTime := Edit_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r28

EN = (SaveAllowed AND (RecipeNo = INT#2)); R2_Speed := Edit_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_Temp := Edit_Temp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_MixTime := Edit_MixTime. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = (SaveAllowed AND (RecipeNo = INT#3)); R3_Speed := Edit_Speed. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = SaveAllowed; SavedNo := RecipeNo. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

Điều kiện (SaveAllowed AND NOT MachineRunning) → coil normal SaveDone.

## r34

Điều kiện (SavePulse AND (ErrorCode <> INT#0)) → coil normal SaveReject.

## r35

Điều kiện (ReadAllowed AND ReadReq) → coil normal ReadDone.

## r36

Điều kiện SaveReq → coil normal PrevSaveReq.

## r37

Điều kiện ReadReq → coil normal PrevReadReq.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

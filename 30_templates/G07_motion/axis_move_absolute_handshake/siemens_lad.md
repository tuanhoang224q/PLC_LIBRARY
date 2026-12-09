# Siemens LAD mapping — axis move absolute handshake



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Gap AND NOT Active AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil reset Gap.

## r2

Điều kiện (MoveCmd AND NOT PrevCmd) → coil normal StartEdge.

## r3

Điều kiện MoveCmd → coil normal PrevCmd.

## r4

Điều kiện (Enable AND StopOK AND AxPowered AND NOT AxError AND NOT Alarm) → coil normal Permit.

## r5

Điều kiện (AxError OR AxAborted) → coil normal Failed.

## r6

Điều kiện (AxDone OR Failed) → coil normal Finished.

## r7

Điều kiện (Ack AND NOT MoveCmd AND AxStandstill AND NOT Active AND NOT AxError) → coil reset Alarm.

## r8

Điều kiện (Ack AND NOT MoveCmd AND NOT Active) → coil reset RejectFault.

## r9

Điều kiện (Enable AND StopOK AND NOT AxError AND NOT Alarm) → coil normal AxEnable.

## r10

Điều kiện (Enable AND NOT Enable) → coil normal AxResetExec.

## r11

Điều kiện (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r12

Điều kiện (Enable AND NOT Enable) → coil normal AxVelExec.

## r13

Điều kiện (Enable AND NOT Enable) → coil normal AxStopExec.

## r14

Điều kiện (Enable AND NOT Enable) → coil normal AxHaltExec.

## r15

Điều kiện (Enable AND NOT Enable) → coil normal AxJogFwd.

## r16

Điều kiện (Enable AND NOT Enable) → coil normal AxJogRev.

## r17

EN = NOT Enable; AxDistance := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r18

EN = Enable; AxVelocity := DINT#1000. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r19

Điều kiện ((Idx >= INT#1) AND (Idx <= INT#4)) → coil normal IdxValid.

## r20

EN = (Idx = INT#1); Candidate := Preset1. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r21

EN = (Idx = INT#2); Candidate := Preset2. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r22

EN = (Idx = INT#3); Candidate := Preset3. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = (Idx = INT#4); Candidate := Preset4. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

Điều kiện ((SoftMin <= SoftMax) AND (Candidate >= SoftMin) AND (Candidate <= SoftMax)) → coil normal RangeValid.

## r25

Điều kiện (((Candidate >= AxActPos) AND LimitPosOK) OR ((Candidate <= AxActPos) AND LimitNegOK)) → coil normal DirectionOK.

## r26

Điều kiện (((Selected >= AxActPos) AND LimitPosOK) OR ((Selected <= AxActPos) AND LimitNegOK)) → coil normal TravelOK.

## r27

Điều kiện (Permit AND AxHomed AND AxStandstill AND NOT AxBusy AND NOT Gap AND NOT Active AND IdxValid AND RangeValid AND DirectionOK) → coil normal MoveReady.

## r28

Điều kiện (StartEdge AND (NOT IdxValid OR NOT RangeValid OR NOT AxHomed OR NOT DirectionOK)) → coil set RejectFault.

## r29

Điều kiện StartEdge → coil reset InPosition.

## r30

Điều kiện (NOT Permit OR NOT AxHomed OR Failed) → coil reset InPosition.

## r31

Điều kiện (StartEdge AND MoveReady) → coil set Active.

## r32

EN = (StartEdge AND MoveReady); Selected := Candidate. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

EN = (StartEdge AND MoveReady); AxTargetPos := Selected. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r34

TON instance Watchdog: IN=(Active AND NOT Finished AND Permit); PT=T#20000ms. Đọc Q ở network sau.

## r35

Điều kiện (Active AND (Watchdog.Q OR Failed)) → coil set Alarm.

## r36

Điều kiện (Active AND AxDone AND Permit AND AxHomed) → coil set InPosition.

## r37

Điều kiện (Finished OR Watchdog.Q OR NOT Permit OR NOT AxHomed OR NOT TravelOK) → coil reset Active.

## r38

Điều kiện (Finished OR Watchdog.Q OR NOT Permit OR NOT AxHomed) → coil set Gap.

## r39

Điều kiện (Active AND Permit AND AxHomed AND NOT Finished AND NOT Watchdog.Q AND TravelOK) → coil normal AxMoveAbsExec.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

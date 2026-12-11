# Siemens LAD mapping — Rẽ nhánh chọn lọc và hợp nhánh



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (Initialized AND StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (ResetPB AND NOT ResetPrev) → coil normal ResetPulse.

## r4

Điều kiện ResetPB → coil normal ResetPrev.

## r5

Điều kiện (NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish) → coil set Idle.

## r6

Điều kiện (ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB) → coil reset Alarm.

## r7

TON instance StartTimer: IN=(StartStep AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#1000ms. Đọc Q ở network sau.

## r8

TON instance A1Timer: IN=(A1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Đọc Q ở network sau.

## r9

TON instance A2Timer: IN=(A2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Đọc Q ở network sau.

## r10

TON instance B1Timer: IN=(B1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#4000ms. Đọc Q ở network sau.

## r11

TON instance FinishTimer: IN=(Finish AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#1000ms. Đọc Q ở network sau.

## r12

Điều kiện NOT OverloadOK → coil set Alarm.

## r13

Điều kiện (StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r14

Điều kiện NOT Permit → coil normal Abort.

## r15

Điều kiện (Permit AND Idle AND StartPulse) → coil normal GoStart.

## r16

Điều kiện (Permit AND StartStep AND (StartTimer.Q AND RecipeA)) → coil normal ChooseA.

## r17

Điều kiện (Permit AND StartStep AND (StartTimer.Q AND NOT RecipeA)) → coil normal ChooseB.

## r18

Điều kiện (Permit AND A1 AND A1Timer.Q) → coil normal GoA2.

## r19

Điều kiện (Permit AND A2 AND A2Timer.Q) → coil normal AJoin.

## r20

Điều kiện (Permit AND B1 AND B1Timer.Q) → coil normal BJoin.

## r21

Điều kiện (Permit AND Finish AND FinishTimer.Q) → coil normal GoIdle.

## r22

Điều kiện GoStart → coil set StartStep.

## r23

Điều kiện GoStart → coil reset Idle.

## r24

Điều kiện ChooseA → coil set A1.

## r25

Điều kiện ChooseA → coil reset StartStep.

## r26

Điều kiện ChooseB → coil set B1.

## r27

Điều kiện ChooseB → coil reset StartStep.

## r28

Điều kiện GoA2 → coil set A2.

## r29

Điều kiện GoA2 → coil reset A1.

## r30

Điều kiện AJoin → coil set Finish.

## r31

Điều kiện AJoin → coil reset A2.

## r32

Điều kiện BJoin → coil set Finish.

## r33

Điều kiện BJoin → coil reset B1.

## r34

Điều kiện GoIdle → coil set Idle.

## r35

Điều kiện GoIdle → coil reset Finish.

## r36

Điều kiện Abort → coil reset StartStep.

## r37

Điều kiện Abort → coil reset A1.

## r38

Điều kiện Abort → coil reset A2.

## r39

Điều kiện Abort → coil reset B1.

## r40

Điều kiện Abort → coil reset Finish.

## r41

Điều kiện Abort → coil set Idle.

## r42

Điều kiện (Permit AND StartStep AND NOT Idle AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish) → coil normal OutStart.

## r43

Điều kiện (Permit AND A1 AND NOT Idle AND NOT StartStep AND NOT A2 AND NOT B1 AND NOT Finish) → coil normal OutA1.

## r44

Điều kiện (Permit AND A2 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT B1 AND NOT Finish) → coil normal OutA2.

## r45

Điều kiện (Permit AND B1 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT Finish) → coil normal OutB1.

## r46

Điều kiện (Permit AND Finish AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1) → coil normal OutFinish.

## r47

Điều kiện (Permit AND (StartStep OR A1 OR A2 OR B1 OR Finish)) → coil normal Running.

## r48

Điều kiện NOT Initialized → coil set Initialized.

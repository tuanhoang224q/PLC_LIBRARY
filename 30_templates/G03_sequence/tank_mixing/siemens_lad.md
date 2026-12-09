# Siemens LAD mapping — Trộn hai chất lỏng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (NOT Idle AND NOT FillA AND NOT FillB AND NOT Mix AND NOT Drain AND NOT Tail) → coil set Idle.

## r2

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Điều kiện StartPB → coil normal StartPrev.

## r4

TON instance FillATimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (FillA AND NOT LevelMid)); PT=T#30000ms. Đọc Q ở network sau.

## r5

TON instance FillBTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (FillB AND NOT LevelHigh)); PT=T#30000ms. Đọc Q ở network sau.

## r6

TON instance MixTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND Mix); PT=T#10000ms. Đọc Q ở network sau.

## r7

TON instance DrainTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow)); PT=T#30000ms. Đọc Q ở network sau.

## r8

TON instance TailTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Tail AND NOT LevelLow)); PT=T#2000ms. Đọc Q ở network sau.

## r9

Điều kiện (NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR FillATimer.Q OR FillBTimer.Q OR DrainTimer.Q OR (Mix AND NOT LevelLow)) → coil normal Fault.

## r10

Điều kiện (Fault OR (Alarm AND NOT ResetPB)) → coil normal Alarm.

## r11

Điều kiện (StopOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r12

Điều kiện (NOT StopOK OR Alarm OR ResetPB) → coil normal Abort.

## r13

Điều kiện (Permit AND Idle AND StartPulse) → coil normal Tr0.

## r14

Điều kiện (Permit AND FillA AND LevelMid) → coil normal Tr1.

## r15

Điều kiện (Permit AND FillB AND LevelHigh) → coil normal Tr2.

## r16

Điều kiện (Permit AND Mix AND MixTimer.Q) → coil normal Tr3.

## r17

Điều kiện (Permit AND Drain AND NOT LevelLow) → coil normal Tr4.

## r18

Điều kiện (Permit AND Tail AND (TailTimer.Q AND NOT CycleMode)) → coil normal Tr5.

## r19

Điều kiện (Permit AND Tail AND (TailTimer.Q AND CycleMode)) → coil normal Tr6.

## r20

Điều kiện Tr0 → coil set FillA.

## r21

Điều kiện Tr0 → coil reset Idle.

## r22

Điều kiện Tr1 → coil set FillB.

## r23

Điều kiện Tr1 → coil reset FillA.

## r24

Điều kiện Tr2 → coil set Mix.

## r25

Điều kiện Tr2 → coil reset FillB.

## r26

Điều kiện Tr3 → coil set Drain.

## r27

Điều kiện Tr3 → coil reset Mix.

## r28

Điều kiện Tr4 → coil set Tail.

## r29

Điều kiện Tr4 → coil reset Drain.

## r30

Điều kiện Tr5 → coil set Idle.

## r31

Điều kiện Tr5 → coil reset Tail.

## r32

Điều kiện Tr6 → coil set FillA.

## r33

Điều kiện Tr6 → coil reset Tail.

## r34

Điều kiện Abort → coil reset FillA.

## r35

Điều kiện Abort → coil reset FillB.

## r36

Điều kiện Abort → coil reset Mix.

## r37

Điều kiện Abort → coil reset Drain.

## r38

Điều kiện Abort → coil reset Tail.

## r39

Điều kiện Abort → coil set Idle.

## r40

Điều kiện (Permit AND FillA AND NOT LevelMid AND NOT ValveB AND NOT ValveDrain) → coil normal ValveA.

## r41

Điều kiện (Permit AND FillB AND NOT LevelHigh AND NOT ValveA AND NOT ValveDrain) → coil normal ValveB.

## r42

Điều kiện (Permit AND Mix AND LevelLow) → coil normal Mixer.

## r43

Điều kiện (Permit AND (Drain OR Tail) AND NOT ValveA AND NOT ValveB) → coil normal ValveDrain.

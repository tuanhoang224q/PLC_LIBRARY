# Siemens LAD mapping — Gia nhiệt và khuấy bồn



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (NOT Idle AND NOT Fill AND NOT Heat AND NOT Hold AND NOT Drain) → coil set Idle.

## r2

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Điều kiện StartPB → coil normal StartPrev.

## r4

TON instance FillTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Fill AND NOT LevelHigh)); PT=T#30000ms. Đọc Q ở network sau.

## r5

TON instance HeatTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Heat AND NOT TempReached)); PT=T#60000ms. Đọc Q ở network sau.

## r6

TON instance HoldTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND Hold); PT=T#15000ms. Đọc Q ở network sau.

## r7

TON instance DrainTimer: IN=(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow)); PT=T#30000ms. Đọc Q ở network sau.

## r8

Điều kiện (NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR NOT OverTempOK OR FillTimer.Q OR HeatTimer.Q OR DrainTimer.Q OR ((Heat OR Hold) AND NOT LevelMid)) → coil normal Fault.

## r9

Điều kiện (Fault OR (Alarm AND NOT ResetPB)) → coil normal Alarm.

## r10

Điều kiện (StopOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r11

Điều kiện (NOT StopOK OR Alarm OR ResetPB) → coil normal Abort.

## r12

Điều kiện (Permit AND Idle AND StartPulse) → coil normal Tr0.

## r13

Điều kiện (Permit AND Fill AND LevelHigh) → coil normal Tr1.

## r14

Điều kiện (Permit AND Heat AND TempReached) → coil normal Tr2.

## r15

Điều kiện (Permit AND Hold AND HoldTimer.Q) → coil normal Tr3.

## r16

Điều kiện (Permit AND Drain AND NOT LevelLow) → coil normal Tr4.

## r17

Điều kiện Tr0 → coil set Fill.

## r18

Điều kiện Tr0 → coil reset Idle.

## r19

Điều kiện Tr1 → coil set Heat.

## r20

Điều kiện Tr1 → coil reset Fill.

## r21

Điều kiện Tr2 → coil set Hold.

## r22

Điều kiện Tr2 → coil reset Heat.

## r23

Điều kiện Tr3 → coil set Drain.

## r24

Điều kiện Tr3 → coil reset Hold.

## r25

Điều kiện Tr4 → coil set Idle.

## r26

Điều kiện Tr4 → coil reset Drain.

## r27

Điều kiện Abort → coil reset Fill.

## r28

Điều kiện Abort → coil reset Heat.

## r29

Điều kiện Abort → coil reset Hold.

## r30

Điều kiện Abort → coil reset Drain.

## r31

Điều kiện Abort → coil set Idle.

## r32

Điều kiện (Permit AND Fill AND NOT LevelHigh AND NOT ValveDrain) → coil normal ValveFill.

## r33

Điều kiện (Permit AND (Heat OR Hold) AND LevelLow) → coil normal Mixer.

## r34

Điều kiện (Permit AND Heat AND NOT TempReached AND LevelMid AND Mixer AND OverTempOK) → coil normal Heater.

## r35

Điều kiện (Permit AND Drain AND NOT ValveFill) → coil normal ValveDrain.

# Siemens LAD mapping — Máy trạng thái bốn bước tuần tự



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (ResetPB AND NOT ResetPrev) → coil normal ResetPulse.

## r4

Điều kiện ResetPB → coil normal ResetPrev.

## r5

Điều kiện (NOT Idle AND NOT S1 AND NOT S2 AND NOT S3 AND NOT S4) → coil set Idle.

## r6

Điều kiện (ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB) → coil reset Alarm.

## r7

TON instance S2Timer: IN=(S2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#3000ms. Đọc Q ở network sau.

## r8

TON instance S4Timer: IN=(S4 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#2000ms. Đọc Q ở network sau.

## r9

TON instance Wait1Timeout: IN=(S1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#10000ms. Đọc Q ở network sau.

## r10

TON instance Wait3Timeout: IN=(S3 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB); PT=T#10000ms. Đọc Q ở network sau.

## r11

Điều kiện (NOT OverloadOK OR Wait1Timeout.Q OR Wait3Timeout.Q) → coil set Alarm.

## r12

Điều kiện (StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB) → coil normal Permit.

## r13

Điều kiện NOT Permit → coil normal Abort.

## r14

Điều kiện (Permit AND Idle AND StartPulse) → coil normal GoStart.

## r15

Điều kiện (Permit AND S1 AND Done1) → coil normal Go12.

## r16

Điều kiện (Permit AND S2 AND S2Timer.Q) → coil normal Go23.

## r17

Điều kiện (Permit AND S3 AND Done3) → coil normal Go34.

## r18

Điều kiện (Permit AND S4 AND (S4Timer.Q AND CycleMode)) → coil normal Go41.

## r19

Điều kiện (Permit AND S4 AND (S4Timer.Q AND NOT CycleMode)) → coil normal Go40.

## r20

Điều kiện GoStart → coil set S1.

## r21

Điều kiện GoStart → coil reset Idle.

## r22

Điều kiện Go12 → coil set S2.

## r23

Điều kiện Go12 → coil reset S1.

## r24

Điều kiện Go23 → coil set S3.

## r25

Điều kiện Go23 → coil reset S2.

## r26

Điều kiện Go34 → coil set S4.

## r27

Điều kiện Go34 → coil reset S3.

## r28

Điều kiện Go41 → coil set S1.

## r29

Điều kiện Go41 → coil reset S4.

## r30

Điều kiện Go40 → coil set Idle.

## r31

Điều kiện Go40 → coil reset S4.

## r32

Điều kiện Abort → coil reset S1.

## r33

Điều kiện Abort → coil reset S2.

## r34

Điều kiện Abort → coil reset S3.

## r35

Điều kiện Abort → coil reset S4.

## r36

Điều kiện Abort → coil set Idle.

## r37

Điều kiện (Permit AND S1 AND NOT Idle AND NOT S2 AND NOT S3 AND NOT S4) → coil normal Out1.

## r38

Điều kiện (Permit AND S2 AND NOT Idle AND NOT S1 AND NOT S3 AND NOT S4) → coil normal Out2.

## r39

Điều kiện (Permit AND S3 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S4) → coil normal Out3.

## r40

Điều kiện (Permit AND S4 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S3) → coil normal Out4.

## r41

Điều kiện (Permit AND (S1 OR S2 OR S3 OR S4)) → coil normal Running.

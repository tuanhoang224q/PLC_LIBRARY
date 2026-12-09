# Siemens LAD mapping — Chuỗi hai xi lanh A+ B+ B− A−



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện NOT Initialized → coil set Idle.

## r2

Điều kiện (StartPB AND NOT StartPrev AND Initialized) → coil normal StartPulse.

## r3

Điều kiện StartPB → coil normal StartPrev.

## r4

Điều kiện (ResetPB AND NOT ResetPrev AND Initialized) → coil normal ResetPulse.

## r5

Điều kiện ResetPB → coil normal ResetPrev.

## r6

Điều kiện (StopOK AND PressureOK) → coil normal Healthy.

## r7

TON instance StepAExtTimer: IN=(StepAExt AND Healthy); PT=T#5000ms. Đọc Q ở network sau.

## r8

TON instance StepBExtTimer: IN=(StepBExt AND Healthy); PT=T#5000ms. Đọc Q ở network sau.

## r9

TON instance StepBRetTimer: IN=(StepBRet AND Healthy); PT=T#5000ms. Đọc Q ở network sau.

## r10

TON instance StepARetTimer: IN=(StepARet AND Healthy); PT=T#5000ms. Đọc Q ở network sau.

## r11

Điều kiện ((a0 AND a1) OR (b0 AND b1)) → coil normal SensorFault.

## r12

Điều kiện (StepAExtTimer.Q OR StepBExtTimer.Q OR StepBRetTimer.Q OR StepARetTimer.Q) → coil normal Timeout.

## r13

Điều kiện (ResetPulse AND Idle AND Healthy AND a0 AND b0 AND NOT SensorFault AND NOT StartPB) → coil reset Alarm.

## r14

Điều kiện (Timeout OR SensorFault OR NOT PressureOK) → coil set Alarm.

## r15

Điều kiện (Healthy AND NOT Alarm) → coil normal Enabled.

## r16

Điều kiện (Idle AND Enabled AND (StartPulse AND a0 AND b0) AND NOT ResetPB) → coil normal Go1.

## r17

Điều kiện (StepAExt AND Enabled AND a1) → coil normal Go2.

## r18

Điều kiện (StepBExt AND Enabled AND b1) → coil normal Go3.

## r19

Điều kiện (StepBRet AND Enabled AND b0) → coil normal Go4.

## r20

Điều kiện (StepARet AND Enabled AND (a0 AND b0 AND CycleMode)) → coil normal Go5.

## r21

Điều kiện (StepARet AND Enabled AND (a0 AND b0 AND NOT CycleMode)) → coil normal Go6.

## r22

Điều kiện Go1 → coil set StepAExt.

## r23

Điều kiện Go1 → coil reset Idle.

## r24

Điều kiện Go2 → coil set StepBExt.

## r25

Điều kiện Go2 → coil reset StepAExt.

## r26

Điều kiện Go3 → coil set StepBRet.

## r27

Điều kiện Go3 → coil reset StepBExt.

## r28

Điều kiện Go4 → coil set StepARet.

## r29

Điều kiện Go4 → coil reset StepBRet.

## r30

Điều kiện Go5 → coil set StepAExt.

## r31

Điều kiện Go5 → coil reset StepARet.

## r32

Điều kiện Go6 → coil set Idle.

## r33

Điều kiện Go6 → coil reset StepARet.

## r34

Điều kiện (NOT Healthy OR Alarm) → coil normal Abort.

## r35

Điều kiện Abort → coil set Idle.

## r36

Điều kiện Abort → coil reset StepAExt.

## r37

Điều kiện Abort → coil reset StepBExt.

## r38

Điều kiện Abort → coil reset StepBRet.

## r39

Điều kiện Abort → coil reset StepARet.

## r40

Điều kiện (Healthy AND NOT Alarm AND StepAExt AND NOT A_Ret) → coil normal A_Ext.

## r41

Điều kiện (Healthy AND NOT Alarm AND StepARet AND NOT A_Ext) → coil normal A_Ret.

## r42

Điều kiện (Healthy AND NOT Alarm AND StepBExt AND NOT B_Ret) → coil normal B_Ext.

## r43

Điều kiện (Healthy AND NOT Alarm AND StepBRet AND NOT B_Ext) → coil normal B_Ret.

## r44

Điều kiện (Initialized OR NOT Initialized) → coil normal Initialized.

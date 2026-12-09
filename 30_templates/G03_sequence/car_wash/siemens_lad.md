# Siemens LAD mapping — Rửa xe kiểu cổng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (NOT Idle AND NOT SoapFwd AND NOT Pause1 AND NOT RinseRev AND NOT Pause2 AND NOT DryFwd AND NOT Pause3 AND NOT ReturnRev AND NOT Complete) → coil set Idle.

## r2

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Điều kiện StartPB → coil normal StartPrev.

## r4

Điều kiện (SoapFwd OR Pause1 OR RinseRev OR Pause2 OR DryFwd OR Pause3 OR ReturnRev) → coil normal Active.

## r5

TON instance SoapFwdTimer: IN=(SoapFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Đọc Q ở network sau.

## r6

TON instance Pause1Timer: IN=(Pause1 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Đọc Q ở network sau.

## r7

TON instance RinseRevTimer: IN=(RinseRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Đọc Q ở network sau.

## r8

TON instance Pause2Timer: IN=(Pause2 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Đọc Q ở network sau.

## r9

TON instance DryFwdTimer: IN=(DryFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Đọc Q ở network sau.

## r10

TON instance Pause3Timer: IN=(Pause3 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Đọc Q ở network sau.

## r11

TON instance ReturnRevTimer: IN=(ReturnRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm); PT=T#20000ms. Đọc Q ở network sau.

## r12

Điều kiện (((Active AND (NOT CarInPlace OR NOT OverloadOK)) OR (LimitHome AND LimitEnd) OR (SoapFwd AND SoapFwdTimer.Q AND NOT LimitEnd) OR (RinseRev AND RinseRevTimer.Q AND NOT LimitHome) OR (DryFwd AND DryFwdTimer.Q AND NOT LimitEnd) OR (ReturnRev AND ReturnRevTimer.Q AND NOT LimitHome)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT CarInPlace))) → coil normal Alarm.

## r13

Điều kiện (NOT StopOK OR NOT OverloadOK OR NOT CarInPlace OR ResetPB OR Alarm) → coil normal Abort.

## r14

Điều kiện (Idle AND (StartPulse AND LimitHome AND NOT LimitEnd) AND NOT Abort) → coil normal GoStart.

## r15

Điều kiện (SoapFwd AND LimitEnd AND NOT Abort) → coil normal Go0.

## r16

Điều kiện (Pause1 AND Pause1Timer.Q AND NOT Abort) → coil normal Go1.

## r17

Điều kiện (RinseRev AND LimitHome AND NOT Abort) → coil normal Go2.

## r18

Điều kiện (Pause2 AND Pause2Timer.Q AND NOT Abort) → coil normal Go3.

## r19

Điều kiện (DryFwd AND LimitEnd AND NOT Abort) → coil normal Go4.

## r20

Điều kiện (Pause3 AND Pause3Timer.Q AND NOT Abort) → coil normal Go5.

## r21

Điều kiện (ReturnRev AND LimitHome AND NOT Abort) → coil normal Go6.

## r22

Điều kiện GoStart → coil set SoapFwd.

## r23

Điều kiện GoStart → coil reset Idle.

## r24

Điều kiện Go0 → coil set Pause1.

## r25

Điều kiện Go0 → coil reset SoapFwd.

## r26

Điều kiện Go1 → coil set RinseRev.

## r27

Điều kiện Go1 → coil reset Pause1.

## r28

Điều kiện Go2 → coil set Pause2.

## r29

Điều kiện Go2 → coil reset RinseRev.

## r30

Điều kiện Go3 → coil set DryFwd.

## r31

Điều kiện Go3 → coil reset Pause2.

## r32

Điều kiện Go4 → coil set Pause3.

## r33

Điều kiện Go4 → coil reset DryFwd.

## r34

Điều kiện Go5 → coil set ReturnRev.

## r35

Điều kiện Go5 → coil reset Pause3.

## r36

Điều kiện Go6 → coil set Complete.

## r37

Điều kiện Go6 → coil reset ReturnRev.

## r38

Điều kiện Abort → coil set Idle.

## r39

Điều kiện Abort → coil reset SoapFwd.

## r40

Điều kiện Abort → coil reset Pause1.

## r41

Điều kiện Abort → coil reset RinseRev.

## r42

Điều kiện Abort → coil reset Pause2.

## r43

Điều kiện Abort → coil reset DryFwd.

## r44

Điều kiện Abort → coil reset Pause3.

## r45

Điều kiện Abort → coil reset ReturnRev.

## r46

Điều kiện Abort → coil reset Complete.

## r47

Điều kiện ((SoapFwd OR DryFwd) AND NOT Abort AND NOT LimitEnd AND NOT GantryRev) → coil normal GantryFwd.

## r48

Điều kiện ((RinseRev OR ReturnRev) AND NOT Abort AND NOT LimitHome AND NOT GantryFwd) → coil normal GantryRev.

## r49

Điều kiện (SoapFwd AND GantryFwd AND NOT RinseWater) → coil normal SoapPump.

## r50

Điều kiện (RinseRev AND GantryRev AND NOT SoapPump) → coil normal RinseWater.

## r51

Điều kiện (DryFwd AND GantryFwd) → coil normal DryFan.

## r52

Điều kiện (Complete AND NOT Abort) → coil normal Done.

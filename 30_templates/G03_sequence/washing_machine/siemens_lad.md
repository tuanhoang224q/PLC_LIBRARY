# Siemens LAD mapping — Máy giặt đơn giản



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (NOT Idle AND NOT Fill AND NOT WashFwd AND NOT PauseFwd AND NOT WashRev AND NOT PauseRev AND NOT Drain AND NOT Spinning AND NOT Complete) → coil set Idle.

## r2

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartPulse.

## r3

Điều kiện StartPB → coil normal StartPrev.

## r4

Điều kiện (Fill OR WashFwd OR PauseFwd OR WashRev OR PauseRev OR Drain OR Spinning) → coil normal Active.

## r5

TON instance FillTimer: IN=(Fill AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#30000ms. Đọc Q ở network sau.

## r6

TON instance FwdTimer: IN=(WashFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#5000ms. Đọc Q ở network sau.

## r7

TON instance PauseFwdTimer: IN=(PauseFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Đọc Q ở network sau.

## r8

TON instance RevTimer: IN=(WashRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#5000ms. Đọc Q ở network sau.

## r9

TON instance PauseRevTimer: IN=(PauseRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#1000ms. Đọc Q ở network sau.

## r10

TON instance DrainTimer: IN=(Drain AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#30000ms. Đọc Q ở network sau.

## r11

TON instance SpinTimer: IN=(Spinning AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm); PT=T#10000ms. Đọc Q ở network sau.

## r12

Điều kiện (((Active AND (NOT DoorClosed OR NOT OverloadOK)) OR (LevelFull AND LevelEmpty) OR (Fill AND FillTimer.Q AND NOT LevelFull) OR (Drain AND DrainTimer.Q AND NOT LevelEmpty) OR (Spinning AND NOT LevelEmpty)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT DoorClosed))) → coil normal Alarm.

## r13

Điều kiện (NOT StopOK OR NOT OverloadOK OR NOT DoorClosed OR ResetPB OR Alarm) → coil normal Abort.

## r14

CTU instance WashCount: CU=(PauseRev AND PauseRevTimer.Q AND NOT Abort); R=(Idle OR Abort); PV=3. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r15

Điều kiện (Idle AND StartPulse AND NOT Abort) → coil normal GoStart.

## r16

Điều kiện (Fill AND LevelFull AND NOT Abort) → coil normal Go0.

## r17

Điều kiện (WashFwd AND FwdTimer.Q AND NOT Abort) → coil normal Go1.

## r18

Điều kiện (PauseFwd AND PauseFwdTimer.Q AND NOT Abort) → coil normal Go2.

## r19

Điều kiện (WashRev AND RevTimer.Q AND NOT Abort) → coil normal Go3.

## r20

Điều kiện (PauseRev AND (PauseRevTimer.Q AND NOT WashCount.Q) AND NOT Abort) → coil normal Go4.

## r21

Điều kiện (PauseRev AND (PauseRevTimer.Q AND WashCount.Q) AND NOT Abort) → coil normal Go5.

## r22

Điều kiện (Drain AND LevelEmpty AND NOT Abort) → coil normal Go6.

## r23

Điều kiện (Spinning AND SpinTimer.Q AND NOT Abort) → coil normal Go7.

## r24

Điều kiện GoStart → coil set Fill.

## r25

Điều kiện GoStart → coil reset Idle.

## r26

Điều kiện Go0 → coil set WashFwd.

## r27

Điều kiện Go0 → coil reset Fill.

## r28

Điều kiện Go1 → coil set PauseFwd.

## r29

Điều kiện Go1 → coil reset WashFwd.

## r30

Điều kiện Go2 → coil set WashRev.

## r31

Điều kiện Go2 → coil reset PauseFwd.

## r32

Điều kiện Go3 → coil set PauseRev.

## r33

Điều kiện Go3 → coil reset WashRev.

## r34

Điều kiện Go4 → coil set WashFwd.

## r35

Điều kiện Go4 → coil reset PauseRev.

## r36

Điều kiện Go5 → coil set Drain.

## r37

Điều kiện Go5 → coil reset PauseRev.

## r38

Điều kiện Go6 → coil set Spinning.

## r39

Điều kiện Go6 → coil reset Drain.

## r40

Điều kiện Go7 → coil set Complete.

## r41

Điều kiện Go7 → coil reset Spinning.

## r42

Điều kiện Abort → coil set Idle.

## r43

Điều kiện Abort → coil reset Fill.

## r44

Điều kiện Abort → coil reset WashFwd.

## r45

Điều kiện Abort → coil reset PauseFwd.

## r46

Điều kiện Abort → coil reset WashRev.

## r47

Điều kiện Abort → coil reset PauseRev.

## r48

Điều kiện Abort → coil reset Drain.

## r49

Điều kiện Abort → coil reset Spinning.

## r50

Điều kiện Abort → coil reset Complete.

## r51

Điều kiện (Fill AND NOT Abort AND NOT LevelFull AND NOT DrainValve) → coil normal FillValve.

## r52

Điều kiện (Drain AND NOT Abort AND NOT LevelEmpty AND NOT FillValve) → coil normal DrainValve.

## r53

Điều kiện (WashFwd AND NOT Abort AND NOT MotorRev AND NOT Spin) → coil normal MotorFwd.

## r54

Điều kiện (WashRev AND NOT Abort AND NOT MotorFwd AND NOT Spin) → coil normal MotorRev.

## r55

Điều kiện (Spinning AND NOT Abort AND LevelEmpty AND NOT FillValve AND NOT MotorFwd AND NOT MotorRev) → coil normal Spin.

## r56

Điều kiện (NOT Idle AND NOT Complete AND NOT Abort) → coil normal DoorLock.

## r57

Điều kiện (Complete AND NOT Abort) → coil normal Done.

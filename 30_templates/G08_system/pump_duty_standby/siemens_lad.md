# Siemens LAD mapping — Luân phiên hai bơm duty và standby



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

TON instance Feedback1Timer: IN=(Pump1Cmd AND NOT Running1); PT=T#3000ms. Đọc Q ở network sau.

## r02

TON instance Feedback2Timer: IN=(Pump2Cmd AND NOT Running2); PT=T#3000ms. Đọc Q ở network sau.

## r03

TON instance StaggerTimer: IN=StaggerHold; PT=T#5000ms. Đọc Q ở network sau.

## r04

Điều kiện StaggerTimer.Q → coil reset StaggerHold.

## r05

Điều kiện StaggerTimer.Q → coil set StaggerGap.

## r06

Điều kiện (NOT StaggerHold AND NOT StaggerTimer.Q) → coil reset StaggerGap.

## r07

Điều kiện (NOT StaggerHold AND NOT StaggerGap) → coil normal StartReady.

## r08

Điều kiện (Reset AND NOT PrevReset) → coil normal ResetRise.

## r09

Điều kiện (ResetRise AND NOT Fault1 AND NOT Feedback1Timer.Q) → coil reset Lock1.

## r10

Điều kiện (ResetRise AND NOT Fault2 AND NOT Feedback2Timer.Q) → coil reset Lock2.

## r11

Điều kiện (Fault1 OR Feedback1Timer.Q) → coil set Lock1.

## r12

Điều kiện (Fault2 OR Feedback2Timer.Q) → coil set Lock2.

## r13

Điều kiện Lock1 → coil set Alarm1.

## r14

Điều kiện NOT Lock1 → coil reset Alarm1.

## r15

Điều kiện Lock2 → coil set Alarm2.

## r16

Điều kiện NOT Lock2 → coil reset Alarm2.

## r17

Điều kiện (Lock1 AND Lock2) → coil normal AllPumpsFailed.

## r18

Điều kiện (Pref1 AND Pref2) → coil normal PrefConflict.

## r19

Điều kiện (DemandRun AND NOT PrevDemand) → coil normal DemandRise.

## r20

Điều kiện (DemandRise AND StopOK AND NOT PrefConflict) → coil normal NewCycle.

## r21

Điều kiện (NewCycle AND NOT Pref1 AND NOT Pref2) → coil normal AutoNewCycle.

## r22

Điều kiện (NOT DemandRun OR NOT StopOK OR PrefConflict) → coil reset RequestActive.

## r23

Điều kiện NewCycle → coil set RequestActive.

## r24

Điều kiện (NewCycle AND ((Pref2 AND NOT Pref1) OR (NOT Pref1 AND NOT Pref2 AND NextDuty2))) → coil set ActiveDuty2.

## r25

Điều kiện (NewCycle AND ((Pref1 AND NOT Pref2) OR (NOT Pref1 AND NOT Pref2 AND NOT NextDuty2))) → coil reset ActiveDuty2.

## r26

Điều kiện ((NextDuty2 AND NOT AutoNewCycle) OR (NOT NextDuty2 AND AutoNewCycle)) → coil normal NextDuty2.

## r27

Điều kiện (Lock1 AND NOT Lock2) → coil set ActiveDuty2.

## r28

Điều kiện (Lock2 AND NOT Lock1) → coil reset ActiveDuty2.

## r29

Điều kiện (RequestActive AND StopOK AND NOT Lock1 AND (NOT ActiveDuty2 OR HighDemand)) → coil normal Desired1.

## r30

Điều kiện (RequestActive AND StopOK AND NOT Lock2 AND (ActiveDuty2 OR HighDemand)) → coil normal Desired2.

## r31

Điều kiện (Desired1 AND (Pump1Cmd OR (StartReady AND (NOT ActiveDuty2 OR Pump2Cmd OR NOT Desired2)))) → coil normal Pump1Cmd.

## r32

Điều kiện (Pump1Cmd AND NOT PrevPump1Cmd) → coil normal Pump1NewStart.

## r33

Điều kiện (Desired2 AND (Pump2Cmd OR (StartReady AND (ActiveDuty2 OR Pump1Cmd OR NOT Desired1) AND NOT Pump1NewStart))) → coil normal Pump2Cmd.

## r34

Điều kiện (Pump2Cmd AND NOT PrevPump2Cmd) → coil normal Pump2NewStart.

## r35

Điều kiện (Pump1NewStart OR Pump2NewStart) → coil set StaggerHold.

## r36

Điều kiện Pump1Cmd → coil normal PrevPump1Cmd.

## r37

Điều kiện Pump2Cmd → coil normal PrevPump2Cmd.

## r38

Điều kiện DemandRun → coil normal PrevDemand.

## r39

Điều kiện Reset → coil normal PrevReset.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

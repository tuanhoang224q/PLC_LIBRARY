# Siemens LAD mapping — Trạm khoan kẹp – khoan – dwell – nâng – nhả – đếm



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

Điều kiện (StopOK AND OverloadOK) → coil normal Healthy.

## r7

TON instance StepClampTimer: IN=(StepClamp AND Healthy); PT=T#8000ms. Đọc Q ở network sau.

## r8

TON instance StepDownTimer: IN=(StepDown AND Healthy); PT=T#8000ms. Đọc Q ở network sau.

## r9

TON instance StepUpTimer: IN=(StepUp AND Healthy); PT=T#8000ms. Đọc Q ở network sau.

## r10

TON instance StepReleaseTimer: IN=(StepRelease AND Healthy); PT=T#8000ms. Đọc Q ở network sau.

## r11

TON instance StepRecoverTimer: IN=(StepRecover AND Healthy); PT=T#8000ms. Đọc Q ở network sau.

## r12

TON instance DwellTimer: IN=(StepDwell AND Healthy); PT=T#1000ms. Đọc Q ở network sau.

## r13

Điều kiện (StepClampTimer.Q OR StepDownTimer.Q OR StepUpTimer.Q OR StepReleaseTimer.Q OR StepRecoverTimer.Q) → coil normal Timeout.

## r14

Điều kiện ((StepDown OR StepDwell OR StepUp) AND NOT ClampedSensor) → coil normal LostClamp.

## r15

Điều kiện (TopPosition AND DepthReached) → coil normal SensorFault.

## r16

Điều kiện (LostClamp AND Healthy AND PartPresent AND NOT Alarm AND NOT Timeout AND NOT SensorFault) → coil normal EnterRecovery.

## r17

Điều kiện (ResetPulse AND Idle AND Healthy AND TopPosition AND NOT ClampedSensor AND NOT DepthReached AND NOT StartPB) → coil reset Alarm.

## r18

Điều kiện (Timeout OR LostClamp OR SensorFault OR NOT OverloadOK OR ((StepClamp OR StepDown OR StepDwell OR StepUp OR StepRecover) AND NOT PartPresent)) → coil set Alarm.

## r19

Điều kiện (Healthy AND NOT Alarm) → coil normal Enabled.

## r20

Điều kiện (Idle AND Enabled AND (StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached) AND NOT ResetPB) → coil normal Go1.

## r21

Điều kiện (StepClamp AND Enabled AND (ClampedSensor AND PartPresent)) → coil normal Go2.

## r22

Điều kiện (StepDown AND Enabled AND DepthReached) → coil normal Go3.

## r23

Điều kiện (StepDwell AND Enabled AND DwellTimer.Q) → coil normal Go4.

## r24

Điều kiện (StepUp AND Enabled AND TopPosition) → coil normal Go5.

## r25

Điều kiện (StepRelease AND Enabled AND NOT ClampedSensor) → coil normal Go6.

## r26

Điều kiện (StepDone AND Enabled AND NOT PartPresent) → coil normal Go7.

## r27

Điều kiện (StepRecover AND Healthy AND TopPosition) → coil normal Go8.

## r28

Điều kiện Go6 → coil normal CountPulse.

## r29

CTU instance ProductCount: CU=CountPulse; R=(CountResetPB AND (Idle OR StepDone) AND NOT StartPB); PV=3. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r30

Điều kiện Go1 → coil set StepClamp.

## r31

Điều kiện Go1 → coil reset Idle.

## r32

Điều kiện Go2 → coil set StepDown.

## r33

Điều kiện Go2 → coil reset StepClamp.

## r34

Điều kiện Go3 → coil set StepDwell.

## r35

Điều kiện Go3 → coil reset StepDown.

## r36

Điều kiện Go4 → coil set StepUp.

## r37

Điều kiện Go4 → coil reset StepDwell.

## r38

Điều kiện Go5 → coil set StepRelease.

## r39

Điều kiện Go5 → coil reset StepUp.

## r40

Điều kiện Go6 → coil set StepDone.

## r41

Điều kiện Go6 → coil reset StepRelease.

## r42

Điều kiện Go7 → coil set Idle.

## r43

Điều kiện Go7 → coil reset StepDone.

## r44

Điều kiện Go8 → coil set Idle.

## r45

Điều kiện Go8 → coil reset StepRecover.

## r46

Điều kiện EnterRecovery → coil set StepRecover.

## r47

Điều kiện EnterRecovery → coil reset Idle.

## r48

Điều kiện EnterRecovery → coil reset StepClamp.

## r49

Điều kiện EnterRecovery → coil reset StepDown.

## r50

Điều kiện EnterRecovery → coil reset StepDwell.

## r51

Điều kiện EnterRecovery → coil reset StepUp.

## r52

Điều kiện EnterRecovery → coil reset StepRelease.

## r53

Điều kiện EnterRecovery → coil reset StepDone.

## r54

Điều kiện (NOT Healthy OR Timeout OR SensorFault OR (Alarm AND NOT EnterRecovery AND NOT StepRecover) OR (StepRecover AND NOT PartPresent)) → coil normal Abort.

## r55

Điều kiện Abort → coil set Idle.

## r56

Điều kiện Abort → coil reset StepClamp.

## r57

Điều kiện Abort → coil reset StepDown.

## r58

Điều kiện Abort → coil reset StepDwell.

## r59

Điều kiện Abort → coil reset StepUp.

## r60

Điều kiện Abort → coil reset StepRelease.

## r61

Điều kiện Abort → coil reset StepDone.

## r62

Điều kiện Abort → coil reset StepRecover.

## r63

Điều kiện (Healthy AND NOT Alarm AND (StepClamp OR StepDown OR StepDwell OR StepUp)) → coil normal Clamp.

## r64

Điều kiện (Healthy AND NOT Alarm AND ClampedSensor AND (StepDown OR StepDwell OR StepUp)) → coil normal DrillMotor.

## r65

Điều kiện (Healthy AND NOT Alarm AND StepDown AND Clamp AND ClampedSensor AND DrillMotor AND NOT DrillUp) → coil normal DrillDown.

## r66

Điều kiện (Healthy AND ((StepUp AND NOT Alarm) OR (StepRecover AND NOT TopPosition)) AND NOT DrillDown) → coil normal DrillUp.

## r67

Điều kiện StepDone → coil normal Done.

## r68

Điều kiện ProductCount.Q → coil normal BatchFull.

## r69

Điều kiện (Initialized OR NOT Initialized) → coil normal Initialized.

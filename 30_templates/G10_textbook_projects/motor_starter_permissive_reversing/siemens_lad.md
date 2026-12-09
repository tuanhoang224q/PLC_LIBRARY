# Siemens LAD mapping — Khởi động động cơ đảo chiều với chuỗi cho phép, cảnh báo và chờ dừng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (NOT FwdPB AND NOT RevPB AND NOT HMI_Fwd AND NOT HMI_Rev) → coil normal Released.

## r02

Điều kiện (StartArmed OR Released) → coil normal StartArmed.

## r03

Điều kiện ((NOT RemoteSelect AND FwdPB) OR (RemoteSelect AND HMI_Fwd)) → coil normal SelectedFwd.

## r04

Điều kiện ((NOT RemoteSelect AND RevPB) OR (RemoteSelect AND HMI_Rev)) → coil normal SelectedRev.

## r05

Điều kiện (StartArmed AND SelectedFwd AND NOT PrevFwd) → coil normal FwdPulse.

## r06

Điều kiện (StartArmed AND SelectedRev AND NOT PrevRev) → coil normal RevPulse.

## r07

Điều kiện ((RemoteSelect AND NOT PrevMode) OR (NOT RemoteSelect AND PrevMode)) → coil normal ModeChanged.

## r08

Điều kiện (NOT StopOK OR (RemoteSelect AND HMI_Stop) OR ModeChanged OR ResetPB) → coil normal StopRequest.

## r09

Điều kiện (EStopOK AND OverloadOK AND CBOK) → coil normal Healthy.

## r10

TON instance CoastTimer: IN=(NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback); PT=T#5000ms. Đọc Q ở network sau.

## r11

TON instance FwdPickup: IN=(KM_Fwd AND NOT FwdFeedback AND NOT StopRequest); PT=T#1000ms. Đọc Q ở network sau.

## r12

TON instance RevPickup: IN=(KM_Rev AND NOT RevFeedback AND NOT StopRequest); PT=T#1000ms. Đọc Q ở network sau.

## r13

TON instance FwdDropout: IN=(NOT KM_Fwd AND FwdFeedback); PT=T#1000ms. Đọc Q ở network sau.

## r14

TON instance RevDropout: IN=(NOT KM_Rev AND RevFeedback); PT=T#1000ms. Đọc Q ở network sau.

## r15

Điều kiện (ResetPB AND NOT PrevReset AND Healthy AND StopOK AND Released AND NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback) → coil normal ResetAllowed.

## r16

Điều kiện (NOT ResetAllowed AND (Fault OR NOT EStopOK OR NOT OverloadOK OR NOT CBOK OR FwdPickup.Q OR RevPickup.Q OR FwdDropout.Q OR RevDropout.Q OR (FwdFeedback AND RevFeedback))) → coil normal Fault.

## r17

Điều kiện (Healthy AND NOT Fault AND NOT StopRequest) → coil normal MasterEnable.

## r17a

Điều kiện (NOT FwdRequest AND NOT RevRequest AND CoastTimer.Q) → coil normal IdleForStart.

## r18

Điều kiện (MasterEnable AND NOT RevRequest AND NOT RevFeedback AND ((FwdRequest AND (KM_Fwd OR NOT FwdFeedback)) OR (FwdPulse AND NOT SelectedRev AND IdleForStart))) → coil normal FwdRequest.

## r19

Điều kiện (MasterEnable AND NOT FwdRequest AND NOT FwdFeedback AND ((RevRequest AND (KM_Rev OR NOT RevFeedback)) OR (RevPulse AND NOT SelectedFwd AND IdleForStart))) → coil normal RevRequest.

## r20

TON instance AlarmTimer: IN=(FwdRequest OR RevRequest); PT=T#3000ms. Đọc Q ở network sau.

## r21

Điều kiện (FwdRequest AND AlarmTimer.Q AND NOT KM_Rev) → coil normal KM_Fwd.

## r22

Điều kiện (RevRequest AND AlarmTimer.Q AND NOT KM_Fwd) → coil normal KM_Rev.

## r23

Điều kiện ((FwdRequest OR RevRequest) AND NOT AlarmTimer.Q) → coil normal Buzzer.

## r24

Điều kiện ((KM_Fwd AND FwdFeedback) OR (KM_Rev AND RevFeedback)) → coil normal RunLamp.

## r25

Điều kiện (NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback) → coil normal StopLamp.

## r26

Điều kiện Fault → coil normal AlarmLamp.

## r27

Điều kiện (NOT CoastTimer.Q AND NOT KM_Fwd AND NOT KM_Rev) → coil normal CoastActive.

## r28

Điều kiện (MasterEnable AND StartArmed AND Released AND CoastTimer.Q AND NOT FwdRequest AND NOT RevRequest) → coil normal Ready.

## r29

Điều kiện SelectedFwd → coil normal PrevFwd.

## r30

Điều kiện SelectedRev → coil normal PrevRev.

## r31

Điều kiện ResetPB → coil normal PrevReset.

## r32

Điều kiện RemoteSelect → coil normal PrevMode.

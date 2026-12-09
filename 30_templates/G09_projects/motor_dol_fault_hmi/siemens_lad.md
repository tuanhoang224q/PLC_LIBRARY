# Siemens LAD mapping — Khởi động trực tiếp động cơ ba pha, lỗi và HMI



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (StartArmed OR (NOT StartPB AND NOT HMI_Start)) → coil normal StartArmed.

## r02

Điều kiện (StartPB AND NOT PrevLocal) → coil normal LocalRise.

## r03

Điều kiện (HMI_Start AND NOT PrevHMI) → coil normal RemoteRise.

## r04

Điều kiện (ResetPB AND NOT PrevReset) → coil normal ResetRise.

## r05

Điều kiện ((RemoteSelect AND NOT PrevMode) OR (NOT RemoteSelect AND PrevMode)) → coil normal ModeChanged.

## r06

Điều kiện (NOT StopOK OR (RemoteSelect AND HMI_Stop) OR ModeChanged) → coil normal StopRequest.

## r07

Điều kiện (ResetRise AND EStopOK AND OverloadOK AND NOT HighTemp AND NOT KM_Feedback AND NOT KM_Cmd AND NOT StartPB AND NOT HMI_Start) → coil normal ResetAllowed.

## r08

Điều kiện ((FaultEStop OR NOT EStopOK) AND NOT ResetAllowed) → coil normal FaultEStop.

## r09

Điều kiện ((FaultOverload OR NOT OverloadOK) AND NOT ResetAllowed) → coil normal FaultOverload.

## r10

Điều kiện ((FaultTemp OR HighTemp) AND NOT ResetAllowed) → coil normal FaultTemp.

## r11

Điều kiện (NOT StopRequest AND NOT ResetPB AND NOT FaultEStop AND NOT FaultOverload AND NOT FaultTemp AND NOT FaultFeedback AND (KM_Cmd OR (StartArmed AND NOT KM_Feedback AND ((LocalRise AND NOT RemoteSelect) OR (RemoteRise AND RemoteSelect))))) → coil normal RunRequest.

## r12

TON instance PickupTimer: IN=(RunRequest AND NOT KM_Feedback); PT=T#1000ms. Đọc Q ở network sau.

## r13

TON instance DropoutTimer: IN=(NOT RunRequest AND KM_Feedback); PT=T#1000ms. Đọc Q ở network sau.

## r14

Điều kiện ((FaultFeedback OR PickupTimer.Q OR DropoutTimer.Q) AND NOT ResetAllowed) → coil normal FaultFeedback.

## r15

Điều kiện (FaultEStop OR FaultOverload OR FaultTemp OR FaultFeedback) → coil normal Fault.

## r16

Điều kiện NOT Fault → coil normal MasterEnable.

## r17

Điều kiện (RunRequest AND MasterEnable AND NOT KM_Cmd) → coil normal NewStart.

## r18

Điều kiện (RunRequest AND MasterEnable) → coil normal KM_Cmd.

## r19

Điều kiện (KM_Cmd AND KM_Feedback) → coil normal Running.

## r20

Điều kiện (MasterEnable AND NOT StopRequest AND NOT ResetPB AND NOT KM_Cmd AND NOT KM_Feedback AND StartArmed) → coil normal Ready.

## r21

Điều kiện RemoteSelect → coil normal Remote.

## r22

Điều kiện Running → coil normal RunLamp.

## r23

Điều kiện (NOT KM_Cmd AND NOT KM_Feedback) → coil normal StopLamp.

## r24

Điều kiện Fault → coil normal AlarmLamp.

## r25

EN = (NewStart AND (StartCount < INT#99)); StartCount := LINT_TO_INT((INT_TO_LINT(StartCount) + INT_TO_LINT(INT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r26

Điều kiện StartPB → coil normal PrevLocal.

## r27

Điều kiện HMI_Start → coil normal PrevHMI.

## r28

Điều kiện ResetPB → coil normal PrevReset.

## r29

Điều kiện RemoteSelect → coil normal PrevMode.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

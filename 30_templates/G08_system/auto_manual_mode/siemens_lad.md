# Siemens LAD mapping — Chọn Off / Manual / Auto và dừng chu kỳ có kiểm soát



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (ModeOffBtn AND NOT PrevOff) → coil normal OffRise.

## r2

Điều kiện (ModeManBtn AND NOT PrevMan) → coil normal ManRise.

## r3

Điều kiện (ModeAutoBtn AND NOT PrevAuto) → coil normal AutoRise.

## r4

Điều kiện (AutoStart AND NOT PrevStart) → coil normal StartRise.

## r5

TON instance StopWatch: IN=(CycleStop AND AutoCycleActive AND StopOK AND NOT Alarm AND NOT StopFault); PT=T#5000ms. Đọc Q ở network sau.

## r6

Điều kiện StopWatch.Q → coil set StopFault.

## r7

Điều kiện (StopFaultAck AND StopOK AND NOT Alarm AND ModeOff AND NOT AutoCycleActive AND NOT CycleStop) → coil reset StopFault.

## r8

Điều kiện (StopOK AND NOT Alarm AND NOT StopFault) → coil normal SafeOK.

## r9

Điều kiện (SafeOK AND AllHome) → coil normal AutoReady.

## r10

Điều kiện (ModeAuto AND AutoCycleActive AND SafeOK AND (OffRise OR ManRise)) → coil normal StopRequest.

## r11

Điều kiện StopRequest → coil set CycleStop.

## r12

Điều kiện (OffRise OR NOT SafeOK) → coil reset PendingManual.

## r13

Điều kiện (ManRise AND NOT OffRise AND ModeAuto AND AutoCycleActive AND SafeOK) → coil set PendingManual.

## r14

Điều kiện (ModeAuto AND AutoCycleActive AND CycleStop AND CycleDone AND SafeOK) → coil normal StopComplete.

## r15

Điều kiện (NOT SafeOK OR (OffRise AND (NOT ModeAuto OR NOT AutoCycleActive)) OR (StopComplete AND NOT PendingManual)) → coil normal ToOff.

## r16

Điều kiện (SafeOK AND ((ManRise AND NOT OffRise AND (NOT ModeAuto OR NOT AutoCycleActive) AND NOT CycleStop) OR (StopComplete AND PendingManual))) → coil normal ToMan.

## r17

Điều kiện (AutoReady AND AutoRise AND NOT OffRise AND NOT ManRise AND NOT CycleStop AND (NOT ModeAuto OR NOT AutoCycleActive)) → coil normal ToAuto.

## r18

Điều kiện (AutoReady AND ModeAuto AND StartRise AND NOT AutoCycleActive AND NOT CycleStop AND NOT OffRise AND NOT ManRise AND NOT AutoRise AND NOT CycleDone) → coil normal StartPermit.

## r19

Điều kiện (ToOff OR ToAuto) → coil reset ModeManual.

## r20

Điều kiện (ToOff OR ToMan) → coil reset ModeAuto.

## r21

Điều kiện ToMan → coil set ModeManual.

## r22

Điều kiện ToAuto → coil set ModeAuto.

## r23

Điều kiện (NOT ModeManual AND NOT ModeAuto) → coil normal ModeOff.

## r24

Điều kiện StartPermit → coil set AutoCycleActive.

## r25

Điều kiện (NOT SafeOK OR CycleDone OR NOT ModeAuto) → coil reset AutoCycleActive.

## r26

Điều kiện (StopComplete OR NOT SafeOK OR NOT AutoCycleActive) → coil reset CycleStop.

## r27

Điều kiện (StopComplete OR NOT SafeOK OR NOT AutoCycleActive) → coil reset PendingManual.

## r28

Điều kiện (SafeOK AND ModeManual AND Motor1Man AND NOT Motor2Man) → coil normal Motor1Jog.

## r29

Điều kiện (SafeOK AND ModeManual AND Motor2Man AND NOT Motor1Man) → coil normal Motor2Jog.

## r30

Điều kiện (SafeOK AND ModeAuto AND AutoCycleActive AND Motor1AutoReq AND NOT Motor2AutoReq) → coil normal Motor1Run.

## r31

Điều kiện (SafeOK AND ModeAuto AND AutoCycleActive AND Motor2AutoReq AND NOT Motor1AutoReq) → coil normal Motor2Run.

## r32

Điều kiện (SafeOK AND ((Motor1Jog AND NOT Motor1Run) OR (Motor1Run AND NOT Motor1Jog)) AND NOT Motor2Jog AND NOT Motor2Run) → coil normal Motor1.

## r33

Điều kiện (SafeOK AND ((Motor2Jog AND NOT Motor2Run) OR (Motor2Run AND NOT Motor2Jog)) AND NOT Motor1Jog AND NOT Motor1Run) → coil normal Motor2.

## r34

Điều kiện ModeOffBtn → coil normal PrevOff.

## r35

Điều kiện ModeManBtn → coil normal PrevMan.

## r36

Điều kiện ModeAutoBtn → coil normal PrevAuto.

## r37

Điều kiện AutoStart → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

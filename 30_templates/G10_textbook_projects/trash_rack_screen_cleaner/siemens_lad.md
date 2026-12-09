# Siemens LAD mapping — Bộ làm sạch lưới chắn rác



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (SelHand AND NOT SelAuto) → coil normal HandMode.

## r2

Điều kiện (SelAuto AND NOT SelHand) → coil normal AutoMode.

## r3

Điều kiện (EStopOK AND StopOK AND BeltOverloadOK AND RakeOverloadOK) → coil normal Healthy.

## r4

Điều kiện (ResetPB AND NOT PrevReset) → coil normal ResetRise.

## r5

Điều kiện ResetPB → coil normal PrevReset.

## r6

Điều kiện (StrokeSensor AND NOT PrevStroke) → coil normal StrokeRise.

## r7

Điều kiện StrokeSensor → coil normal PrevStroke.

## r8

TON instance PickupTimer: IN=(BeltCmd AND NOT BeltFB); PT=T#5000ms. Đọc Q ở network sau.

## r9

TON instance NoPulseTimer: IN=(RakeCmd AND NOT StrokeRise); PT=T#20000ms. Đọc Q ở network sau.

## r10

TON instance RakeTimeout: IN=(RakePhase AND RakeCmd); PT=T#30000ms. Đọc Q ở network sau.

## r11

Điều kiện (NOT EStopOK OR NOT BeltOverloadOK OR NOT RakeOverloadOK OR PickupTimer.Q OR NoPulseTimer.Q OR RakeTimeout.Q OR (RakeCmd AND NOT BeltFB)) → coil normal FaultCause.

## r12

Điều kiện (ResetRise AND Healthy AND NOT SelAuto AND NOT SelHand AND NOT BeltFB) → coil normal ResetAllowed.

## r13

Điều kiện (FaultCause OR (Fault AND NOT ResetAllowed)) → coil normal Fault.

## r14

Điều kiện (Healthy AND NOT Fault AND NOT ResetPB AND (HandMode OR AutoMode)) → coil normal MasterEnable.

## r15

TON instance PreTimer: IN=(PrePhase AND BeltFB); PT=T#3000ms. Đọc Q ở network sau.

## r16

TON instance PostTimer: IN=PostPhase; PT=T#10000ms. Đọc Q ở network sau.

## r17

CTU instance StrokeCount: CU=(RakePhase AND RakeCmd AND StrokeRise); R=NOT RakePhase; PV=2. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r18

Điều kiện (PostPhase AND PostTimer.Q AND AutoMode AND MasterEnable) → coil normal Finish.

## r19

CTU instance ClogCount: CU=(Finish AND DiffHigh); R=(NOT DiffHigh OR NOT AutoMode OR NOT MasterEnable); PV=4. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.

## r20

Điều kiện (ClogCount.Q OR (Clogged AND (NOT ResetAllowed OR DiffHigh))) → coil normal Clogged.

## r21

Điều kiện (AutoMode AND MasterEnable AND NOT Clogged) → coil normal AutoPermit.

## r22

TON instance DiffTimer: IN=(AutoPermit AND DiffHigh); PT=T#5000ms. Đọc Q ở network sau.

## r23

TON instance IntervalTimer: IN=(AutoPermit AND NOT PrePhase AND NOT RakePhase AND NOT PostPhase); PT=T#30000ms. Đọc Q ở network sau.

## r24

Điều kiện (AutoPermit AND NOT PrePhase AND NOT RakePhase AND NOT PostPhase AND (DiffTimer.Q OR IntervalTimer.Q)) → coil normal StartCycle.

## r25

Điều kiện (PrePhase AND PreTimer.Q AND BeltFB) → coil normal ToRake.

## r26

Điều kiện (RakePhase AND StrokeCount.Q) → coil normal ToPost.

## r27

Điều kiện (AutoPermit AND (StartCycle OR (PrePhase AND NOT ToRake))) → coil normal PrePhase.

## r28

Điều kiện (AutoPermit AND (ToRake OR (RakePhase AND NOT ToPost))) → coil normal RakePhase.

## r29

Điều kiện (AutoPermit AND (ToPost OR (PostPhase AND NOT Finish))) → coil normal PostPhase.

## r30

Điều kiện (HandMode AND MasterEnable AND (HandArmed OR (NOT HandBelt AND NOT HandRake))) → coil normal HandArmed.

## r31

Điều kiện (MasterEnable AND (PrePhase OR RakePhase OR PostPhase OR (HandArmed AND HandBelt))) → coil normal BeltCmd.

## r32

Điều kiện (MasterEnable AND BeltCmd AND BeltFB AND (RakePhase OR (HandArmed AND HandRake))) → coil normal RakeCmd.

## r33

Điều kiện Fault → coil normal Horn.

## r34

Điều kiện Fault → coil normal FaultLamp.

## r35

Điều kiện Clogged → coil normal ClogAlarm.

## r36

Điều kiện AutoMode → coil normal AutoLamp.

## r37

Điều kiện HandMode → coil normal HandLamp.

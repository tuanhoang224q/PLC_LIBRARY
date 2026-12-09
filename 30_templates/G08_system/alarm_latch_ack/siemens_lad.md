# Siemens LAD mapping — Alarm tự giữ, xác nhận và còi



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance Filter1: IN=Src1; PT=T#300ms. Đọc Q ở network sau.

## r2

TON instance Filter2: IN=Src2; PT=T#300ms. Đọc Q ở network sau.

## r3

TON instance Filter3: IN=Src3; PT=T#300ms. Đọc Q ở network sau.

## r4

TON instance Filter4: IN=Src4; PT=T#300ms. Đọc Q ở network sau.

## r5

Điều kiện Filter1.Q → coil set Alarm1.

## r6

Điều kiện Filter2.Q → coil set Alarm2.

## r7

Điều kiện Filter3.Q → coil set Alarm3.

## r8

Điều kiện Filter4.Q → coil set Alarm4.

## r9

Điều kiện (Alarm1 AND NOT PrevAlarm1) → coil normal New1.

## r10

Điều kiện (Alarm2 AND NOT PrevAlarm2) → coil normal New2.

## r11

Điều kiện (Alarm3 AND NOT PrevAlarm3) → coil normal New3.

## r12

Điều kiện (Alarm4 AND NOT PrevAlarm4) → coil normal New4.

## r13

Điều kiện (Ack AND NOT PrevAck) → coil normal AckPulse.

## r14

Điều kiện (Reset AND NOT PrevReset) → coil normal ResetPulse.

## r15

Điều kiện (Silence AND NOT PrevSilence) → coil normal SilencePulse.

## r16

Điều kiện (StartBtn AND NOT PrevStart) → coil normal StartPulse.

## r17

Điều kiện AckPulse → coil reset Unacked1.

## r18

Điều kiện AckPulse → coil reset Unacked2.

## r19

Điều kiện AckPulse → coil reset Unacked3.

## r20

Điều kiện AckPulse → coil reset Unacked4.

## r21

Điều kiện New1 → coil set Unacked1.

## r22

Điều kiện New2 → coil set Unacked2.

## r23

Điều kiện New3 → coil set Unacked3.

## r24

Điều kiện New4 → coil set Unacked4.

## r25

Điều kiện (ResetPulse AND NOT Src1 AND NOT Filter1.Q AND NOT Unacked1) → coil reset Alarm1.

## r26

Điều kiện (ResetPulse AND NOT Src2 AND NOT Filter2.Q AND NOT Unacked2) → coil reset Alarm2.

## r27

Điều kiện (ResetPulse AND NOT Src3 AND NOT Filter3.Q AND NOT Unacked3) → coil reset Alarm3.

## r28

Điều kiện (ResetPulse AND NOT Src4 AND NOT Filter4.Q AND NOT Unacked4) → coil reset Alarm4.

## r29

Điều kiện (New1 OR New2 OR New3 OR New4) → coil normal NewAlarm.

## r30

Điều kiện (Alarm1 OR Alarm2 OR Alarm3 OR Alarm4) → coil normal AnyAlarm.

## r31

Điều kiện (Unacked1 OR Unacked2 OR Unacked3 OR Unacked4) → coil normal AnyUnacked.

## r32

Điều kiện (NewAlarm OR NOT AnyUnacked) → coil reset HornMuted.

## r33

Điều kiện (SilencePulse AND AnyUnacked AND NOT NewAlarm) → coil set HornMuted.

## r34

Điều kiện (AnyUnacked AND NOT HornMuted) → coil normal Horn.

## r35

TON instance BlinkOn: IN=(AnyUnacked AND NOT BlinkPhase); PT=T#500ms. Đọc Q ở network sau.

## r36

TON instance BlinkOff: IN=(AnyUnacked AND BlinkPhase); PT=T#500ms. Đọc Q ở network sau.

## r37

Điều kiện BlinkOn.Q → coil set BlinkPhase.

## r38

Điều kiện (BlinkOff.Q OR NOT AnyUnacked) → coil reset BlinkPhase.

## r39

Điều kiện ((AnyUnacked AND BlinkPhase) OR (AnyAlarm AND NOT AnyUnacked)) → coil normal AlarmLamp.

## r40

Điều kiện (NOT Alarm1 AND NOT Alarm2) → coil normal TripOK.

## r41

Điều kiện ((MachineRun OR StartPulse) AND StopOK AND TripOK) → coil normal MachineRun.

## r42

Điều kiện Alarm1 → coil normal PrevAlarm1.

## r43

Điều kiện Alarm2 → coil normal PrevAlarm2.

## r44

Điều kiện Alarm3 → coil normal PrevAlarm3.

## r45

Điều kiện Alarm4 → coil normal PrevAlarm4.

## r46

Điều kiện Ack → coil normal PrevAck.

## r47

Điều kiện Reset → coil normal PrevReset.

## r48

Điều kiện Silence → coil normal PrevSilence.

## r49

Điều kiện StartBtn → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

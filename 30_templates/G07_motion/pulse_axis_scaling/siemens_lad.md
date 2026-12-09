# Siemens LAD mapping — Pulse axis mechanical scaling and absolute request



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r01

Điều kiện (Start AND NOT PrevStart) → coil normal StartEdge.

## r02

Điều kiện ((PulsesPerRev >= DINT#1) AND (PulsesPerRev <= DINT#10000) AND (LeadMm >= DINT#1) AND (LeadMm <= DINT#1000) AND (TargetMm >= DINT#-100000) AND (TargetMm <= DINT#100000) AND (VelMmS >= DINT#1) AND (VelMmS <= DINT#100000) AND (MaxPulseHz >= DINT#10) AND (MaxPulseHz <= DINT#100000) AND (SoftMin >= DINT#-100000) AND (SoftMax <= DINT#100000) AND (SoftMin <= SoftMax) AND (AxActPulses >= DINT#-1000000) AND (AxActPulses <= DINT#1000000)) → coil normal ConfigOK.

## r03

EN = ConfigOK; ClampedMm := LIMIT(SoftMin, TargetMm, SoftMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r04

EN = ConfigOK; MulTarget := LINT_TO_DINT((DINT_TO_LINT(ClampedMm) * DINT_TO_LINT(PulsesPerRev))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r05

EN = ConfigOK; CalcPulses := LINT_TO_DINT((DINT_TO_LINT(MulTarget) / DINT_TO_LINT(LeadMm))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r06

EN = ConfigOK; MulVel := LINT_TO_DINT((DINT_TO_LINT(VelMmS) * DINT_TO_LINT(PulsesPerRev))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r07

EN = ConfigOK; CalcHz := LINT_TO_DINT((DINT_TO_LINT(MulVel) / DINT_TO_LINT(LeadMm))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r08

EN = ConfigOK; MulAct := LINT_TO_DINT((DINT_TO_LINT(AxActPulses) * DINT_TO_LINT(LeadMm))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r09

EN = ConfigOK; CalcMm := LINT_TO_DINT((DINT_TO_LINT(MulAct) / DINT_TO_LINT(PulsesPerRev))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

Điều kiện (ConfigOK AND (CalcPulses >= DINT#-999999) AND (CalcPulses <= DINT#999999)) → coil normal CalcOK.

## r11

Điều kiện NOT CalcOK → coil normal ConfigFault.

## r12

EN = ConfigOK; ActMm := CalcMm. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r13

EN = NOT ConfigOK; ActMm := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r14

Điều kiện (Active AND (PulseError OR PulseAborted)) → coil set Alarm.

## r15

Điều kiện (Active AND ConfigFault) → coil set Alarm.

## r16

TON instance MoveTimer: IN=Active; PT=T#5000ms. Đọc Q ở network sau.

## r17

Điều kiện MoveTimer.Q → coil set Alarm.

## r18

Điều kiện (Enable AND StopOK AND NOT AxError AND NOT Alarm AND NOT ConfigFault) → coil normal AxEnable.

## r19

Điều kiện (AxEnable AND AxHomed AND NOT PulseError AND NOT PulseAborted) → coil normal Healthy.

## r20

Điều kiện (((CalcPulses > AxActPulses) AND LimitPosOK) OR ((CalcPulses < AxActPulses) AND LimitNegOK) OR (CalcPulses = AxActPulses)) → coil normal DirectionOK.

## r21

Điều kiện (Active AND (PulseDone OR PulseError OR PulseAborted OR Alarm OR NOT Healthy OR NOT DirectionOK)) → coil normal EndMove.

## r22

Điều kiện (Active AND PulseDone AND Healthy AND NOT Alarm) → coil set MoveDone.

## r23

Điều kiện EndMove → coil reset Active.

## r24

Điều kiện (ResetPB AND AxStandstill AND NOT PulseBusy AND NOT Start AND NOT Active AND NOT PulseError AND NOT AxError) → coil reset Alarm.

## r25

Điều kiện (StartEdge AND Healthy AND AxStandstill AND NOT PulseBusy AND NOT PulseDone AND NOT Active AND NOT Alarm AND DirectionOK) → coil normal NewMove.

## r26

Điều kiện NewMove → coil reset MoveDone.

## r27

Điều kiện NewMove → coil set Active.

## r28

EN = NewMove; TargetPulses := CalcPulses. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r29

EN = NewMove; PulseHz := LIMIT(DINT#10, CalcHz, MaxPulseHz). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

Điều kiện (Active AND Healthy AND DirectionOK AND NOT ConfigFault) → coil normal PulseExec.

## r31

Điều kiện Start → coil normal PrevStart.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

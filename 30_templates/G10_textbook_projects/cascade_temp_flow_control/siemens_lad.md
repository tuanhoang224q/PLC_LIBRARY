# Siemens LAD mapping — Cascade nhiệt độ và lưu lượng



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện ((TempRaw < DINT#4000) OR (TempRaw > DINT#20000)) → coil normal TempFault.

## r2

Điều kiện ((FlowRaw < DINT#4000) OR (FlowRaw > DINT#20000)) → coil normal FlowFault.

## r3

Điều kiện (TempFault OR FlowFault) → coil normal SensorFault.

## r4

EN = NOT TempFault; TempOffset := LINT_TO_DINT((DINT_TO_LINT(TempRaw) - DINT_TO_LINT(DINT#4000))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r5

EN = (NOT TempFault AND (TempDiv > DINT#0)); TempPV := LINT_TO_DINT((DINT_TO_LINT(TempOffset) / DINT_TO_LINT(TempDiv))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = NOT FlowFault; FlowOffset := LINT_TO_DINT((DINT_TO_LINT(FlowRaw) - DINT_TO_LINT(DINT#4000))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = (NOT FlowFault AND (FlowDiv > DINT#0)); FlowPV := LINT_TO_DINT((DINT_TO_LINT(FlowOffset) / DINT_TO_LINT(FlowDiv))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

Điều kiện (SensorFault OR (Mode < DINT#0) OR (Mode > DINT#2)) → coil normal FaultCause.

## r9

Điều kiện (NOT TempFault AND (TempPV >= DINT#120)) → coil normal HighCause.

## r10

Điều kiện (Reset AND NOT PrevReset AND NOT Start AND EStopOK AND StopOK) → coil normal ResetAllowed.

## r11

Điều kiện (ResetAllowed AND NOT TempFault AND (TempPV <= DINT#110)) → coil normal HighReset.

## r12

Điều kiện (HighCause OR (HighTrip AND NOT HighReset)) → coil normal HighTrip.

## r13

Điều kiện (FaultCause OR (FaultTrip AND NOT ResetAllowed)) → coil normal FaultTrip.

## r14

Điều kiện (FaultTrip OR HighTrip) → coil normal Alarm.

## r15

Điều kiện (EStopOK AND StopOK AND NOT HighTrip) → coil normal MasterEnable.

## r16

Điều kiện (MasterEnable AND NOT Reset AND (Run OR (Armed AND Start AND NOT FaultTrip))) → coil normal Run.

## r17

Điều kiện (MasterEnable AND NOT FaultTrip AND NOT Start AND NOT Reset) → coil normal Armed.

## r18

Điều kiện (Run AND NOT FaultTrip) → coil normal ControlEnable.

## r19

Điều kiện (ControlEnable AND (Mode = DINT#2)) → coil normal CascadeActive.

## r20

Điều kiện (ControlEnable AND (Mode >= DINT#1)) → coil normal AutoActive.

## r21

Điều kiện (ControlEnable AND (NOT PrevControl OR (Mode <> PrevMode))) → coil normal ModeChanged.

## r22

EN = (FlowMax > DINT#0); TempSetBound := LIMIT(DINT#0, TempSet, DINT#110). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r23

EN = (FlowMax > DINT#0); LocalBound := LIMIT(DINT#0, LocalSet, FlowMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r24

EN = (FlowMax > DINT#0); SafeBound := LIMIT(DINT#0, SafeValve, DINT#100). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r25

TON instance MasterTimer: IN=(CascadeActive AND NOT ModeChanged AND NOT MasterSample); PT=T#1000ms. Đọc Q ở network sau.

## r26

Điều kiện MasterTimer.Q → coil normal MasterSample.

## r27

TON instance SlaveTimer: IN=(AutoActive AND NOT ModeChanged AND NOT SlaveSample); PT=T#100ms. Đọc Q ở network sau.

## r28

Điều kiện SlaveTimer.Q → coil normal SlaveSample.

## r29

EN = CascadeActive; MasterE := LINT_TO_DINT((DINT_TO_LINT(TempSetBound) - DINT_TO_LINT(TempPV))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r30

EN = CascadeActive; MasterP := LINT_TO_DINT((DINT_TO_LINT(MasterE) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r31

EN = (CascadeActive AND ModeChanged); MasterSP := SlaveSP. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r32

EN = (CascadeActive AND ModeChanged); MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterSP) - DINT_TO_LINT(MasterP))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r33

Điều kiện (MasterSample AND (((MasterE > DINT#0) AND (Valve < DINT#100)) OR ((MasterE < DINT#0) AND (Valve > DINT#0)))) → coil normal MasterIntegrate.

## r34

EN = MasterIntegrate; MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterI) + DINT_TO_LINT(MasterE))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r35

EN = MasterSample; MasterSP := LINT_TO_DINT((DINT_TO_LINT(MasterP) + DINT_TO_LINT(MasterI))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r36

EN = MasterSample; MasterSP := LIMIT(DINT#0, MasterSP, FlowMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r37

EN = MasterSample; MasterI := LINT_TO_DINT((DINT_TO_LINT(MasterSP) - DINT_TO_LINT(MasterP))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r38

EN = CascadeActive; SlaveSP := MasterSP. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r39

EN = (AutoActive AND NOT CascadeActive); SlaveSP := LocalBound. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r40

EN = NOT AutoActive; SlaveSP := FlowPV. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r41

EN = AutoActive; SlaveE := LINT_TO_DINT((DINT_TO_LINT(SlaveSP) - DINT_TO_LINT(FlowPV))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r42

EN = AutoActive; SlaveP := LINT_TO_DINT((DINT_TO_LINT(SlaveE) * DINT_TO_LINT(DINT#2))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r43

EN = (AutoActive AND ModeChanged); SlaveI := LINT_TO_DINT((DINT_TO_LINT(Valve) - DINT_TO_LINT(SlaveP))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r44

EN = SlaveSample; SlaveI := LINT_TO_DINT((DINT_TO_LINT(SlaveI) + DINT_TO_LINT(SlaveE))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r45

EN = SlaveSample; Valve := LINT_TO_DINT((DINT_TO_LINT(SlaveP) + DINT_TO_LINT(SlaveI))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r46

EN = SlaveSample; Valve := LIMIT(DINT#0, Valve, DINT#100). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r47

EN = SlaveSample; SlaveI := LINT_TO_DINT((DINT_TO_LINT(Valve) - DINT_TO_LINT(SlaveP))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r48

EN = (ControlEnable AND (Mode = DINT#0) AND NOT ModeChanged AND ManualApply AND NOT PrevApply); Valve := LIMIT(DINT#0, ManualValve, DINT#100). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r49

EN = (Run AND FaultTrip); Valve := SafeBound. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r50

EN = NOT Run; Valve := DINT#0. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r51

TON instance FlowTimer: IN=(AutoActive AND (Valve >= DINT#90) AND (SlaveSP >= DINT#30) AND (FlowPV < DINT#10)); PT=T#1000ms. Đọc Q ở network sau.

## r52

Điều kiện FlowTimer.Q → coil normal FlowWarning.

## r53

Điều kiện Reset → coil normal PrevReset.

## r54

Điều kiện ManualApply → coil normal PrevApply.

## r55

Điều kiện ControlEnable → coil normal PrevControl.

## r56

EN = (FlowMax > DINT#0); PrevMode := Mode. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

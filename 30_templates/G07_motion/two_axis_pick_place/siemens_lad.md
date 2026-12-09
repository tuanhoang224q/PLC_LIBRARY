# Siemens LAD mapping — Trình tự gắp đặt hai trục X/Z với vùng an toàn và giám sát lệnh



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

Điều kiện (StartPB AND NOT StartPrev) → coil normal StartEdge.

## r2

Điều kiện StartPB → coil normal StartPrev.

## r3

Điều kiện (ResetPB AND NOT ResetPrev) → coil normal ResetEdge.

## r4

Điều kiện ResetPB → coil normal ResetPrev.

## r5

EN = Enable; XPickClamp := LIMIT(SoftXMin, XPick, SoftXMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r6

EN = Enable; XPlaceClamp := LIMIT(SoftXMin, XPlace, SoftXMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r7

EN = Enable; XHomeClamp := LIMIT(SoftXMin, XHome, SoftXMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r8

EN = Enable; ZSafeClamp := LIMIT(SoftZMin, ZSafe, SoftZMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r9

EN = Enable; ZPickClamp := LIMIT(SoftZMin, ZPick, SoftZMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r10

EN = Enable; ZPlaceClamp := LIMIT(SoftZMin, ZPlace, SoftZMax). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r11

EN = Enable; ZSafeCeiling := LINT_TO_DINT((DINT_TO_LINT(ZSafeClamp) + DINT_TO_LINT(ZTolerance))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r12

Điều kiện (AxZStandstill AND (AxZActPos <= ZSafeCeiling)) → coil normal XSafe.

## r13

Điều kiện (Enable AND StopOK AND AxXPowered AND AxZPowered AND AxXHomed AND AxZHomed AND NOT AxXError AND NOT AxZError AND (SoftXMin <= SoftXMax) AND (SoftZMin <= SoftZMax) AND (ZTolerance >= DINT#0)) → coil normal Healthy.

## r14

Điều kiện (NOT Enable OR NOT StopOK OR AxXError OR AxZError OR AxXAborted OR AxZAborted OR (NOT AxXPowered AND NOT Idle) OR (NOT AxZPowered AND NOT Idle) OR (NOT AxXHomed AND NOT Idle) OR (NOT AxZHomed AND NOT Idle) OR (NOT XSafe AND (S2 OR S6 OR S10))) → coil normal Fault.

## r15

Điều kiện (ResetEdge AND NOT StartPB AND AxXStandstill AND AxZStandstill AND StopOK AND NOT AxXError AND NOT AxZError AND Enable) → coil normal Clear.

## r16

Điều kiện Clear → coil reset Alarm.

## r17

Điều kiện (NOT Idle AND Fault) → coil set Alarm.

## r18

Điều kiện (NOT S1 AND NOT S2 AND NOT S3 AND NOT S4 AND NOT S5 AND NOT S6 AND NOT S7 AND NOT S8 AND NOT S9 AND NOT S10) → coil set Idle.

## r19

Điều kiện (Healthy AND NOT Alarm AND NOT Fault) → coil normal Permit.

## r20

Điều kiện (Idle AND StartEdge AND Permit AND AxXStandstill AND AxZStandstill AND XSafe AND GripOpen) → coil normal StartGo.

## r21

Điều kiện Clear → coil reset CycleDone.

## r22

Điều kiện StartGo → coil reset CycleDone.

## r23

Điều kiện Transition → coil normal Gap.

## r24

Điều kiện (S1 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go1.

## r25

Điều kiện (S2 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go2.

## r26

Điều kiện (S3 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go3.

## r27

Điều kiện (S4 AND Permit AND NOT Gap AND GripClosed) → coil normal Go4.

## r28

Điều kiện (S5 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go5.

## r29

Điều kiện (S6 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go6.

## r30

Điều kiện (S7 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go7.

## r31

Điều kiện (S8 AND Permit AND NOT Gap AND GripOpen) → coil normal Go8.

## r32

Điều kiện (S9 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go9.

## r33

Điều kiện (S10 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go10.

## r34

Điều kiện (StartGo OR Go1 OR Go2 OR Go3 OR Go4 OR Go5 OR Go6 OR Go7 OR Go8 OR Go9 OR Go10) → coil normal Transition.

## r35

TON instance Timeout1: IN=(S1 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r36

Điều kiện (S1 AND Timeout1.Q) → coil set Alarm.

## r37

TON instance Timeout2: IN=(S2 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r38

Điều kiện (S2 AND Timeout2.Q) → coil set Alarm.

## r39

TON instance Timeout3: IN=(S3 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r40

Điều kiện (S3 AND Timeout3.Q) → coil set Alarm.

## r41

TON instance Timeout4: IN=(S4 AND Permit); PT=T#3000ms. Đọc Q ở network sau.

## r42

Điều kiện (S4 AND Timeout4.Q) → coil set Alarm.

## r43

TON instance Timeout5: IN=(S5 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r44

Điều kiện (S5 AND Timeout5.Q) → coil set Alarm.

## r45

TON instance Timeout6: IN=(S6 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r46

Điều kiện (S6 AND Timeout6.Q) → coil set Alarm.

## r47

TON instance Timeout7: IN=(S7 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r48

Điều kiện (S7 AND Timeout7.Q) → coil set Alarm.

## r49

TON instance Timeout8: IN=(S8 AND Permit); PT=T#3000ms. Đọc Q ở network sau.

## r50

Điều kiện (S8 AND Timeout8.Q) → coil set Alarm.

## r51

TON instance Timeout9: IN=(S9 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r52

Điều kiện (S9 AND Timeout9.Q) → coil set Alarm.

## r53

TON instance Timeout10: IN=(S10 AND Permit); PT=T#10000ms. Đọc Q ở network sau.

## r54

Điều kiện (S10 AND Timeout10.Q) → coil set Alarm.

## r55

Điều kiện (Permit AND NOT Alarm) → coil normal FinalPermit.

## r56

Điều kiện StartGo → coil set S1.

## r57

Điều kiện StartGo → coil reset Idle.

## r58

Điều kiện (Go1 AND FinalPermit) → coil set S2.

## r59

Điều kiện (Go1 AND FinalPermit) → coil reset S1.

## r60

Điều kiện (Go2 AND FinalPermit) → coil set S3.

## r61

Điều kiện (Go2 AND FinalPermit) → coil reset S2.

## r62

Điều kiện (Go3 AND FinalPermit) → coil set S4.

## r63

Điều kiện (Go3 AND FinalPermit) → coil reset S3.

## r64

Điều kiện (Go4 AND FinalPermit) → coil set S5.

## r65

Điều kiện (Go4 AND FinalPermit) → coil reset S4.

## r66

Điều kiện (Go5 AND FinalPermit) → coil set S6.

## r67

Điều kiện (Go5 AND FinalPermit) → coil reset S5.

## r68

Điều kiện (Go6 AND FinalPermit) → coil set S7.

## r69

Điều kiện (Go6 AND FinalPermit) → coil reset S6.

## r70

Điều kiện (Go7 AND FinalPermit) → coil set S8.

## r71

Điều kiện (Go7 AND FinalPermit) → coil reset S7.

## r72

Điều kiện (Go8 AND FinalPermit) → coil set S9.

## r73

Điều kiện (Go8 AND FinalPermit) → coil reset S8.

## r74

Điều kiện (Go9 AND FinalPermit) → coil set S10.

## r75

Điều kiện (Go9 AND FinalPermit) → coil reset S9.

## r76

Điều kiện (Go10 AND FinalPermit) → coil set Idle.

## r77

Điều kiện (Go10 AND FinalPermit) → coil set CycleDone.

## r78

Điều kiện (Go10 AND FinalPermit) → coil reset S10.

## r79

Điều kiện Clear → coil reset S1.

## r80

Điều kiện Clear → coil reset S2.

## r81

Điều kiện Clear → coil reset S3.

## r82

Điều kiện Clear → coil reset S4.

## r83

Điều kiện Clear → coil reset S5.

## r84

Điều kiện Clear → coil reset S6.

## r85

Điều kiện Clear → coil reset S7.

## r86

Điều kiện Clear → coil reset S8.

## r87

Điều kiện Clear → coil reset S9.

## r88

Điều kiện Clear → coil reset S10.

## r89

Điều kiện Clear → coil set Idle.

## r90

Điều kiện (S4 AND Permit) → coil set GripHeld.

## r91

Điều kiện (Go7 AND Permit) → coil reset GripHeld.

## r92

Điều kiện Clear → coil reset GripHeld.

## r93

EN = S2; AxXTargetPos := XPickClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r94

EN = S6; AxXTargetPos := XPlaceClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r95

EN = S10; AxXTargetPos := XHomeClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r96

EN = S1; AxZTargetPos := ZSafeClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r97

EN = S3; AxZTargetPos := ZPickClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r98

EN = S5; AxZTargetPos := ZSafeClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r99

EN = S7; AxZTargetPos := ZPlaceClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r100

EN = S9; AxZTargetPos := ZSafeClamp. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r101

Điều kiện ((LimitXPosOK AND (AxXTargetPos > AxXActPos)) OR (LimitXNegOK AND (AxXTargetPos < AxXActPos)) OR (AxXTargetPos = AxXActPos)) → coil normal XDirectionOK.

## r102

Điều kiện ((LimitZPosOK AND (AxZTargetPos > AxZActPos)) OR (LimitZNegOK AND (AxZTargetPos < AxZActPos)) OR (AxZTargetPos = AxZActPos)) → coil normal ZDirectionOK.

## r103

Điều kiện (FinalPermit AND NOT Gap AND NOT Transition AND (S2 OR S6 OR S10) AND XSafe AND XDirectionOK AND NOT AxZMoveAbsExec) → coil normal AxXMoveAbsExec.

## r104

Điều kiện (FinalPermit AND NOT Gap AND NOT Transition AND (S1 OR S3 OR S5 OR S7 OR S9) AND AxXStandstill AND ZDirectionOK AND NOT AxXMoveAbsExec) → coil normal AxZMoveAbsExec.

## r105

Điều kiện (Enable AND StopOK AND NOT AxXError) → coil normal AxXEnable.

## r106

Điều kiện (Enable AND StopOK AND NOT AxZError) → coil normal AxZEnable.

## r107

Điều kiện ((Fault OR Alarm) AND NOT AxXStandstill) → coil normal AxXStopExec.

## r108

Điều kiện ((Fault OR Alarm) AND NOT AxZStandstill) → coil normal AxZStopExec.

## r109

Điều kiện (GripHeld OR (S4 AND Permit)) → coil normal GripCmd.

## r110

Điều kiện (S1 OR S2 OR S3 OR S4 OR S5 OR S6 OR S7 OR S8 OR S9 OR S10) → coil normal Running.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

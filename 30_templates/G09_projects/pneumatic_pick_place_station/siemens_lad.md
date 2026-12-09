# Siemens LAD mapping — Trạm gắp đặt và phân loại khí nén



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r001

Điều kiện NOT Initialized → coil set Idle.

## r002

Điều kiện (Initialized AND StartPB AND NOT StartPrev) → coil normal StartPulse.

## r003

Điều kiện (Initialized AND ResetPB AND NOT ResetPrev) → coil normal ResetPulse.

## r004

Điều kiện StartPB → coil normal StartPrev.

## r005

Điều kiện ResetPB → coil normal ResetPrev.

## r006

Điều kiện (XHome AND ZUp AND GripOpen AND RejectHome) → coil normal Home.

## r007

Điều kiện ((XHome AND XExtended) OR (ZUp AND ZDown) OR (GripOpen AND GripClosed) OR (RejectHome AND RejectExtended) OR ((WaitPart OR WaitClear OR Complete) AND NOT Home)) → coil normal SensorFault.

## r008

TON instance T_PickDown: IN=PickDown; PT=T#8000ms. Đọc Q ở network sau.

## r009

TON instance T_CloseGrip: IN=CloseGrip; PT=T#8000ms. Đọc Q ở network sau.

## r010

TON instance T_Lift: IN=Lift; PT=T#8000ms. Đọc Q ở network sau.

## r011

TON instance T_Traverse: IN=Traverse; PT=T#8000ms. Đọc Q ở network sau.

## r012

TON instance T_PlaceDown: IN=PlaceDown; PT=T#8000ms. Đọc Q ở network sau.

## r013

TON instance T_OpenGrip: IN=OpenGrip; PT=T#8000ms. Đọc Q ở network sau.

## r014

TON instance T_Raise: IN=Raise; PT=T#8000ms. Đọc Q ở network sau.

## r015

TON instance T_ReturnX: IN=ReturnX; PT=T#8000ms. Đọc Q ở network sau.

## r016

TON instance T_PushReject: IN=PushReject; PT=T#8000ms. Đọc Q ở network sau.

## r017

TON instance T_RetractReject: IN=RetractReject; PT=T#8000ms. Đọc Q ở network sau.

## r018

TON instance T_CloseDwell: IN=(CloseGrip AND GripClosed); PT=T#300ms. Đọc Q ở network sau.

## r019

TON instance T_OpenDwell: IN=(OpenGrip AND GripOpen); PT=T#300ms. Đọc Q ở network sau.

## r020

TON instance T_RejectDwell: IN=(RetractReject AND RejectHome); PT=T#1000ms. Đọc Q ở network sau.

## r021

Điều kiện (T_PickDown.Q OR T_CloseGrip.Q OR T_Lift.Q OR T_Traverse.Q OR T_PlaceDown.Q OR T_OpenGrip.Q OR T_Raise.Q OR T_ReturnX.Q OR T_PushReject.Q OR T_RetractReject.Q) → coil normal Timeout.

## r022

Điều kiện (TrayFull AND ((WaitPart AND PartPresent AND PartType) OR (PartGood AND (PickDown OR CloseGrip OR Lift OR Traverse OR PlaceDown OR OpenGrip)))) → coil normal TrayFault.

## r023

Điều kiện (NOT EStopOK OR NOT PressureOK OR SensorFault OR Timeout OR TrayFault) → coil normal RawFault.

## r024

Điều kiện (ResetPulse AND Idle AND Home AND StopOK AND NOT StartPB AND NOT RawFault AND NOT TrayFull) → coil normal ResetAllowed.

## r025

Điều kiện (RawFault OR (Alarm AND NOT ResetAllowed)) → coil normal Alarm.

## r026

Điều kiện NOT Alarm → coil normal MasterEnable.

## r027

Điều kiện NOT MasterEnable → coil set Idle.

## r028

Điều kiện NOT MasterEnable → coil reset WaitPart.

## r029

Điều kiện NOT MasterEnable → coil reset PickDown.

## r030

Điều kiện NOT MasterEnable → coil reset CloseGrip.

## r031

Điều kiện NOT MasterEnable → coil reset Lift.

## r032

Điều kiện NOT MasterEnable → coil reset Traverse.

## r033

Điều kiện NOT MasterEnable → coil reset PlaceDown.

## r034

Điều kiện NOT MasterEnable → coil reset OpenGrip.

## r035

Điều kiện NOT MasterEnable → coil reset Raise.

## r036

Điều kiện NOT MasterEnable → coil reset ReturnX.

## r037

Điều kiện NOT MasterEnable → coil reset PushReject.

## r038

Điều kiện NOT MasterEnable → coil reset RetractReject.

## r039

Điều kiện NOT MasterEnable → coil reset Complete.

## r040

Điều kiện NOT MasterEnable → coil reset WaitClear.

## r041

Điều kiện (NOT Idle AND (StopReq OR NOT StopOK OR (RunAuto AND NOT AutoMode))) → coil normal StopReq.

## r042

Điều kiện (Idle AND MasterEnable AND StopOK AND StartPulse AND Home) → coil normal GoStart.

## r043

Điều kiện (WaitPart AND StopReq) → coil normal GoCancelWait.

## r044

Điều kiện (WaitPart AND NOT StopReq AND PartPresent AND Home) → coil normal GoPick.

## r045

Điều kiện (PickDown AND ZDown AND XHome AND GripOpen AND RejectHome) → coil normal GoPickDown.

## r046

Điều kiện (CloseGrip AND GripClosed AND XHome AND ZDown AND RejectHome AND T_CloseDwell.Q) → coil normal GoCloseGrip.

## r047

Điều kiện (Lift AND ZUp AND XHome AND GripClosed AND RejectHome) → coil normal GoLift.

## r048

Điều kiện (Traverse AND XExtended AND ZUp AND GripClosed AND RejectHome) → coil normal GoTraverse.

## r049

Điều kiện (PlaceDown AND ZDown AND XExtended AND GripClosed AND RejectHome) → coil normal GoPlaceDown.

## r050

Điều kiện (OpenGrip AND GripOpen AND XExtended AND ZDown AND RejectHome AND T_OpenDwell.Q) → coil normal GoOpenGrip.

## r051

Điều kiện (Raise AND ZUp AND XExtended AND GripOpen AND RejectHome) → coil normal GoRaise.

## r052

Điều kiện (ReturnX AND XHome AND ZUp AND GripOpen AND RejectHome AND PartGood) → coil normal GoGood.

## r053

Điều kiện (ReturnX AND XHome AND ZUp AND GripOpen AND RejectHome AND NOT PartGood) → coil normal GoReject.

## r054

Điều kiện (PushReject AND RejectExtended AND XHome AND ZUp AND GripOpen) → coil normal GoPushReject.

## r055

Điều kiện (RetractReject AND RejectHome AND XHome AND ZUp AND GripOpen AND T_RejectDwell.Q) → coil normal GoRetractReject.

## r056

Điều kiện (Complete AND RunAuto AND NOT StopReq) → coil normal GoRepeat.

## r057

Điều kiện (Complete AND (NOT RunAuto OR StopReq)) → coil normal GoEnd.

## r058

Điều kiện (WaitClear AND StopReq) → coil normal GoCancelClear.

## r059

Điều kiện (WaitClear AND NOT StopReq AND NOT PartPresent AND Home) → coil normal GoRearm.

## r060

Điều kiện ((GoStart AND AutoMode) OR (RunAuto AND NOT Idle)) → coil normal RunAuto.

## r061

Điều kiện ((GoPick AND PartType) OR (PartGood AND NOT GoPick AND NOT Idle)) → coil normal PartGood.

## r062

Điều kiện GoStart → coil set WaitPart.

## r063

Điều kiện GoStart → coil reset Idle.

## r064

Điều kiện GoCancelWait → coil set Idle.

## r065

Điều kiện GoCancelWait → coil reset WaitPart.

## r066

Điều kiện GoPick → coil set PickDown.

## r067

Điều kiện GoPick → coil reset WaitPart.

## r068

Điều kiện GoPickDown → coil set CloseGrip.

## r069

Điều kiện GoPickDown → coil reset PickDown.

## r070

Điều kiện GoCloseGrip → coil set Lift.

## r071

Điều kiện GoCloseGrip → coil reset CloseGrip.

## r072

Điều kiện GoLift → coil set Traverse.

## r073

Điều kiện GoLift → coil reset Lift.

## r074

Điều kiện GoTraverse → coil set PlaceDown.

## r075

Điều kiện GoTraverse → coil reset Traverse.

## r076

Điều kiện GoPlaceDown → coil set OpenGrip.

## r077

Điều kiện GoPlaceDown → coil reset PlaceDown.

## r078

Điều kiện GoOpenGrip → coil set Raise.

## r079

Điều kiện GoOpenGrip → coil reset OpenGrip.

## r080

Điều kiện GoRaise → coil set ReturnX.

## r081

Điều kiện GoRaise → coil reset Raise.

## r082

Điều kiện GoGood → coil set Complete.

## r083

Điều kiện GoGood → coil reset ReturnX.

## r084

Điều kiện GoReject → coil set PushReject.

## r085

Điều kiện GoReject → coil reset ReturnX.

## r086

Điều kiện GoPushReject → coil set RetractReject.

## r087

Điều kiện GoPushReject → coil reset PushReject.

## r088

Điều kiện GoRetractReject → coil set Complete.

## r089

Điều kiện GoRetractReject → coil reset RetractReject.

## r090

Điều kiện GoRepeat → coil set WaitClear.

## r091

Điều kiện GoRepeat → coil reset Complete.

## r092

Điều kiện GoEnd → coil set Idle.

## r093

Điều kiện GoEnd → coil reset Complete.

## r094

Điều kiện GoCancelClear → coil set Idle.

## r095

Điều kiện GoCancelClear → coil reset WaitClear.

## r096

Điều kiện GoRearm → coil set WaitPart.

## r097

Điều kiện GoRearm → coil reset WaitClear.

## r098

Điều kiện NOT Idle → coil normal CycleActive.

## r099

EN = Complete; TotalCount := LINT_TO_DINT((DINT_TO_LINT(TotalCount) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r100

EN = (TotalCount > DINT#32767); TotalCount := DINT#32767. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r101

EN = (Complete AND PartGood); GoodCount := LINT_TO_DINT((DINT_TO_LINT(GoodCount) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r102

EN = (GoodCount > DINT#32767); GoodCount := DINT#32767. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r103

EN = (Complete AND NOT PartGood); RejectCount := LINT_TO_DINT((DINT_TO_LINT(RejectCount) + DINT_TO_LINT(DINT#1))). Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r104

EN = (RejectCount > DINT#32767); RejectCount := DINT#32767. Dùng CMP cho compare, MOVE, ADD/SUB/MUL/DIV, LIMIT và CONVERT theo kiểu; REAL sang nguyên dùng TRUNC. EN FALSE giữ đích.

## r105

Điều kiện (MasterEnable AND Traverse AND ZUp AND GripClosed AND RejectHome AND NOT XRetract) → coil normal XExtend.

## r106

Điều kiện (MasterEnable AND ReturnX AND ZUp AND GripOpen AND RejectHome AND NOT XExtend) → coil normal XRetract.

## r107

Điều kiện (MasterEnable AND ((PickDown AND XHome AND GripOpen) OR (PlaceDown AND XExtended AND GripClosed)) AND RejectHome AND NOT ZValveUp) → coil normal ZValveDown.

## r108

Điều kiện (MasterEnable AND ((Lift AND XHome AND GripClosed) OR (Raise AND XExtended AND GripOpen)) AND RejectHome AND NOT ZValveDown) → coil normal ZValveUp.

## r109

Điều kiện (MasterEnable AND CloseGrip AND XHome AND ZDown AND RejectHome AND NOT GripValveOpen) → coil normal GripValveClose.

## r110

Điều kiện (MasterEnable AND OpenGrip AND XExtended AND ZDown AND RejectHome AND NOT GripValveClose) → coil normal GripValveOpen.

## r111

Điều kiện (MasterEnable AND PushReject AND XHome AND ZUp AND GripOpen) → coil normal RejectExtend.

## r112

Điều kiện CycleActive → coil normal RunLamp.

## r113

Điều kiện Idle → coil normal StopLamp.

## r114

Điều kiện AutoMode → coil normal AutoLamp.

## r115

Điều kiện Complete → coil normal Beep.

## r116

Điều kiện (Initialized OR NOT Initialized) → coil normal Initialized.

Khai báo tag INT/DINT/REAL đúng bảng biến; map module analog theo dải raw của mẫu. NORM_X/SCALE_X là cách chuẩn S7-1200: 2858fe1bb0a9, trang PDF 92, 268–269. Đây là mô tả network, chưa build trong TIA. Phép nguyên giữ phần thấp 16/32 bit; xử lý riêng MIN/-1 để khớp hợp đồng wrap.

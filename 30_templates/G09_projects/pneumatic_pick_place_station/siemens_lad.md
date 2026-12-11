# Siemens LAD mapping — Pneumatic pick-and-place and sorting station



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r001

Condition NOT Initialized → coil set Idle.

## r002

Condition (Initialized AND StartPB AND NOT StartPrev) → coil normal StartPulse.

## r003

Condition (Initialized AND ResetPB AND NOT ResetPrev) → coil normal ResetPulse.

## r004

Condition StartPB → coil normal StartPrev.

## r005

Condition ResetPB → coil normal ResetPrev.

## r006

Condition (XHome AND ZUp AND GripOpen AND RejectHome) → coil normal Home.

## r007

Condition ((XHome AND XExtended) OR (ZUp AND ZDown) OR (GripOpen AND GripClosed) OR (RejectHome AND RejectExtended) OR ((WaitPart OR WaitClear OR Complete) AND NOT Home)) → coil normal SensorFault.

## r008

TON instance T_PickDown: IN=PickDown; PT=T#8000ms. Read Q in a subsequent network.

## r009

TON instance T_CloseGrip: IN=CloseGrip; PT=T#8000ms. Read Q in a subsequent network.

## r010

TON instance T_Lift: IN=Lift; PT=T#8000ms. Read Q in a subsequent network.

## r011

TON instance T_Traverse: IN=Traverse; PT=T#8000ms. Read Q in a subsequent network.

## r012

TON instance T_PlaceDown: IN=PlaceDown; PT=T#8000ms. Read Q in a subsequent network.

## r013

TON instance T_OpenGrip: IN=OpenGrip; PT=T#8000ms. Read Q in a subsequent network.

## r014

TON instance T_Raise: IN=Raise; PT=T#8000ms. Read Q in a subsequent network.

## r015

TON instance T_ReturnX: IN=ReturnX; PT=T#8000ms. Read Q in a subsequent network.

## r016

TON instance T_PushReject: IN=PushReject; PT=T#8000ms. Read Q in a subsequent network.

## r017

TON instance T_RetractReject: IN=RetractReject; PT=T#8000ms. Read Q in a subsequent network.

## r018

TON instance T_CloseDwell: IN=(CloseGrip AND GripClosed); PT=T#300ms. Read Q in a subsequent network.

## r019

TON instance T_OpenDwell: IN=(OpenGrip AND GripOpen); PT=T#300ms. Read Q in a subsequent network.

## r020

TON instance T_RejectDwell: IN=(RetractReject AND RejectHome); PT=T#1000ms. Read Q in a subsequent network.

## r021

Condition (T_PickDown.Q OR T_CloseGrip.Q OR T_Lift.Q OR T_Traverse.Q OR T_PlaceDown.Q OR T_OpenGrip.Q OR T_Raise.Q OR T_ReturnX.Q OR T_PushReject.Q OR T_RetractReject.Q) → coil normal Timeout.

## r022

Condition (TrayFull AND ((WaitPart AND PartPresent AND PartType) OR (PartGood AND (PickDown OR CloseGrip OR Lift OR Traverse OR PlaceDown OR OpenGrip)))) → coil normal TrayFault.

## r023

Condition (NOT EStopOK OR NOT PressureOK OR SensorFault OR Timeout OR TrayFault) → coil normal RawFault.

## r024

Condition (ResetPulse AND Idle AND Home AND StopOK AND NOT StartPB AND NOT RawFault AND NOT TrayFull) → coil normal ResetAllowed.

## r025

Condition (RawFault OR (Alarm AND NOT ResetAllowed)) → coil normal Alarm.

## r026

Condition NOT Alarm → coil normal MasterEnable.

## r027

Condition NOT MasterEnable → coil set Idle.

## r028

Condition NOT MasterEnable → coil reset WaitPart.

## r029

Condition NOT MasterEnable → coil reset PickDown.

## r030

Condition NOT MasterEnable → coil reset CloseGrip.

## r031

Condition NOT MasterEnable → coil reset Lift.

## r032

Condition NOT MasterEnable → coil reset Traverse.

## r033

Condition NOT MasterEnable → coil reset PlaceDown.

## r034

Condition NOT MasterEnable → coil reset OpenGrip.

## r035

Condition NOT MasterEnable → coil reset Raise.

## r036

Condition NOT MasterEnable → coil reset ReturnX.

## r037

Condition NOT MasterEnable → coil reset PushReject.

## r038

Condition NOT MasterEnable → coil reset RetractReject.

## r039

Condition NOT MasterEnable → coil reset Complete.

## r040

Condition NOT MasterEnable → coil reset WaitClear.

## r041

Condition (NOT Idle AND (StopReq OR NOT StopOK OR (RunAuto AND NOT AutoMode))) → coil normal StopReq.

## r042

Condition (Idle AND MasterEnable AND StopOK AND StartPulse AND Home) → coil normal GoStart.

## r043

Condition (WaitPart AND StopReq) → coil normal GoCancelWait.

## r044

Condition (WaitPart AND NOT StopReq AND PartPresent AND Home) → coil normal GoPick.

## r045

Condition (PickDown AND ZDown AND XHome AND GripOpen AND RejectHome) → coil normal GoPickDown.

## r046

Condition (CloseGrip AND GripClosed AND XHome AND ZDown AND RejectHome AND T_CloseDwell.Q) → coil normal GoCloseGrip.

## r047

Condition (Lift AND ZUp AND XHome AND GripClosed AND RejectHome) → coil normal GoLift.

## r048

Condition (Traverse AND XExtended AND ZUp AND GripClosed AND RejectHome) → coil normal GoTraverse.

## r049

Condition (PlaceDown AND ZDown AND XExtended AND GripClosed AND RejectHome) → coil normal GoPlaceDown.

## r050

Condition (OpenGrip AND GripOpen AND XExtended AND ZDown AND RejectHome AND T_OpenDwell.Q) → coil normal GoOpenGrip.

## r051

Condition (Raise AND ZUp AND XExtended AND GripOpen AND RejectHome) → coil normal GoRaise.

## r052

Condition (ReturnX AND XHome AND ZUp AND GripOpen AND RejectHome AND PartGood) → coil normal GoGood.

## r053

Condition (ReturnX AND XHome AND ZUp AND GripOpen AND RejectHome AND NOT PartGood) → coil normal GoReject.

## r054

Condition (PushReject AND RejectExtended AND XHome AND ZUp AND GripOpen) → coil normal GoPushReject.

## r055

Condition (RetractReject AND RejectHome AND XHome AND ZUp AND GripOpen AND T_RejectDwell.Q) → coil normal GoRetractReject.

## r056

Condition (Complete AND RunAuto AND NOT StopReq) → coil normal GoRepeat.

## r057

Condition (Complete AND (NOT RunAuto OR StopReq)) → coil normal GoEnd.

## r058

Condition (WaitClear AND StopReq) → coil normal GoCancelClear.

## r059

Condition (WaitClear AND NOT StopReq AND NOT PartPresent AND Home) → coil normal GoRearm.

## r060

Condition ((GoStart AND AutoMode) OR (RunAuto AND NOT Idle)) → coil normal RunAuto.

## r061

Condition ((GoPick AND PartType) OR (PartGood AND NOT GoPick AND NOT Idle)) → coil normal PartGood.

## r062

Condition GoStart → coil set WaitPart.

## r063

Condition GoStart → coil reset Idle.

## r064

Condition GoCancelWait → coil set Idle.

## r065

Condition GoCancelWait → coil reset WaitPart.

## r066

Condition GoPick → coil set PickDown.

## r067

Condition GoPick → coil reset WaitPart.

## r068

Condition GoPickDown → coil set CloseGrip.

## r069

Condition GoPickDown → coil reset PickDown.

## r070

Condition GoCloseGrip → coil set Lift.

## r071

Condition GoCloseGrip → coil reset CloseGrip.

## r072

Condition GoLift → coil set Traverse.

## r073

Condition GoLift → coil reset Lift.

## r074

Condition GoTraverse → coil set PlaceDown.

## r075

Condition GoTraverse → coil reset Traverse.

## r076

Condition GoPlaceDown → coil set OpenGrip.

## r077

Condition GoPlaceDown → coil reset PlaceDown.

## r078

Condition GoOpenGrip → coil set Raise.

## r079

Condition GoOpenGrip → coil reset OpenGrip.

## r080

Condition GoRaise → coil set ReturnX.

## r081

Condition GoRaise → coil reset Raise.

## r082

Condition GoGood → coil set Complete.

## r083

Condition GoGood → coil reset ReturnX.

## r084

Condition GoReject → coil set PushReject.

## r085

Condition GoReject → coil reset ReturnX.

## r086

Condition GoPushReject → coil set RetractReject.

## r087

Condition GoPushReject → coil reset PushReject.

## r088

Condition GoRetractReject → coil set Complete.

## r089

Condition GoRetractReject → coil reset RetractReject.

## r090

Condition GoRepeat → coil set WaitClear.

## r091

Condition GoRepeat → coil reset Complete.

## r092

Condition GoEnd → coil set Idle.

## r093

Condition GoEnd → coil reset Complete.

## r094

Condition GoCancelClear → coil set Idle.

## r095

Condition GoCancelClear → coil reset WaitClear.

## r096

Condition GoRearm → coil set WaitPart.

## r097

Condition GoRearm → coil reset WaitClear.

## r098

Condition NOT Idle → coil normal CycleActive.

## r099

EN = Complete; TotalCount := LINT_TO_DINT((DINT_TO_LINT(TotalCount) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r100

EN = (TotalCount > DINT#32767); TotalCount := DINT#32767. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r101

EN = (Complete AND PartGood); GoodCount := LINT_TO_DINT((DINT_TO_LINT(GoodCount) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r102

EN = (GoodCount > DINT#32767); GoodCount := DINT#32767. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r103

EN = (Complete AND NOT PartGood); RejectCount := LINT_TO_DINT((DINT_TO_LINT(RejectCount) + DINT_TO_LINT(DINT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r104

EN = (RejectCount > DINT#32767); RejectCount := DINT#32767. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r105

Condition (MasterEnable AND Traverse AND ZUp AND GripClosed AND RejectHome AND NOT XRetract) → coil normal XExtend.

## r106

Condition (MasterEnable AND ReturnX AND ZUp AND GripOpen AND RejectHome AND NOT XExtend) → coil normal XRetract.

## r107

Condition (MasterEnable AND ((PickDown AND XHome AND GripOpen) OR (PlaceDown AND XExtended AND GripClosed)) AND RejectHome AND NOT ZValveUp) → coil normal ZValveDown.

## r108

Condition (MasterEnable AND ((Lift AND XHome AND GripClosed) OR (Raise AND XExtended AND GripOpen)) AND RejectHome AND NOT ZValveDown) → coil normal ZValveUp.

## r109

Condition (MasterEnable AND CloseGrip AND XHome AND ZDown AND RejectHome AND NOT GripValveOpen) → coil normal GripValveClose.

## r110

Condition (MasterEnable AND OpenGrip AND XExtended AND ZDown AND RejectHome AND NOT GripValveClose) → coil normal GripValveOpen.

## r111

Condition (MasterEnable AND PushReject AND XHome AND ZUp AND GripOpen) → coil normal RejectExtend.

## r112

Condition CycleActive → coil normal RunLamp.

## r113

Condition Idle → coil normal StopLamp.

## r114

Condition AutoMode → coil normal AutoLamp.

## r115

Condition Complete → coil normal Beep.

## r116

Condition (Initialized OR NOT Initialized) → coil normal Initialized.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

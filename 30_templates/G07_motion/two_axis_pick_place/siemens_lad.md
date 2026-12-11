# Siemens LAD mapping — Two-axis X/Z pick-and-place sequence with safety zone and command monitoring



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (StartPB AND NOT StartPrev) → coil normal StartEdge.

## r2

Condition StartPB → coil normal StartPrev.

## r3

Condition (ResetPB AND NOT ResetPrev) → coil normal ResetEdge.

## r4

Condition ResetPB → coil normal ResetPrev.

## r5

EN = Enable; XPickClamp := LIMIT(SoftXMin, XPick, SoftXMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

EN = Enable; XPlaceClamp := LIMIT(SoftXMin, XPlace, SoftXMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r7

EN = Enable; XHomeClamp := LIMIT(SoftXMin, XHome, SoftXMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

EN = Enable; ZSafeClamp := LIMIT(SoftZMin, ZSafe, SoftZMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r9

EN = Enable; ZPickClamp := LIMIT(SoftZMin, ZPick, SoftZMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r10

EN = Enable; ZPlaceClamp := LIMIT(SoftZMin, ZPlace, SoftZMax). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r11

EN = Enable; ZSafeCeiling := LINT_TO_DINT((DINT_TO_LINT(ZSafeClamp) + DINT_TO_LINT(ZTolerance))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r12

Condition (AxZStandstill AND (AxZActPos <= ZSafeCeiling)) → coil normal XSafe.

## r13

Condition (Enable AND StopOK AND AxXPowered AND AxZPowered AND AxXHomed AND AxZHomed AND NOT AxXError AND NOT AxZError AND (SoftXMin <= SoftXMax) AND (SoftZMin <= SoftZMax) AND (ZTolerance >= DINT#0)) → coil normal Healthy.

## r14

Condition (NOT Enable OR NOT StopOK OR AxXError OR AxZError OR AxXAborted OR AxZAborted OR (NOT AxXPowered AND NOT Idle) OR (NOT AxZPowered AND NOT Idle) OR (NOT AxXHomed AND NOT Idle) OR (NOT AxZHomed AND NOT Idle) OR (NOT XSafe AND (S2 OR S6 OR S10))) → coil normal Fault.

## r15

Condition (ResetEdge AND NOT StartPB AND AxXStandstill AND AxZStandstill AND StopOK AND NOT AxXError AND NOT AxZError AND Enable) → coil normal Clear.

## r16

Condition Clear → coil reset Alarm.

## r17

Condition (NOT Idle AND Fault) → coil set Alarm.

## r18

Condition (NOT S1 AND NOT S2 AND NOT S3 AND NOT S4 AND NOT S5 AND NOT S6 AND NOT S7 AND NOT S8 AND NOT S9 AND NOT S10) → coil set Idle.

## r19

Condition (Healthy AND NOT Alarm AND NOT Fault) → coil normal Permit.

## r20

Condition (Idle AND StartEdge AND Permit AND AxXStandstill AND AxZStandstill AND XSafe AND GripOpen) → coil normal StartGo.

## r21

Condition Clear → coil reset CycleDone.

## r22

Condition StartGo → coil reset CycleDone.

## r23

Condition Transition → coil normal Gap.

## r24

Condition (S1 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go1.

## r25

Condition (S2 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go2.

## r26

Condition (S3 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go3.

## r27

Condition (S4 AND Permit AND NOT Gap AND GripClosed) → coil normal Go4.

## r28

Condition (S5 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go5.

## r29

Condition (S6 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go6.

## r30

Condition (S7 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go7.

## r31

Condition (S8 AND Permit AND NOT Gap AND GripOpen) → coil normal Go8.

## r32

Condition (S9 AND Permit AND NOT Gap AND (AxZDone AND AxZStandstill)) → coil normal Go9.

## r33

Condition (S10 AND Permit AND NOT Gap AND (AxXDone AND AxXStandstill)) → coil normal Go10.

## r34

Condition (StartGo OR Go1 OR Go2 OR Go3 OR Go4 OR Go5 OR Go6 OR Go7 OR Go8 OR Go9 OR Go10) → coil normal Transition.

## r35

TON instance Timeout1: IN=(S1 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r36

Condition (S1 AND Timeout1.Q) → coil set Alarm.

## r37

TON instance Timeout2: IN=(S2 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r38

Condition (S2 AND Timeout2.Q) → coil set Alarm.

## r39

TON instance Timeout3: IN=(S3 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r40

Condition (S3 AND Timeout3.Q) → coil set Alarm.

## r41

TON instance Timeout4: IN=(S4 AND Permit); PT=T#3000ms. Read Q in a subsequent network.

## r42

Condition (S4 AND Timeout4.Q) → coil set Alarm.

## r43

TON instance Timeout5: IN=(S5 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r44

Condition (S5 AND Timeout5.Q) → coil set Alarm.

## r45

TON instance Timeout6: IN=(S6 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r46

Condition (S6 AND Timeout6.Q) → coil set Alarm.

## r47

TON instance Timeout7: IN=(S7 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r48

Condition (S7 AND Timeout7.Q) → coil set Alarm.

## r49

TON instance Timeout8: IN=(S8 AND Permit); PT=T#3000ms. Read Q in a subsequent network.

## r50

Condition (S8 AND Timeout8.Q) → coil set Alarm.

## r51

TON instance Timeout9: IN=(S9 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r52

Condition (S9 AND Timeout9.Q) → coil set Alarm.

## r53

TON instance Timeout10: IN=(S10 AND Permit); PT=T#10000ms. Read Q in a subsequent network.

## r54

Condition (S10 AND Timeout10.Q) → coil set Alarm.

## r55

Condition (Permit AND NOT Alarm) → coil normal FinalPermit.

## r56

Condition StartGo → coil set S1.

## r57

Condition StartGo → coil reset Idle.

## r58

Condition (Go1 AND FinalPermit) → coil set S2.

## r59

Condition (Go1 AND FinalPermit) → coil reset S1.

## r60

Condition (Go2 AND FinalPermit) → coil set S3.

## r61

Condition (Go2 AND FinalPermit) → coil reset S2.

## r62

Condition (Go3 AND FinalPermit) → coil set S4.

## r63

Condition (Go3 AND FinalPermit) → coil reset S3.

## r64

Condition (Go4 AND FinalPermit) → coil set S5.

## r65

Condition (Go4 AND FinalPermit) → coil reset S4.

## r66

Condition (Go5 AND FinalPermit) → coil set S6.

## r67

Condition (Go5 AND FinalPermit) → coil reset S5.

## r68

Condition (Go6 AND FinalPermit) → coil set S7.

## r69

Condition (Go6 AND FinalPermit) → coil reset S6.

## r70

Condition (Go7 AND FinalPermit) → coil set S8.

## r71

Condition (Go7 AND FinalPermit) → coil reset S7.

## r72

Condition (Go8 AND FinalPermit) → coil set S9.

## r73

Condition (Go8 AND FinalPermit) → coil reset S8.

## r74

Condition (Go9 AND FinalPermit) → coil set S10.

## r75

Condition (Go9 AND FinalPermit) → coil reset S9.

## r76

Condition (Go10 AND FinalPermit) → coil set Idle.

## r77

Condition (Go10 AND FinalPermit) → coil set CycleDone.

## r78

Condition (Go10 AND FinalPermit) → coil reset S10.

## r79

Condition Clear → coil reset S1.

## r80

Condition Clear → coil reset S2.

## r81

Condition Clear → coil reset S3.

## r82

Condition Clear → coil reset S4.

## r83

Condition Clear → coil reset S5.

## r84

Condition Clear → coil reset S6.

## r85

Condition Clear → coil reset S7.

## r86

Condition Clear → coil reset S8.

## r87

Condition Clear → coil reset S9.

## r88

Condition Clear → coil reset S10.

## r89

Condition Clear → coil set Idle.

## r90

Condition (S4 AND Permit) → coil set GripHeld.

## r91

Condition (Go7 AND Permit) → coil reset GripHeld.

## r92

Condition Clear → coil reset GripHeld.

## r93

EN = S2; AxXTargetPos := XPickClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r94

EN = S6; AxXTargetPos := XPlaceClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r95

EN = S10; AxXTargetPos := XHomeClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r96

EN = S1; AxZTargetPos := ZSafeClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r97

EN = S3; AxZTargetPos := ZPickClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r98

EN = S5; AxZTargetPos := ZSafeClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r99

EN = S7; AxZTargetPos := ZPlaceClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r100

EN = S9; AxZTargetPos := ZSafeClamp. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r101

Condition ((LimitXPosOK AND (AxXTargetPos > AxXActPos)) OR (LimitXNegOK AND (AxXTargetPos < AxXActPos)) OR (AxXTargetPos = AxXActPos)) → coil normal XDirectionOK.

## r102

Condition ((LimitZPosOK AND (AxZTargetPos > AxZActPos)) OR (LimitZNegOK AND (AxZTargetPos < AxZActPos)) OR (AxZTargetPos = AxZActPos)) → coil normal ZDirectionOK.

## r103

Condition (FinalPermit AND NOT Gap AND NOT Transition AND (S2 OR S6 OR S10) AND XSafe AND XDirectionOK AND NOT AxZMoveAbsExec) → coil normal AxXMoveAbsExec.

## r104

Condition (FinalPermit AND NOT Gap AND NOT Transition AND (S1 OR S3 OR S5 OR S7 OR S9) AND AxXStandstill AND ZDirectionOK AND NOT AxXMoveAbsExec) → coil normal AxZMoveAbsExec.

## r105

Condition (Enable AND StopOK AND NOT AxXError) → coil normal AxXEnable.

## r106

Condition (Enable AND StopOK AND NOT AxZError) → coil normal AxZEnable.

## r107

Condition ((Fault OR Alarm) AND NOT AxXStandstill) → coil normal AxXStopExec.

## r108

Condition ((Fault OR Alarm) AND NOT AxZStandstill) → coil normal AxZStopExec.

## r109

Condition (GripHeld OR (S4 AND Permit)) → coil normal GripCmd.

## r110

Condition (S1 OR S2 OR S3 OR S4 OR S5 OR S6 OR S7 OR S8 OR S9 OR S10) → coil normal Running.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

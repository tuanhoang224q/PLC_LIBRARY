# Siemens LAD mapping — axis move absolute handshake



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Gap AND NOT Active AND NOT AxDone AND NOT AxAborted AND NOT AxError) → coil reset Gap.

## r2

Condition (MoveCmd AND NOT PrevCmd) → coil normal StartEdge.

## r3

Condition MoveCmd → coil normal PrevCmd.

## r4

Condition (Enable AND StopOK AND AxPowered AND NOT AxError AND NOT Alarm) → coil normal Permit.

## r5

Condition (AxError OR AxAborted) → coil normal Failed.

## r6

Condition (AxDone OR Failed) → coil normal Finished.

## r7

Condition (Ack AND NOT MoveCmd AND AxStandstill AND NOT Active AND NOT AxError) → coil reset Alarm.

## r8

Condition (Ack AND NOT MoveCmd AND NOT Active) → coil reset RejectFault.

## r9

Condition (Enable AND StopOK AND NOT AxError AND NOT Alarm) → coil normal AxEnable.

## r10

Condition (Enable AND NOT Enable) → coil normal AxResetExec.

## r11

Condition (Enable AND NOT Enable) → coil normal AxMoveRelExec.

## r12

Condition (Enable AND NOT Enable) → coil normal AxVelExec.

## r13

Condition (Enable AND NOT Enable) → coil normal AxStopExec.

## r14

Condition (Enable AND NOT Enable) → coil normal AxHaltExec.

## r15

Condition (Enable AND NOT Enable) → coil normal AxJogFwd.

## r16

Condition (Enable AND NOT Enable) → coil normal AxJogRev.

## r17

EN = NOT Enable; AxDistance := DINT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = Enable; AxVelocity := DINT#1000. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

Condition ((Idx >= INT#1) AND (Idx <= INT#4)) → coil normal IdxValid.

## r20

EN = (Idx = INT#1); Candidate := Preset1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = (Idx = INT#2); Candidate := Preset2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = (Idx = INT#3); Candidate := Preset3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r23

EN = (Idx = INT#4); Candidate := Preset4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r24

Condition ((SoftMin <= SoftMax) AND (Candidate >= SoftMin) AND (Candidate <= SoftMax)) → coil normal RangeValid.

## r25

Condition (((Candidate >= AxActPos) AND LimitPosOK) OR ((Candidate <= AxActPos) AND LimitNegOK)) → coil normal DirectionOK.

## r26

Condition (((Selected >= AxActPos) AND LimitPosOK) OR ((Selected <= AxActPos) AND LimitNegOK)) → coil normal TravelOK.

## r27

Condition (Permit AND AxHomed AND AxStandstill AND NOT AxBusy AND NOT Gap AND NOT Active AND IdxValid AND RangeValid AND DirectionOK) → coil normal MoveReady.

## r28

Condition (StartEdge AND (NOT IdxValid OR NOT RangeValid OR NOT AxHomed OR NOT DirectionOK)) → coil set RejectFault.

## r29

Condition StartEdge → coil reset InPosition.

## r30

Condition (NOT Permit OR NOT AxHomed OR Failed) → coil reset InPosition.

## r31

Condition (StartEdge AND MoveReady) → coil set Active.

## r32

EN = (StartEdge AND MoveReady); Selected := Candidate. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r33

EN = (StartEdge AND MoveReady); AxTargetPos := Selected. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r34

TON instance Watchdog: IN=(Active AND NOT Finished AND Permit); PT=T#20000ms. Read Q in a subsequent network.

## r35

Condition (Active AND (Watchdog.Q OR Failed)) → coil set Alarm.

## r36

Condition (Active AND AxDone AND Permit AND AxHomed) → coil set InPosition.

## r37

Condition (Finished OR Watchdog.Q OR NOT Permit OR NOT AxHomed OR NOT TravelOK) → coil reset Active.

## r38

Condition (Finished OR Watchdog.Q OR NOT Permit OR NOT AxHomed) → coil set Gap.

## r39

Condition (Active AND Permit AND AxHomed AND NOT Finished AND NOT Watchdog.Q AND TravelOK) → coil normal AxMoveAbsExec.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

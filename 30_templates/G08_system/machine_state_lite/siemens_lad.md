# Siemens LAD mapping — Simplified PackML-style operating state machine for a training rig



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Start AND NOT PrevStart) → coil normal StartRise.

## r2

Condition (Stop AND NOT PrevStop) → coil normal StopRise.

## r3

Condition (Reset AND NOT PrevReset) → coil normal ResetRise.

## r4

Condition (Hold AND NOT PrevHold) → coil normal HoldRise.

## r5

Condition (Unhold AND NOT PrevUnhold) → coil normal UnholdRise.

## r6

Condition (Abort AND NOT PrevAbort) → coil normal AbortRise.

## r7

Condition (Clear AND NOT PrevClear) → coil normal ClearRise.

## r8

Condition (NOT Idle AND NOT Starting AND NOT Execute AND NOT Stopping AND NOT Aborted AND NOT Held) → coil normal WasStopped.

## r9

TON instance StartingWatch: IN=(Starting AND StopOK); PT=T#3000ms. Read Q in a subsequent network.

## r10

TON instance StoppingWatch: IN=(Stopping AND StopOK); PT=T#4000ms. Read Q in a subsequent network.

## r11

Condition StartingWatch.Q → coil normal StartTimeout.

## r12

Condition StoppingWatch.Q → coil normal StopTimeout.

## r13

Condition (NOT StopOK OR AbortRise OR StartTimeout OR StopTimeout) → coil normal ToAborted.

## r14

Condition (NOT ToAborted AND ((Stopping AND StopDone) OR (Aborted AND ClearRise AND StopOK AND NOT Abort))) → coil normal ToStopped.

## r15

Condition (WasStopped AND ResetRise AND StopOK AND NOT ToAborted) → coil normal ToIdle.

## r16

Condition (Idle AND StartRise AND NOT ToAborted) → coil normal ToStarting.

## r17

Condition ((Starting OR Execute OR Held) AND StopRise AND NOT ToAborted) → coil normal ToStopping.

## r18

Condition (Execute AND HoldRise AND NOT StopRise AND NOT ToAborted) → coil normal ToHeld.

## r19

Condition (NOT ToAborted AND NOT StopRise AND ((Starting AND StartReady) OR (Held AND UnholdRise))) → coil normal ToExecute.

## r20

Condition (StartTimeout OR StopTimeout) → coil set Alarm.

## r21

Condition (Aborted AND ToStopped) → coil reset Alarm.

## r22

Condition (ToStarting OR ToAborted) → coil reset Idle.

## r23

Condition ToIdle → coil set Idle.

## r24

Condition (ToExecute OR ToStopping OR ToAborted) → coil reset Starting.

## r25

Condition ToStarting → coil set Starting.

## r26

Condition (ToStopping OR ToHeld OR ToAborted) → coil reset Execute.

## r27

Condition ToExecute → coil set Execute.

## r28

Condition (ToStopped OR ToAborted) → coil reset Stopping.

## r29

Condition ToStopping → coil set Stopping.

## r30

Condition (ToExecute OR ToStopping OR ToAborted) → coil reset Held.

## r31

Condition ToHeld → coil set Held.

## r32

Condition ToStopped → coil reset Aborted.

## r33

Condition ToAborted → coil set Aborted.

## r34

Condition (NOT Idle AND NOT Starting AND NOT Execute AND NOT Stopping AND NOT Aborted AND NOT Held) → coil normal Stopped.

## r35

Condition (Execute AND StopOK AND NOT Alarm) → coil normal RunEnable.

## r36

EN = Stopped; StateCode := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r37

EN = Idle; StateCode := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r38

EN = Starting; StateCode := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r39

EN = Execute; StateCode := INT#3. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r40

EN = Stopping; StateCode := INT#4. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r41

EN = Aborted; StateCode := INT#5. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r42

EN = Held; StateCode := INT#6. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r43

Condition Start → coil normal PrevStart.

## r44

Condition Stop → coil normal PrevStop.

## r45

Condition Reset → coil normal PrevReset.

## r46

Condition Hold → coil normal PrevHold.

## r47

Condition Unhold → coil normal PrevUnhold.

## r48

Condition Abort → coil normal PrevAbort.

## r49

Condition Clear → coil normal PrevClear.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

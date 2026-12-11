# Siemens LAD mapping — slave command handshake



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (Enable AND (CmdSeq <> PrevSeq)) → coil normal NewCommand.

## r2

Condition (Enable AND (Heartbeat <> PrevHeartbeat)) → coil normal NewHeartbeat.

## r3

Condition (NewCommand OR NewHeartbeat) → coil normal Activity.

## r4

TON instance Watchdog: IN=(Enable AND NOT Activity); PT=T#3000ms. Read Q in a subsequent network.

## r5

Condition (Enable AND Watchdog.Q) → coil normal MasterLost.

## r6

Condition (NewCommand AND (CmdCode = INT#1)) → coil normal IsStart.

## r7

Condition (NewCommand AND (CmdCode = INT#2)) → coil normal IsStop.

## r8

Condition (NewCommand AND (CmdCode = INT#3)) → coil normal IsReset.

## r9

Condition (IsStart OR IsStop OR IsReset) → coil normal ValidCode.

## r10

Condition (IsStart AND NOT Fault AND LocalStopOK) → coil normal StartAllowed.

## r11

Condition (IsStart AND (Fault OR NOT LocalStopOK)) → coil normal Blocked.

## r12

Condition (NewCommand AND NOT ValidCode) → coil normal Invalid.

## r13

Condition StartAllowed → coil set Running.

## r14

Condition IsStop → coil reset Running.

## r15

Condition (MasterLost AND StopOnLoss) → coil reset Running.

## r16

Condition IsReset → coil normal ResetFaultPulse.

## r17

EN = NewCommand; AckSeq := CmdSeq. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r18

EN = NewCommand; CmdResult := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r19

EN = Invalid; CmdResult := INT#1. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r20

EN = Blocked; CmdResult := INT#2. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r21

EN = NewCommand; PrevSeq := CmdSeq. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r22

EN = NewHeartbeat; PrevHeartbeat := Heartbeat. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

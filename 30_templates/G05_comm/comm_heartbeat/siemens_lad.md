# Siemens LAD mapping — Modbus heartbeat with peer monitoring



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance TickTimer: IN=(Enable AND NOT TickReset); PT=T#1000ms. Read Q in a subsequent network.

## r2

Condition TickTimer.Q → coil normal TickReset.

## r3

Condition (Enable AND TickTimer.Q AND NOT DrvBusy) → coil normal DrvReq.

## r4

EN = (Enable AND TickTimer.Q AND (TxHeartbeat < INT#1000)); TxHeartbeat := LINT_TO_INT((INT_TO_LINT(TxHeartbeat) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r5

EN = (Enable AND TickTimer.Q AND (TxHeartbeat >= INT#1000)); TxHeartbeat := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r6

Condition (Enable AND DrvDone AND (NOT PeerValid OR (PeerHb <> LastPeer))) → coil normal PeerChanged.

## r7

EN = (Enable AND DrvDone); LastPeer := PeerHb. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r8

Condition (Enable AND DrvDone) → coil set PeerValid.

## r9

Condition NOT Enable → coil reset PeerValid.

## r10

TON instance WatchTimer: IN=(Enable AND PeerValid AND NOT PeerChanged); PT=T#3000ms. Read Q in a subsequent network.

## r11

Condition (Enable AND WatchTimer.Q) → coil normal LinkLost.

## r12

Condition LinkLost → coil normal SafeStateReq.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

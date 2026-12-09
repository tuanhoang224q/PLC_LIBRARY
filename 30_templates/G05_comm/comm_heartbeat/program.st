(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM comm_heartbeat
VAR
    Enable : BOOL := FALSE;
    DrvBusy : BOOL := FALSE;
    DrvDone : BOOL := FALSE;
    DrvError : BOOL := FALSE;
    DrvReq : BOOL := FALSE;
    LinkLost : BOOL := FALSE;
    SafeStateReq : BOOL := FALSE;
    TickReset : BOOL := FALSE;
    PeerChanged : BOOL := FALSE;
    PeerValid : BOOL := FALSE;
    PeerHb : INT := INT#0;
    TxHeartbeat : INT := INT#0;
    LastPeer : INT := INT#0;
    TickTimer : TON;
    WatchTimer : TON;
END_VAR
TickTimer(IN := (Enable AND NOT TickReset), PT := T#1000ms);
TickReset := TickTimer.Q;
DrvReq := (Enable AND TickTimer.Q AND NOT DrvBusy);
IF (Enable AND TickTimer.Q AND (TxHeartbeat < INT#1000)) THEN TxHeartbeat := LINT_TO_INT((INT_TO_LINT(TxHeartbeat) + INT_TO_LINT(INT#1))); END_IF;
IF (Enable AND TickTimer.Q AND (TxHeartbeat >= INT#1000)) THEN TxHeartbeat := INT#0; END_IF;
PeerChanged := (Enable AND DrvDone AND (NOT PeerValid OR (PeerHb <> LastPeer)));
IF (Enable AND DrvDone) THEN LastPeer := PeerHb; END_IF;
IF (Enable AND DrvDone) THEN PeerValid := TRUE; END_IF;
IF NOT Enable THEN PeerValid := FALSE; END_IF;
WatchTimer(IN := (Enable AND PeerValid AND NOT PeerChanged), PT := T#3000ms);
LinkLost := (Enable AND WatchTimer.Q);
SafeStateReq := LinkLost;
END_PROGRAM

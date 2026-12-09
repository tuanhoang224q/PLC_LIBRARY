(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM slave_command_handshake
VAR
    Enable : BOOL := FALSE;
    LocalStopOK : BOOL := FALSE;
    Fault : BOOL := FALSE;
    StopOnLoss : BOOL := FALSE;
    CmdCode : INT := INT#0;
    CmdSeq : INT := INT#0;
    Heartbeat : INT := INT#0;
    Running : BOOL := FALSE;
    MasterLost : BOOL := FALSE;
    ResetFaultPulse : BOOL := FALSE;
    AckSeq : INT := INT#0;
    CmdResult : INT := INT#0;
    PrevSeq : INT := INT#0;
    PrevHeartbeat : INT := INT#0;
    NewCommand : BOOL := FALSE;
    NewHeartbeat : BOOL := FALSE;
    Activity : BOOL := FALSE;
    IsStart : BOOL := FALSE;
    IsStop : BOOL := FALSE;
    IsReset : BOOL := FALSE;
    ValidCode : BOOL := FALSE;
    StartAllowed : BOOL := FALSE;
    Blocked : BOOL := FALSE;
    Invalid : BOOL := FALSE;
    Watchdog : TON;
END_VAR
NewCommand := (Enable AND (CmdSeq <> PrevSeq));
NewHeartbeat := (Enable AND (Heartbeat <> PrevHeartbeat));
Activity := (NewCommand OR NewHeartbeat);
Watchdog(IN := (Enable AND NOT Activity), PT := T#3000ms);
MasterLost := (Enable AND Watchdog.Q);
IsStart := (NewCommand AND (CmdCode = INT#1));
IsStop := (NewCommand AND (CmdCode = INT#2));
IsReset := (NewCommand AND (CmdCode = INT#3));
ValidCode := (IsStart OR IsStop OR IsReset);
StartAllowed := (IsStart AND NOT Fault AND LocalStopOK);
Blocked := (IsStart AND (Fault OR NOT LocalStopOK));
Invalid := (NewCommand AND NOT ValidCode);
IF StartAllowed THEN Running := TRUE; END_IF;
IF IsStop THEN Running := FALSE; END_IF;
IF (MasterLost AND StopOnLoss) THEN Running := FALSE; END_IF;
ResetFaultPulse := IsReset;
IF NewCommand THEN AckSeq := CmdSeq; END_IF;
IF NewCommand THEN CmdResult := INT#0; END_IF;
IF Invalid THEN CmdResult := INT#1; END_IF;
IF Blocked THEN CmdResult := INT#2; END_IF;
IF NewCommand THEN PrevSeq := CmdSeq; END_IF;
IF NewHeartbeat THEN PrevHeartbeat := Heartbeat; END_IF;
END_PROGRAM

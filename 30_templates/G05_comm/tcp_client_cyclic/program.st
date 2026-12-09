(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM tcp_client_cyclic
VAR
    Enable : BOOL := FALSE;
    Connected : BOOL := FALSE;
    DrvBusy : BOOL := FALSE;
    DrvDone : BOOL := FALSE;
    DrvError : BOOL := FALSE;
    ConnReq : BOOL := FALSE;
    DisconnectReq : BOOL := FALSE;
    DrvReq : BOOL := FALSE;
    LinkFault : BOOL := FALSE;
    CycleReset : BOOL := FALSE;
    DonePrev : BOOL := FALSE;
    ErrorPrev : BOOL := FALSE;
    DoneRise : BOOL := FALSE;
    ErrorRise : BOOL := FALSE;
    DrvData : INT := INT#0;
    DrvErrCode : INT := INT#0;
    AppData : INT := INT#0;
    LastError : INT := INT#0;
    ErrorStreak : INT := INT#0;
    CycleTimer : TON;
END_VAR
ConnReq := Enable;
DisconnectReq := NOT Enable;
CycleTimer(IN := (Enable AND Connected AND NOT CycleReset), PT := T#500ms);
CycleReset := CycleTimer.Q;
DrvReq := (Enable AND Connected AND NOT DrvBusy AND CycleTimer.Q);
DoneRise := (DrvDone AND NOT DonePrev);
ErrorRise := (DrvError AND NOT ErrorPrev);
DonePrev := DrvDone;
ErrorPrev := DrvError;
IF (Enable AND DoneRise) THEN AppData := DrvData; END_IF;
IF (Enable AND ErrorRise AND (ErrorStreak < INT#3)) THEN ErrorStreak := LINT_TO_INT((INT_TO_LINT(ErrorStreak) + INT_TO_LINT(INT#1))); END_IF;
IF (Enable AND ErrorRise) THEN LastError := DrvErrCode; END_IF;
IF (Enable AND DoneRise) THEN ErrorStreak := INT#0; END_IF;
IF NOT Enable THEN ErrorStreak := INT#0; END_IF;
LinkFault := (Enable AND (ErrorStreak >= INT#3));
END_PROGRAM

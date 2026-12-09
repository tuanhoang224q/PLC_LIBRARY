(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM rtu_master_poll_cycle
VAR
    Enable : BOOL := FALSE;
    DrvBusy : BOOL := FALSE;
    DrvDone : BOOL := FALSE;
    DrvError : BOOL := FALSE;
    DrvErrCode : INT := INT#0;
    ReadWord1 : INT := INT#0;
    ReadWord2 : INT := INT#0;
    Setpoint : INT := INT#0;
    DrvReq : BOOL := FALSE;
    DataValid_1 : BOOL := FALSE;
    DataValid_2 : BOOL := FALSE;
    DataValid_3 : BOOL := FALSE;
    ReqIndex : INT := INT#0;
    WriteWord : INT := INT#0;
    NextIndex : INT := INT#0;
    Active : BOOL := FALSE;
    Gap : BOOL := FALSE;
    Complete : BOOL := FALSE;
    Good : BOOL := FALSE;
    Bad : BOOL := FALSE;
    GapReady : BOOL := FALSE;
    GapTimer : TON;
END_VAR
Good := (Enable AND Active AND DrvDone AND NOT DrvError);
Bad := (Enable AND Active AND DrvError);
Complete := (Good OR Bad);
IF (Good AND (ReqIndex = INT#1)) THEN DataValid_1 := TRUE; END_IF;
IF (Bad AND (ReqIndex = INT#1)) THEN DataValid_1 := FALSE; END_IF;
IF NOT Enable THEN DataValid_1 := FALSE; END_IF;
IF (Good AND (ReqIndex = INT#2)) THEN DataValid_2 := TRUE; END_IF;
IF (Bad AND (ReqIndex = INT#2)) THEN DataValid_2 := FALSE; END_IF;
IF NOT Enable THEN DataValid_2 := FALSE; END_IF;
IF (Good AND (ReqIndex = INT#3)) THEN DataValid_3 := TRUE; END_IF;
IF (Bad AND (ReqIndex = INT#3)) THEN DataValid_3 := FALSE; END_IF;
IF NOT Enable THEN DataValid_3 := FALSE; END_IF;
IF (ReqIndex = INT#1) THEN NextIndex := INT#2; END_IF;
IF (ReqIndex = INT#2) THEN NextIndex := INT#3; END_IF;
IF (ReqIndex = INT#3) THEN NextIndex := INT#1; END_IF;
IF Complete THEN ReqIndex := NextIndex; END_IF;
IF Complete THEN Active := FALSE; END_IF;
GapTimer(IN := (Enable AND Gap), PT := T#200ms);
GapReady := GapTimer.Q;
IF GapReady THEN Gap := FALSE; END_IF;
IF Complete THEN Gap := TRUE; END_IF;
IF (Enable AND (ReqIndex < INT#1)) THEN ReqIndex := INT#1; END_IF;
IF (Enable AND NOT Active AND NOT Gap AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError) THEN Active := TRUE; END_IF;
IF NOT Enable THEN ReqIndex := INT#1; END_IF;
IF NOT Enable THEN Active := FALSE; END_IF;
IF NOT Enable THEN Gap := FALSE; END_IF;
IF (Enable AND (ReqIndex = INT#3)) THEN WriteWord := Setpoint; END_IF;
DrvReq := (Enable AND Active);
END_PROGRAM

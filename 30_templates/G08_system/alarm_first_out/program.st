(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM alarm_first_out
VAR
    Src1 : BOOL := FALSE;
    Src2 : BOOL := FALSE;
    Src3 : BOOL := FALSE;
    Src4 : BOOL := FALSE;
    Reset : BOOL := FALSE;
    StartBtn : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Active1 : BOOL := FALSE;
    Active2 : BOOL := FALSE;
    Active3 : BOOL := FALSE;
    Active4 : BOOL := FALSE;
    FirstOut1 : BOOL := FALSE;
    FirstOut2 : BOOL := FALSE;
    FirstOut3 : BOOL := FALSE;
    FirstOut4 : BOOL := FALSE;
    TripOK : BOOL := FALSE;
    MachineRun : BOOL := FALSE;
    FirstOutCode : INT := INT#0;
    ResetPulse : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    PrevReset : BOOL := FALSE;
    PrevStart : BOOL := FALSE;
    AllClear : BOOL := FALSE;
    AnyTrip : BOOL := FALSE;
END_VAR
ResetPulse := (Reset AND NOT PrevReset);
StartPulse := (StartBtn AND NOT PrevStart);
AllClear := (NOT Src1 AND NOT Src2 AND NOT Src3 AND NOT Src4);
IF (ResetPulse AND AllClear) THEN Active1 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN FirstOut1 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN Active2 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN FirstOut2 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN Active3 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN FirstOut3 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN Active4 := FALSE; END_IF;
IF (ResetPulse AND AllClear) THEN FirstOut4 := FALSE; END_IF;
IF (Src1 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) THEN FirstOut1 := TRUE; END_IF;
IF Src1 THEN Active1 := TRUE; END_IF;
IF (Src2 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) THEN FirstOut2 := TRUE; END_IF;
IF Src2 THEN Active2 := TRUE; END_IF;
IF (Src3 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) THEN FirstOut3 := TRUE; END_IF;
IF Src3 THEN Active3 := TRUE; END_IF;
IF (Src4 AND NOT FirstOut1 AND NOT FirstOut2 AND NOT FirstOut3 AND NOT FirstOut4) THEN FirstOut4 := TRUE; END_IF;
IF Src4 THEN Active4 := TRUE; END_IF;
AnyTrip := (Active1 OR Active2 OR Active3 OR Active4);
TripOK := (NOT Active1 AND NOT Active2 AND NOT Active3 AND NOT Active4);
MachineRun := ((MachineRun OR StartPulse) AND StopOK AND TripOK);
IF (StopOK OR NOT StopOK) THEN FirstOutCode := INT#0; END_IF;
IF FirstOut1 THEN FirstOutCode := INT#1; END_IF;
IF FirstOut2 THEN FirstOutCode := INT#2; END_IF;
IF FirstOut3 THEN FirstOutCode := INT#3; END_IF;
IF FirstOut4 THEN FirstOutCode := INT#4; END_IF;
PrevReset := Reset;
PrevStart := StartBtn;
END_PROGRAM

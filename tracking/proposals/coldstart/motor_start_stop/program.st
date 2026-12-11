(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM motor_start_stop
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    KM : BOOL := FALSE;
    RunLamp : BOOL := FALSE;
    TripLamp : BOOL := FALSE;
    StartReleasedPrev : BOOL := FALSE;
END_VAR
KM := (StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM));
StartReleasedPrev := NOT StartPB;
RunLamp := KM;
TripLamp := NOT OverloadOK;
END_PROGRAM

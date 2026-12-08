(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM jog_run
VAR
    JogPB : BOOL := FALSE;
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    KM : BOOL := FALSE;
    RunLatch : BOOL := FALSE;
END_VAR
RunLatch := (StopOK AND OverloadOK AND NOT JogPB AND (StartPB OR RunLatch));
KM := (StopOK AND OverloadOK AND (RunLatch OR JogPB));
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM star_delta
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    KM_Main : BOOL := FALSE;
    KM_Star : BOOL := FALSE;
    KM_Delta : BOOL := FALSE;
    Run : BOOL := FALSE;
    StarTimer : TON;
    GapTimer : TON;
END_VAR
Run := (StopOK AND OverloadOK AND (StartPB OR Run));
StarTimer(IN := Run, PT := T#5000ms);
GapTimer(IN := StarTimer.Q, PT := T#200ms);
KM_Star := (Run AND NOT StarTimer.Q AND NOT KM_Delta);
KM_Delta := (Run AND GapTimer.Q AND NOT KM_Star);
KM_Main := Run;
END_PROGRAM

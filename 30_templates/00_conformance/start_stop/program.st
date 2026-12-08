(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM start_stop
VAR
    Start : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Fault : BOOL := FALSE;
    Run : BOOL := FALSE;
END_VAR
Run := (StopOK AND NOT Fault AND (Start OR Run));
END_PROGRAM

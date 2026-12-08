(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM latch_set_reset
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    FaultOK : BOOL := FALSE;
    Pump : BOOL := FALSE;
END_VAR
IF StartPB THEN Pump := TRUE; END_IF;
IF (NOT StopOK OR NOT FaultOK) THEN Pump := FALSE; END_IF;
END_PROGRAM

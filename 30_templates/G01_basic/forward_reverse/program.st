(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM forward_reverse
VAR
    FwdPB : BOOL := FALSE;
    RevPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    KM_Fwd : BOOL := FALSE;
    KM_Rev : BOOL := FALSE;
    IdleTimer : TON;
END_VAR
IdleTimer(IN := (NOT KM_Fwd AND NOT KM_Rev), PT := T#1000ms);
KM_Fwd := (StopOK AND OverloadOK AND NOT KM_Rev AND ((FwdPB AND NOT RevPB AND IdleTimer.Q) OR KM_Fwd));
KM_Rev := (StopOK AND OverloadOK AND NOT KM_Fwd AND ((RevPB AND NOT FwdPB AND IdleTimer.Q) OR KM_Rev));
END_PROGRAM

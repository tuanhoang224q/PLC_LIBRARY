(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM sequential_stop
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Overload1OK : BOOL := FALSE;
    Overload2OK : BOOL := FALSE;
    Overload3OK : BOOL := FALSE;
    StopReqPB : BOOL := FALSE;
    Motor3 : BOOL := FALSE;
    Motor2 : BOOL := FALSE;
    Motor1 : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    StartPrev : BOOL := FALSE;
    Initialized : BOOL := FALSE;
    Healthy : BOOL := FALSE;
    Drain : BOOL := FALSE;
    Run : BOOL := FALSE;
    Stop2Timer : TON;
    Stop3Timer : TON;
    Start2Timer : TON;
    Start1Timer : TON;
END_VAR
StartPulse := (StartPB AND NOT StartPrev AND Initialized);
StartPrev := StartPB;
Initialized := (StartPB OR NOT StartPB);
Healthy := (StopOK AND Overload1OK AND Overload2OK AND Overload3OK);
Drain := (Healthy AND Motor3 AND (StopReqPB OR Drain));
Run := (Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3)));
Stop2Timer(IN := Drain, PT := T#5000ms);
Stop3Timer(IN := (Drain AND Stop2Timer.Q), PT := T#5000ms);
Motor3 := (Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q)));
Start2Timer(IN := (Run AND Motor3), PT := T#5000ms);
Motor2 := (Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q)));
Start1Timer(IN := (Run AND Motor2), PT := T#5000ms);
Motor1 := (Run AND Motor2 AND Start1Timer.Q);
END_PROGRAM

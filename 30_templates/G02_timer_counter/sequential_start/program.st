(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM sequential_start
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Overload1OK : BOOL := FALSE;
    Overload2OK : BOOL := FALSE;
    Overload3OK : BOOL := FALSE;
    Motor3 : BOOL := FALSE;
    Motor2 : BOOL := FALSE;
    Motor1 : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    StartPrev : BOOL := FALSE;
    Arm2 : BOOL := FALSE;
    Arm1 : BOOL := FALSE;
    Start2Timer : TON;
    Start1Timer : TON;
END_VAR
StartPulse := (StartPB AND NOT StartPrev);
StartPrev := StartPB;
Motor3 := (StopOK AND Overload3OK AND (StartPulse OR Motor3));
Arm2 := (Motor3 AND Overload2OK AND (StartPulse OR Arm2));
Start2Timer(IN := (Motor3 AND Arm2), PT := T#5000ms);
Motor2 := (Motor3 AND Arm2 AND Start2Timer.Q);
Arm1 := (Motor3 AND Overload2OK AND Overload1OK AND (StartPulse OR Arm1));
Start1Timer(IN := (Motor2 AND Arm1), PT := T#5000ms);
Motor1 := (Motor2 AND Arm1 AND Start1Timer.Q);
END_PROGRAM

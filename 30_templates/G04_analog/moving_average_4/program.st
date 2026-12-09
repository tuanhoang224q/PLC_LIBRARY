(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM moving_average_4
VAR
    Enable : BOOL := FALSE;
    Reset : BOOL := FALSE;
    SignalValid : BOOL := FALSE;
    X : REAL := REAL#0.0;
    Avg : REAL := REAL#0.0;
    Ready : BOOL := FALSE;
    S0 : REAL := REAL#0.0;
    S1 : REAL := REAL#0.0;
    S2 : REAL := REAL#0.0;
    S3 : REAL := REAL#0.0;
    Pair01 : REAL := REAL#0.0;
    Pair23 : REAL := REAL#0.0;
    Sum4 : REAL := REAL#0.0;
    TimerDone : BOOL := FALSE;
    SamplePulse : BOOL := FALSE;
    SampleTimer : TON;
    SampleCount : CTU;
END_VAR
SampleTimer(IN := (Enable AND SignalValid AND NOT Reset AND NOT TimerDone), PT := T#100ms);
TimerDone := SampleTimer.Q;
SamplePulse := (Enable AND SignalValid AND NOT Reset AND SampleTimer.Q);
SampleCount(CU := SamplePulse, RESET := Reset, PV := WORD#4);
IF SamplePulse THEN S3 := S2; END_IF;
IF SamplePulse THEN S2 := S1; END_IF;
IF SamplePulse THEN S1 := S0; END_IF;
IF SamplePulse THEN S0 := X; END_IF;
IF Reset THEN S0 := REAL#0.0; END_IF;
IF Reset THEN S1 := REAL#0.0; END_IF;
IF Reset THEN S2 := REAL#0.0; END_IF;
IF Reset THEN S3 := REAL#0.0; END_IF;
IF SamplePulse THEN Pair01 := (S0 + S1); END_IF;
IF SamplePulse THEN Pair23 := (S2 + S3); END_IF;
IF SamplePulse THEN Sum4 := (Pair01 + Pair23); END_IF;
IF SamplePulse THEN Avg := (Sum4 / REAL#4.0); END_IF;
IF Reset THEN Avg := REAL#0.0; END_IF;
Ready := SampleCount.Q;
END_PROGRAM

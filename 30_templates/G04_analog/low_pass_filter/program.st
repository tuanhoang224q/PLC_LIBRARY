(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM low_pass_filter
VAR
    Enable : BOOL := FALSE;
    Reset : BOOL := FALSE;
    SignalValid : BOOL := FALSE;
    X : REAL := REAL#0.0;
    AlphaRequest : REAL := REAL#0.5;
    Y : REAL := REAL#0.0;
    Alpha : REAL := REAL#0.5;
    Delta : REAL := REAL#0.0;
    WeightedDelta : REAL := REAL#0.0;
    Initialized : BOOL := FALSE;
    InitNow : BOOL := FALSE;
    TimerDone : BOOL := FALSE;
    SamplePulse : BOOL := FALSE;
    SampleTimer : TON;
END_VAR
SampleTimer(IN := (Enable AND SignalValid AND NOT Reset AND NOT TimerDone), PT := T#100ms);
TimerDone := SampleTimer.Q;
SamplePulse := (Enable AND SignalValid AND NOT Reset AND SampleTimer.Q);
InitNow := (Reset OR NOT Initialized);
IF (InitNow AND SignalValid) THEN Y := X; END_IF;
IF Enable THEN Alpha := AlphaRequest; END_IF;
IF (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)) THEN Delta := (X - Y); END_IF;
IF (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)) THEN WeightedDelta := (Alpha * Delta); END_IF;
IF (SamplePulse AND NOT InitNow AND (Alpha > REAL#0.0) AND (Alpha <= REAL#1.0)) THEN Y := (Y + WeightedDelta); END_IF;
IF (InitNow AND SignalValid) THEN Initialized := TRUE; END_IF;
END_PROGRAM

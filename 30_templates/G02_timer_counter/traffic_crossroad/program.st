(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM traffic_crossroad
VAR
    Run : BOOL := FALSE;
    AGreen : BOOL := FALSE;
    AYellow : BOOL := FALSE;
    ARed : BOOL := FALSE;
    BGreen : BOOL := FALSE;
    BYellow : BOOL := FALSE;
    BRed : BOOL := FALSE;
    CycleDone : BOOL := FALSE;
    AGreenTimer : TON;
    AYellowTimer : TON;
    ClearABTimer : TON;
    BGreenTimer : TON;
    BYellowTimer : TON;
    ClearBATimer : TON;
END_VAR
AGreenTimer(IN := (Run AND NOT CycleDone), PT := T#10000ms);
AYellowTimer(IN := AGreenTimer.Q, PT := T#3000ms);
ClearABTimer(IN := AYellowTimer.Q, PT := T#1000ms);
BGreenTimer(IN := ClearABTimer.Q, PT := T#10000ms);
BYellowTimer(IN := BGreenTimer.Q, PT := T#3000ms);
ClearBATimer(IN := BYellowTimer.Q, PT := T#1000ms);
CycleDone := ClearBATimer.Q;
AGreen := (Run AND NOT AGreenTimer.Q);
AYellow := (Run AND AGreenTimer.Q AND NOT AYellowTimer.Q);
ARed := (NOT AGreen AND NOT AYellow);
BGreen := (Run AND ClearABTimer.Q AND NOT BGreenTimer.Q AND NOT AGreen AND NOT AYellow);
BYellow := (Run AND BGreenTimer.Q AND NOT BYellowTimer.Q AND NOT AGreen AND NOT AYellow);
BRed := (NOT BGreen AND NOT BYellow);
END_PROGRAM

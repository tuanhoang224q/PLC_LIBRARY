(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM traffic_light
VAR
    Run : BOOL := FALSE;
    Green : BOOL := FALSE;
    Yellow : BOOL := FALSE;
    Red : BOOL := FALSE;
    CycleDone : BOOL := FALSE;
    GreenTimer : TON;
    YellowTimer : TON;
    RedTimer : TON;
END_VAR
GreenTimer(IN := (Run AND NOT CycleDone), PT := T#10000ms);
YellowTimer(IN := GreenTimer.Q, PT := T#3000ms);
RedTimer(IN := YellowTimer.Q, PT := T#10000ms);
CycleDone := RedTimer.Q;
Green := (Run AND NOT GreenTimer.Q);
Yellow := (Run AND GreenTimer.Q AND NOT YellowTimer.Q);
Red := (Run AND NOT Green AND NOT Yellow);
END_PROGRAM

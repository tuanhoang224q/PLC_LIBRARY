(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM blink
VAR
    Enable : BOOL := FALSE;
    Lamp : BOOL := FALSE;
    CycleDone : BOOL := FALSE;
    OffTimer : TON;
    OnTimer : TON;
END_VAR
OffTimer(IN := (Enable AND NOT CycleDone), PT := T#500ms);
OnTimer(IN := OffTimer.Q, PT := T#500ms);
CycleDone := OnTimer.Q;
Lamp := OffTimer.Q;
END_PROGRAM

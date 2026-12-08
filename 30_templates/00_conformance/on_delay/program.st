(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM on_delay
VAR
    Enable : BOOL := FALSE;
    Delay : TON;
    Done : BOOL := FALSE;
END_VAR
Delay(IN := Enable, PT := T#2000ms);
Done := Delay.Q;
END_PROGRAM

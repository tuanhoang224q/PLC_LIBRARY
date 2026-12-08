(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM count_three
VAR
    Pulse : BOOL := FALSE;
    Reset : BOOL := FALSE;
    Count : CTU;
    Reached : BOOL := FALSE;
END_VAR
Count(CU := Pulse, RESET := Reset, PV := WORD#3);
Reached := Count.Q;
END_PROGRAM

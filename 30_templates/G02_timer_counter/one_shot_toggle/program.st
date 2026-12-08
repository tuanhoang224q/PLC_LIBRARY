(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM one_shot_toggle
VAR
    PushPB : BOOL := FALSE;
    Pulse : BOOL := FALSE;
    InPrev : BOOL := FALSE;
    Light : BOOL := FALSE;
END_VAR
Pulse := (PushPB AND NOT InPrev);
InPrev := PushPB;
Light := ((Pulse AND NOT Light) OR (NOT Pulse AND Light));
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM slave_setpoint_status
VAR
    Enable : BOOL := FALSE;
    Remote : BOOL := FALSE;
    Running : BOOL := FALSE;
    Fault : BOOL := FALSE;
    SpRequest : INT := INT#0;
    SpApplied : INT := INT#0;
    StatusWord : INT := INT#0;
    SpReject : BOOL := FALSE;
    InRange : BOOL := FALSE;
    Accept : BOOL := FALSE;
    RejectRange : BOOL := FALSE;
    RejectLocal : BOOL := FALSE;
END_VAR
InRange := ((SpRequest >= INT#0) AND (SpRequest <= INT#1000));
Accept := (Enable AND Remote AND InRange);
RejectRange := (Enable AND Remote AND NOT InRange);
RejectLocal := (Enable AND NOT Remote);
SpReject := (RejectRange OR RejectLocal);
IF Accept THEN SpApplied := SpRequest; END_IF;
IF (Enable OR NOT Enable) THEN StatusWord := INT#0; END_IF;
IF (Enable AND Running) THEN StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#1))); END_IF;
IF (Enable AND Fault) THEN StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#2))); END_IF;
IF (Enable AND Remote) THEN StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#4))); END_IF;
IF (Enable AND SpReject) THEN StatusWord := LINT_TO_INT((INT_TO_LINT(StatusWord) + INT_TO_LINT(INT#8))); END_IF;
END_PROGRAM

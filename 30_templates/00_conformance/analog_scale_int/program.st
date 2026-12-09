(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM analog_scale_int
VAR
    Enable : BOOL := FALSE;
    Raw : INT := INT#0;
    Divisor : INT := INT#1;
    Wide : DINT := DINT#0;
    Scale : DINT := DINT#7;
    Quot : INT := INT#12;
    Guard : INT := INT#1234;
    Sum : INT := INT#0;
    Diff : INT := INT#0;
    Prod : INT := INT#0;
    Clamped : INT := INT#0;
END_VAR
IF Enable THEN Wide := INT_TO_DINT(Raw); END_IF;
IF Enable THEN Scale := LINT_TO_DINT((DINT_TO_LINT(Wide) * DINT_TO_LINT(DINT#100))); END_IF;
IF Enable THEN Scale := LINT_TO_DINT((DINT_TO_LINT(Scale) / DINT_TO_LINT(DINT#4000))); END_IF;
IF (Enable AND (Divisor <> INT#0)) THEN Quot := LINT_TO_INT((INT_TO_LINT(Raw) / INT_TO_LINT(Divisor))); END_IF;
IF Enable THEN Sum := LINT_TO_INT((INT_TO_LINT(Raw) + INT_TO_LINT(INT#1))); END_IF;
IF Enable THEN Diff := LINT_TO_INT((INT_TO_LINT(Raw) - INT_TO_LINT(INT#1))); END_IF;
IF Enable THEN Prod := LINT_TO_INT((INT_TO_LINT(Raw) * INT_TO_LINT(INT#100))); END_IF;
IF Enable THEN Clamped := LIMIT(INT#0, Raw, INT#4000); END_IF;
END_PROGRAM

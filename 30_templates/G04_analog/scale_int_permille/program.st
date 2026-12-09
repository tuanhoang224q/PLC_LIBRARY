(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM scale_int_permille
VAR
    Enable : BOOL := FALSE;
    Raw : INT := INT#0;
    RawMin : INT := INT#0;
    RawMax : INT := INT#3200;
    ConfigFault : BOOL := FALSE;
    RawWide : DINT := DINT#0;
    MinWide : DINT := DINT#0;
    MaxWide : DINT := DINT#3200;
    Delta : DINT := DINT#0;
    Span : DINT := DINT#3200;
    Numerator : DINT := DINT#0;
    Quotient : DINT := DINT#0;
    Permille : DINT := DINT#0;
END_VAR
IF (Enable AND (RawMax <= RawMin)) THEN ConfigFault := TRUE; END_IF;
IF (Enable AND (RawMax > RawMin)) THEN ConfigFault := FALSE; END_IF;
IF Enable THEN RawWide := INT_TO_DINT(Raw); END_IF;
IF Enable THEN MinWide := INT_TO_DINT(RawMin); END_IF;
IF Enable THEN MaxWide := INT_TO_DINT(RawMax); END_IF;
IF Enable THEN Delta := LINT_TO_DINT((DINT_TO_LINT(RawWide) - DINT_TO_LINT(MinWide))); END_IF;
IF Enable THEN Span := LINT_TO_DINT((DINT_TO_LINT(MaxWide) - DINT_TO_LINT(MinWide))); END_IF;
IF (Enable AND NOT ConfigFault AND (Span <> DINT#0)) THEN Numerator := LINT_TO_DINT((DINT_TO_LINT(Delta) * DINT_TO_LINT(DINT#1000))); END_IF;
IF (Enable AND NOT ConfigFault AND (Span <> DINT#0)) THEN Quotient := LINT_TO_DINT((DINT_TO_LINT(Numerator) / DINT_TO_LINT(Span))); END_IF;
IF (Enable AND NOT ConfigFault AND (Span <> DINT#0)) THEN Permille := LIMIT(DINT#0, Quotient, DINT#1000); END_IF;
END_PROGRAM

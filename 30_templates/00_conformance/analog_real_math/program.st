(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM analog_real_math
VAR
    Enable : BOOL := FALSE;
    R : REAL := REAL#0.0;
    I : INT := INT#0;
    D : DINT := DINT#0;
    RI : REAL := REAL#0.0;
    RD : REAL := REAL#0.0;
    TI : INT := INT#0;
    TD : DINT := DINT#0;
    Add : REAL := REAL#0.0;
    Sub : REAL := REAL#0.0;
    Mul : REAL := REAL#0.0;
    Div : REAL := REAL#0.0;
    DSum : DINT := DINT#0;
    DDiff : DINT := DINT#0;
    DLimit : DINT := DINT#0;
    DProd : DINT := DINT#0;
    DQuot : DINT := DINT#0;
END_VAR
IF Enable THEN RI := INT_TO_REAL(I); END_IF;
IF Enable THEN RD := DINT_TO_REAL(D); END_IF;
IF Enable THEN TI := DINT_TO_INT(TRUNC(R)); END_IF;
IF Enable THEN TD := TRUNC(R); END_IF;
IF Enable THEN Add := (R + REAL#2.5); END_IF;
IF Enable THEN Sub := (R - REAL#2.5); END_IF;
IF Enable THEN Mul := (R * REAL#2.5); END_IF;
IF Enable THEN Div := (R / REAL#2.5); END_IF;
IF Enable THEN DSum := LINT_TO_DINT((DINT_TO_LINT(D) + DINT_TO_LINT(DINT#1))); END_IF;
IF Enable THEN DDiff := LINT_TO_DINT((DINT_TO_LINT(D) - DINT_TO_LINT(DINT#1))); END_IF;
IF Enable THEN DProd := LINT_TO_DINT((DINT_TO_LINT(D) * DINT_TO_LINT(DINT#100))); END_IF;
IF Enable THEN DQuot := LINT_TO_DINT((DINT_TO_LINT(D) / DINT_TO_LINT(DINT#-3))); END_IF;
IF Enable THEN DLimit := LIMIT(DINT#-100, D, DINT#100); END_IF;
END_PROGRAM

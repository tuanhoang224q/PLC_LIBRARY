(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM analog_compare_alarm
VAR
    Enable : BOOL := FALSE;
    Level : REAL := REAL#0.0;
    Count : DINT := DINT#0;
    Raw : INT := INT#0;
    GT : BOOL := FALSE;
    GE : BOOL := FALSE;
    LT : BOOL := FALSE;
    LE : BOOL := FALSE;
    EQ : BOOL := FALSE;
    NE : BOOL := FALSE;
    Clamp : REAL := REAL#0.0;
    Timed : TON;
    Done : BOOL := FALSE;
END_VAR
GT := (Enable AND ((Level > REAL#100.0) OR (Count > DINT#100)));
GE := (Enable AND ((Level >= REAL#100.0) OR (Count >= DINT#100)));
LT := (Enable AND ((Level < REAL#100.0) OR (Count < DINT#100)));
LE := (Enable AND ((Level <= REAL#100.0) OR (Count <= DINT#100)));
EQ := (Enable AND (Raw = INT#100));
NE := (Enable AND (Raw <> INT#100));
IF Enable THEN Clamp := Level; END_IF;
IF (Enable AND (Clamp < REAL#0.0)) THEN Clamp := REAL#0.0; END_IF;
IF (Enable AND (Clamp > REAL#100.0)) THEN Clamp := REAL#100.0; END_IF;
Timed(IN := (Level >= REAL#100.0), PT := T#100ms);
Done := Timed.Q;
END_PROGRAM

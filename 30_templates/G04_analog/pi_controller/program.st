(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM pi_controller
VAR
    Enable : BOOL := FALSE;
    Manual : BOOL := FALSE;
    SP : REAL := REAL#0.0;
    PV : REAL := REAL#0.0;
    Kp : REAL := REAL#0.0;
    KiTs : REAL := REAL#0.0;
    ManualOut : REAL := REAL#0.0;
    E : REAL := REAL#0.0;
    P : REAL := REAL#0.0;
    DeltaI : REAL := REAL#0.0;
    I : REAL := REAL#0.0;
    Candidate : REAL := REAL#0.0;
    Out : REAL := REAL#0.0;
    TickTimer : TON;
    Sample : BOOL := FALSE;
END_VAR
TickTimer(IN := (Enable AND NOT Manual AND NOT Sample), PT := T#100ms);
Sample := TickTimer.Q;
IF Enable THEN E := (SP - PV); END_IF;
IF Enable THEN P := (Kp * E); END_IF;
IF (Enable AND Manual) THEN I := (ManualOut - P); END_IF;
IF (Enable AND Manual) THEN Out := ManualOut; END_IF;
IF ((Enable AND Manual) AND (Out < REAL#0.0)) THEN Out := REAL#0.0; END_IF;
IF ((Enable AND Manual) AND (Out > REAL#100.0)) THEN Out := REAL#100.0; END_IF;
IF ((Enable AND NOT Manual) AND Sample) THEN DeltaI := (KiTs * E); END_IF;
IF ((Enable AND NOT Manual) AND Sample) THEN I := (I + DeltaI); END_IF;
IF (((Enable AND NOT Manual) AND Sample) AND (I < REAL#0.0)) THEN I := REAL#0.0; END_IF;
IF (((Enable AND NOT Manual) AND Sample) AND (I > REAL#100.0)) THEN I := REAL#100.0; END_IF;
IF ((Enable AND NOT Manual) AND Sample) THEN Candidate := (P + I); END_IF;
IF ((Enable AND NOT Manual) AND Sample) THEN Out := Candidate; END_IF;
IF (((Enable AND NOT Manual) AND Sample) AND (Out < REAL#0.0)) THEN Out := REAL#0.0; END_IF;
IF (((Enable AND NOT Manual) AND Sample) AND (Out > REAL#100.0)) THEN Out := REAL#100.0; END_IF;
END_PROGRAM

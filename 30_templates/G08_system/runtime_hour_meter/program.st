(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM runtime_hour_meter
VAR
    MotorRunning : BOOL := FALSE;
    ServiceAck : BOOL := FALSE;
    AckAuthorized : BOOL := FALSE;
    RestoreReq : BOOL := FALSE;
    RestoreHours : DINT := DINT#0;
    RestoreSinceService : DINT := DINT#0;
    ServiceInterval : DINT := DINT#0;
    RestoreSeconds : INT := INT#0;
    Hours : DINT := DINT#0;
    HoursSinceService : DINT := DINT#0;
    Seconds : INT := INT#0;
    Minutes : INT := INT#0;
    ServiceDue : BOOL := FALSE;
    ConfigFault : BOOL := FALSE;
    RestoreFault : BOOL := FALSE;
    Initialized : BOOL := FALSE;
    RestoreActive : BOOL := FALSE;
    Tick : BOOL := FALSE;
    Rollover : BOOL := FALSE;
    AckPulse : BOOL := FALSE;
    PrevServiceAck : BOOL := FALSE;
    SecondTimer : TON;
END_VAR
RestoreActive := (RestoreReq AND NOT Initialized);
IF (RestoreActive AND ((RestoreHours < DINT#0) OR (RestoreSinceService < DINT#0) OR (RestoreSeconds < INT#0) OR (RestoreSeconds > INT#3599))) THEN RestoreFault := TRUE; END_IF;
IF RestoreActive THEN Hours := LIMIT(DINT#0, RestoreHours, DINT#2147483647); END_IF;
IF RestoreActive THEN HoursSinceService := LIMIT(DINT#0, RestoreSinceService, DINT#2147483647); END_IF;
IF RestoreActive THEN Seconds := LIMIT(INT#0, RestoreSeconds, INT#3599); END_IF;
ConfigFault := (ServiceInterval <= DINT#0);
SecondTimer(IN := (MotorRunning AND Initialized AND NOT Tick), PT := T#1000ms);
Tick := (SecondTimer.Q AND MotorRunning);
Rollover := (Tick AND (Seconds >= INT#3599));
IF (Tick AND NOT Rollover) THEN Seconds := LINT_TO_INT((INT_TO_LINT(Seconds) + INT_TO_LINT(INT#1))); END_IF;
IF Rollover THEN Seconds := INT#0; END_IF;
IF (Rollover AND (Hours < DINT#2147483647)) THEN Hours := LINT_TO_DINT((DINT_TO_LINT(Hours) + DINT_TO_LINT(DINT#1))); END_IF;
IF (Rollover AND (HoursSinceService < DINT#2147483647)) THEN HoursSinceService := LINT_TO_DINT((DINT_TO_LINT(HoursSinceService) + DINT_TO_LINT(DINT#1))); END_IF;
AckPulse := (Initialized AND ServiceAck AND NOT PrevServiceAck AND AckAuthorized);
IF AckPulse THEN HoursSinceService := DINT#0; END_IF;
IF (Initialized OR RestoreActive) THEN Minutes := LINT_TO_INT((INT_TO_LINT(Seconds) / INT_TO_LINT(INT#60))); END_IF;
ServiceDue := (HoursSinceService >= ServiceInterval);
PrevServiceAck := ServiceAck;
IF NOT Initialized THEN Initialized := TRUE; END_IF;
END_PROGRAM

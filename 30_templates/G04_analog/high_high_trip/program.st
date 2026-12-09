(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM high_high_trip
VAR
    Enable : BOOL := FALSE;
    RunCmd : BOOL := FALSE;
    Reset : BOOL := FALSE;
    SensorFault : BOOL := FALSE;
    PV : REAL := REAL#0.0;
    HighHigh : REAL := REAL#90.0;
    Hyst : REAL := REAL#5.0;
    ResetBelow : REAL := REAL#0.0;
    Trip : BOOL := FALSE;
    PumpRun : BOOL := FALSE;
END_VAR
IF Enable THEN ResetBelow := (HighHigh - Hyst); END_IF;
IF (Enable AND Reset AND NOT SensorFault AND (PV < ResetBelow)) THEN Trip := FALSE; END_IF;
IF (SensorFault OR (Enable AND (PV > HighHigh))) THEN Trip := TRUE; END_IF;
PumpRun := (Enable AND RunCmd AND NOT Trip AND NOT SensorFault);
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM level_onoff_control
VAR
    Raw : INT := INT#0;
    Level : REAL := REAL#0.0;
    StartLevel : REAL := REAL#0.0;
    StopLevel : REAL := REAL#0.0;
    HighLevel : REAL := REAL#0.0;
    Auto : BOOL := FALSE;
    ManualRequest : BOOL := FALSE;
    Enable : BOOL := FALSE;
    DryRunOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    SensorOK : BOOL := FALSE;
    RangeOK : BOOL := FALSE;
    RawOK : BOOL := FALSE;
    AutoDemand : BOOL := FALSE;
    Pump : BOOL := FALSE;
    HighAlarm : BOOL := FALSE;
END_VAR
RangeOK := ((Level >= REAL#0.0) AND (Level <= REAL#100.0) AND (StartLevel >= REAL#0.0) AND (StartLevel < StopLevel) AND (StopLevel <= REAL#100.0) AND (HighLevel >= REAL#0.0) AND (HighLevel <= REAL#100.0));
RawOK := ((Raw >= INT#0) AND (Raw <= INT#4000));
AutoDemand := ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Level < StartLevel) OR (AutoDemand AND (Level <= StopLevel))));
Pump := ((Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK) AND ((Auto AND AutoDemand) OR (NOT Auto AND ManualRequest)));
HighAlarm := ((Level > HighLevel) OR (Level > REAL#100.0));
END_PROGRAM

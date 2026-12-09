(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM temperature_onoff
VAR
    Enable : BOOL := FALSE;
    Raw : INT := INT#0;
    Temp : REAL := REAL#0.0;
    SP : REAL := REAL#0.0;
    Band : REAL := REAL#0.0;
    OverTempLimit : REAL := REAL#0.0;
    SensorFault : BOOL := FALSE;
    Reset : BOOL := FALSE;
    SPUsed : REAL := REAL#0.0;
    HalfBand : REAL := REAL#0.0;
    LowThreshold : REAL := REAL#0.0;
    HighThreshold : REAL := REAL#0.0;
    BandOK : BOOL := FALSE;
    TempOK : BOOL := FALSE;
    RawOK : BOOL := FALSE;
    HeatDemand : BOOL := FALSE;
    OverTempTrip : BOOL := FALSE;
    Heater : BOOL := FALSE;
END_VAR
IF Enable THEN SPUsed := SP; END_IF;
IF (Enable AND (SPUsed < REAL#0.0)) THEN SPUsed := REAL#0.0; END_IF;
IF (Enable AND (SPUsed > REAL#150.0)) THEN SPUsed := REAL#150.0; END_IF;
BandOK := ((Band > REAL#0.0) AND (Band <= REAL#100.0));
TempOK := ((Temp >= REAL#-50.0) AND (Temp <= REAL#200.0));
RawOK := ((Raw >= INT#0) AND (Raw <= INT#4000));
IF Enable THEN HalfBand := (Band / REAL#2.0); END_IF;
IF Enable THEN LowThreshold := (SPUsed - HalfBand); END_IF;
IF Enable THEN HighThreshold := (SPUsed + HalfBand); END_IF;
IF (Reset AND NOT SensorFault AND (Temp < OverTempLimit)) THEN OverTempTrip := FALSE; END_IF;
IF (Temp >= OverTempLimit) THEN OverTempTrip := TRUE; END_IF;
HeatDemand := (Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK AND (OverTempLimit > SPUsed) AND ((Temp < LowThreshold) OR (HeatDemand AND (Temp <= HighThreshold))));
Heater := (HeatDemand AND Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK);
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM scale_4_20ma
VAR
    Enable : BOOL := FALSE;
    Raw : INT := INT#0;
    SensorFault : BOOL := FALSE;
    RawReal : REAL := REAL#0.0;
    Normalized : REAL := REAL#0.0;
    SpanEU : REAL := REAL#10.0;
    LoEU : REAL := REAL#0.0;
    HiEU : REAL := REAL#10.0;
    Scaled : REAL := REAL#0.0;
    ValueEU : REAL := REAL#0.0;
END_VAR
IF (Enable AND ((Raw < INT#0) OR (Raw > INT#3200))) THEN SensorFault := TRUE; END_IF;
IF (Enable AND (Raw >= INT#0) AND (Raw <= INT#3200)) THEN SensorFault := FALSE; END_IF;
IF (Enable AND NOT SensorFault) THEN RawReal := INT_TO_REAL(Raw); END_IF;
IF (Enable AND NOT SensorFault) THEN Normalized := (RawReal / REAL#3200.0); END_IF;
IF (Enable AND NOT SensorFault) THEN SpanEU := (HiEU - LoEU); END_IF;
IF (Enable AND NOT SensorFault) THEN Scaled := (Normalized * SpanEU); END_IF;
IF (Enable AND NOT SensorFault) THEN Scaled := (Scaled + LoEU); END_IF;
IF (Enable AND NOT SensorFault) THEN ValueEU := Scaled; END_IF;
IF ((Enable AND NOT SensorFault) AND (ValueEU < LoEU)) THEN ValueEU := LoEU; END_IF;
IF ((Enable AND NOT SensorFault) AND (ValueEU > HiEU)) THEN ValueEU := HiEU; END_IF;
END_PROGRAM

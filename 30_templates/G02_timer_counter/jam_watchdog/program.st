(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM jam_watchdog
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    PartSensor : BOOL := FALSE;
    AckPB : BOOL := FALSE;
    ConveyorRun : BOOL := FALSE;
    JamAlarm : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    StartPrev : BOOL := FALSE;
    AckPulse : BOOL := FALSE;
    AckPrev : BOOL := FALSE;
    SensorChanged : BOOL := FALSE;
    SensorPrev : BOOL := FALSE;
    RunRequest : BOOL := FALSE;
    Watchdog : TON;
END_VAR
StartPulse := (StartPB AND NOT StartPrev);
StartPrev := StartPB;
AckPulse := (AckPB AND NOT AckPrev);
AckPrev := AckPB;
SensorChanged := ((PartSensor AND NOT SensorPrev) OR (NOT PartSensor AND SensorPrev));
SensorPrev := PartSensor;
IF (AckPulse AND NOT ConveyorRun AND StopOK AND NOT StartPB) THEN JamAlarm := FALSE; END_IF;
RunRequest := (StopOK AND NOT JamAlarm AND ((StartPulse AND NOT AckPB) OR ConveyorRun));
Watchdog(IN := (RunRequest AND NOT SensorChanged), PT := T#8000ms);
IF Watchdog.Q THEN JamAlarm := TRUE; END_IF;
ConveyorRun := (RunRequest AND NOT JamAlarm);
END_PROGRAM

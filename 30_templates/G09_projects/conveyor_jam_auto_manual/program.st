(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM conveyor_jam_auto_manual
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    EStopOK : BOOL := FALSE;
    ResetPB : BOOL := FALSE;
    ModeAuto : BOOL := FALSE;
    EntrySensor : BOOL := FALSE;
    ExitSensor : BOOL := FALSE;
    JamOK : BOOL := FALSE;
    MotorCmd : BOOL := FALSE;
    RunLamp : BOOL := FALSE;
    AlarmLamp : BOOL := FALSE;
    AutoLamp : BOOL := FALSE;
    MasterEnable : BOOL := FALSE;
    RunLatch : BOOL := FALSE;
    Fault : BOOL := FALSE;
    AutoRunCmd : BOOL := FALSE;
    ModeChanged : BOOL := FALSE;
    PrevModeAuto : BOOL := FALSE;
    StartReleased : BOOL := FALSE;
    ResetReleased : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    ResetPulse : BOOL := FALSE;
    ResetAllowed : BOOL := FALSE;
    RunRequest : BOOL := FALSE;
    AutoDemand : BOOL := FALSE;
    TimeoutFault : BOOL := FALSE;
    EntryConsumed : BOOL := FALSE;
    JamTimer : TON;
    AutoTimeout : TON;
END_VAR
MasterEnable := (StopOK AND EStopOK);
ModeChanged := ((ModeAuto AND NOT PrevModeAuto) OR (NOT ModeAuto AND PrevModeAuto));
StartPulse := (StartPB AND StartReleased);
ResetPulse := (ResetPB AND ResetReleased);
ResetAllowed := (ResetPulse AND MasterEnable AND JamOK AND (NOT TimeoutFault OR ExitSensor));
JamTimer(IN := NOT JamOK, PT := T#3000ms);
RunRequest := (MasterEnable AND NOT ModeChanged AND NOT ResetPB AND NOT Fault AND (RunLatch OR StartPulse));
AutoDemand := (RunRequest AND ModeAuto AND NOT ExitSensor AND (AutoRunCmd OR (EntrySensor AND NOT EntryConsumed)));
AutoTimeout(IN := AutoDemand, PT := T#15000ms);
TimeoutFault := (AutoTimeout.Q OR (TimeoutFault AND NOT ResetAllowed));
Fault := (JamTimer.Q OR TimeoutFault OR (Fault AND NOT ResetAllowed));
RunLatch := (RunRequest AND NOT Fault);
AutoRunCmd := (AutoDemand AND RunLatch);
EntryConsumed := (EntrySensor AND RunLatch AND (EntryConsumed OR AutoRunCmd));
MotorCmd := (RunLatch AND (AutoRunCmd OR (NOT ModeAuto AND StartPB)));
RunLamp := MotorCmd;
AlarmLamp := (Fault OR NOT EStopOK);
AutoLamp := ModeAuto;
PrevModeAuto := ModeAuto;
StartReleased := NOT StartPB;
ResetReleased := NOT ResetPB;
END_PROGRAM

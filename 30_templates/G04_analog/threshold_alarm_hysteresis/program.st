(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM threshold_alarm_hysteresis
VAR
    Enable : BOOL := FALSE;
    Ack : BOOL := FALSE;
    PV : REAL := REAL#0.0;
    High : REAL := REAL#80.0;
    Low : REAL := REAL#20.0;
    Hyst : REAL := REAL#5.0;
    HighRelease : REAL := REAL#0.0;
    LowRelease : REAL := REAL#0.0;
    HighDelay : TON;
    LowDelay : TON;
    BlinkTimer : TON;
    AlarmHigh : BOOL := FALSE;
    AlarmLow : BOOL := FALSE;
    AlarmUnacked : BOOL := FALSE;
    AlarmLamp : BOOL := FALSE;
    PreviousAlarm : BOOL := FALSE;
    NewAlarm : BOOL := FALSE;
    BlinkPhase : BOOL := FALSE;
    BlinkRise : BOOL := FALSE;
    BlinkFall : BOOL := FALSE;
    BlinkReset : BOOL := FALSE;
END_VAR
IF Enable THEN HighRelease := (High - Hyst); END_IF;
IF Enable THEN LowRelease := (Low + Hyst); END_IF;
HighDelay(IN := (Enable AND (PV > High) AND NOT AlarmHigh), PT := T#2000ms);
LowDelay(IN := (Enable AND (PV < Low) AND NOT AlarmLow), PT := T#2000ms);
IF HighDelay.Q THEN AlarmHigh := TRUE; END_IF;
IF (Enable AND (PV < HighRelease)) THEN AlarmHigh := FALSE; END_IF;
IF LowDelay.Q THEN AlarmLow := TRUE; END_IF;
IF (Enable AND (PV > LowRelease)) THEN AlarmLow := FALSE; END_IF;
NewAlarm := ((AlarmHigh OR AlarmLow) AND NOT PreviousAlarm);
PreviousAlarm := (AlarmHigh OR AlarmLow);
IF NewAlarm THEN AlarmUnacked := TRUE; END_IF;
IF Ack THEN AlarmUnacked := FALSE; END_IF;
BlinkTimer(IN := (Enable AND NOT BlinkReset), PT := T#500ms);
BlinkReset := BlinkTimer.Q;
BlinkRise := (BlinkTimer.Q AND NOT BlinkPhase);
BlinkFall := (BlinkTimer.Q AND BlinkPhase);
IF BlinkRise THEN BlinkPhase := TRUE; END_IF;
IF BlinkFall THEN BlinkPhase := FALSE; END_IF;
AlarmLamp := (Enable AND (AlarmHigh OR AlarmLow) AND (NOT AlarmUnacked OR BlinkPhase));
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM vfd_comm_loss_fallback
VAR
    Enable : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    RunCmd : BOOL := FALSE;
    RevCmd : BOOL := FALSE;
    DrvRunning : BOOL := FALSE;
    DrvFault : BOOL := FALSE;
    CommOK : BOOL := FALSE;
    FreqCmd : INT := INT#0;
    FreqCeiling : INT := INT#0;
    FreqOut : INT := INT#0;
    DrvRun : BOOL := FALSE;
    DrvRev : BOOL := FALSE;
    FaultReset : BOOL := FALSE;
    FreqRef : INT := INT#0;
    CommLoss : BOOL := FALSE;
    CommAlarm : BOOL := FALSE;
    PrevRunCmd : BOOL := FALSE;
    StartPermit : BOOL := FALSE;
    LatchedRev : BOOL := FALSE;
    WasRunning : BOOL := FALSE;
    LossWatch : BOOL := FALSE;
    LossTimer : TON;
END_VAR
IF (RunCmd AND NOT PrevRunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault) THEN StartPermit := TRUE; END_IF;
IF (NOT CommOK OR DrvFault OR NOT StopOK OR NOT Enable OR NOT RunCmd) THEN StartPermit := FALSE; END_IF;
IF (RunCmd AND NOT PrevRunCmd AND RevCmd AND NOT DrvRunning) THEN LatchedRev := TRUE; END_IF;
IF (RunCmd AND NOT PrevRunCmd AND NOT RevCmd AND NOT DrvRunning) THEN LatchedRev := FALSE; END_IF;
IF (NOT CommOK AND WasRunning) THEN LossWatch := TRUE; END_IF;
IF CommOK THEN LossWatch := FALSE; END_IF;
LossTimer(IN := (NOT CommOK AND (WasRunning OR LossWatch)), PT := T#1000ms);
IF LossTimer.Q THEN CommLoss := TRUE; END_IF;
IF (CommOK AND NOT RunCmd) THEN CommLoss := FALSE; END_IF;
CommAlarm := CommLoss;
DrvRun := (StartPermit AND RunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT CommLoss);
DrvRev := (DrvRun AND LatchedRev);
FaultReset := (DrvRun AND NOT DrvRun);
IF Enable THEN FreqRef := LIMIT(INT#0, FreqCmd, FreqCeiling); END_IF;
IF NOT Enable THEN FreqRef := INT#0; END_IF;
WasRunning := DrvRun;
PrevRunCmd := RunCmd;
END_PROGRAM

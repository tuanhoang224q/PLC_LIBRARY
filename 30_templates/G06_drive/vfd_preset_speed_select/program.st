(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM vfd_preset_speed_select
VAR
    Enable : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    RunRequest : BOOL := FALSE;
    ResetReq : BOOL := FALSE;
    DrvRunning : BOOL := FALSE;
    DrvFault : BOOL := FALSE;
    CommOK : BOOL := FALSE;
    DrvRun : BOOL := FALSE;
    DrvRev : BOOL := FALSE;
    FaultReset : BOOL := FALSE;
    SelFault : BOOL := FALSE;
    ConfigFault : BOOL := FALSE;
    SelValid : BOOL := FALSE;
    BoundsOK : BOOL := FALSE;
    Safe : BOOL := FALSE;
    Armed : BOOL := FALSE;
    Sel : INT := INT#0;
    FreqMin : REAL := REAL#0.0;
    FreqMax : REAL := REAL#0.0;
    Preset1 : REAL := REAL#0.0;
    Preset2 : REAL := REAL#0.0;
    Preset3 : REAL := REAL#0.0;
    Preset4 : REAL := REAL#0.0;
    FreqOut : INT := INT#0;
    FreqRef : INT := INT#0;
    SelectedHz : REAL := REAL#0.0;
    ClampedHz : REAL := REAL#0.0;
    HundredHz : REAL := REAL#0.0;
END_VAR
SelValid := ((Sel >= INT#1) AND (Sel <= INT#4));
SelFault := NOT SelValid;
BoundsOK := ((FreqMin >= REAL#0.0) AND (FreqMax >= FreqMin) AND (FreqMax <= REAL#300.0));
ConfigFault := NOT BoundsOK;
Safe := (Enable AND StopOK AND OverloadOK AND CommOK AND NOT DrvFault AND BoundsOK);
IF (Safe AND NOT RunRequest) THEN Armed := TRUE; END_IF;
IF NOT Safe THEN Armed := FALSE; END_IF;
IF (SelValid AND (Sel = INT#1)) THEN SelectedHz := Preset1; END_IF;
IF (SelValid AND (Sel = INT#2)) THEN SelectedHz := Preset2; END_IF;
IF (SelValid AND (Sel = INT#3)) THEN SelectedHz := Preset3; END_IF;
IF (SelValid AND (Sel = INT#4)) THEN SelectedHz := Preset4; END_IF;
IF BoundsOK THEN ClampedHz := SelectedHz; END_IF;
IF (BoundsOK AND (ClampedHz < FreqMin)) THEN ClampedHz := FreqMin; END_IF;
IF (BoundsOK AND (ClampedHz > FreqMax)) THEN ClampedHz := FreqMax; END_IF;
IF BoundsOK THEN HundredHz := (ClampedHz * REAL#100.0); END_IF;
IF BoundsOK THEN FreqRef := DINT_TO_INT(TRUNC(HundredHz)); END_IF;
IF NOT BoundsOK THEN FreqRef := INT#0; END_IF;
DrvRun := (Safe AND Armed AND RunRequest);
DrvRev := (DrvRun AND NOT RunRequest);
FaultReset := (ResetReq AND NOT RunRequest AND CommOK AND Enable AND StopOK);
END_PROGRAM

(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM product_counter
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    PartSensor : BOOL := FALSE;
    ResetPB : BOOL := FALSE;
    ConveyorRun : BOOL := FALSE;
    BatchDone : BOOL := FALSE;
    StartPulse : BOOL := FALSE;
    StartPrev : BOOL := FALSE;
    PartPulse : BOOL := FALSE;
    PartPrev : BOOL := FALSE;
    BatchCount : CTU;
END_VAR
StartPulse := (StartPB AND NOT StartPrev);
StartPrev := StartPB;
PartPulse := (PartSensor AND NOT PartPrev);
PartPrev := PartSensor;
BatchCount(CU := (PartPulse AND ConveyorRun AND StopOK AND NOT ResetPB), RESET := ResetPB, PV := WORD#10);
BatchDone := BatchCount.Q;
ConveyorRun := (StopOK AND NOT ResetPB AND NOT BatchDone AND (StartPulse OR ConveyorRun));
END_PROGRAM

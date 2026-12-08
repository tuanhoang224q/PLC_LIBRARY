(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM interval_lubrication
VAR
    MachineRun : BOOL := FALSE;
    LubeTestPB : BOOL := FALSE;
    PressureOK : BOOL := FALSE;
    LubePump : BOOL := FALSE;
    CycleDone : BOOL := FALSE;
    IntervalTimer : TON;
    PumpTimer : TON;
END_VAR
IntervalTimer(IN := (MachineRun AND PressureOK AND NOT CycleDone), PT := T#60000ms);
PumpTimer(IN := IntervalTimer.Q, PT := T#5000ms);
CycleDone := PumpTimer.Q;
LubePump := (PressureOK AND ((MachineRun AND IntervalTimer.Q) OR (NOT MachineRun AND LubeTestPB)));
END_PROGRAM

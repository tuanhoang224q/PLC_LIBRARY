(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM box_pallet_counter
VAR
    PartSensor : BOOL := FALSE;
    ResetPB : BOOL := FALSE;
    BoxFull : BOOL := FALSE;
    PalletFull : BOOL := FALSE;
    PartPulse : BOOL := FALSE;
    PartPrev : BOOL := FALSE;
    BoxCount : CTU;
    PalletCount : CTU;
END_VAR
PartPulse := (PartSensor AND NOT PartPrev);
PartPrev := PartSensor;
BoxCount(CU := (PartPulse AND NOT BoxFull AND NOT PalletFull AND NOT ResetPB), RESET := (ResetPB OR BoxFull), PV := WORD#6);
BoxFull := BoxCount.Q;
PalletCount(CU := (BoxFull AND NOT ResetPB), RESET := ResetPB, PV := WORD#4);
PalletFull := PalletCount.Q;
END_PROGRAM

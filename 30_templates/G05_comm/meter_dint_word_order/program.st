(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM meter_dint_word_order
VAR
    Enable : BOOL := FALSE;
    WordSwap : BOOL := FALSE;
    DrvDone : BOOL := FALSE;
    DrvError : BOOL := FALSE;
    DrvBusy : BOOL := FALSE;
    RegHi : INT := INT#0;
    RegLo : INT := INT#0;
    DrvErrCode : INT := INT#0;
    DrvReq : BOOL := FALSE;
    Valid : BOOL := FALSE;
    Stale : BOOL := FALSE;
    CommFault : BOOL := FALSE;
    CounterRollback : BOOL := FALSE;
    DonePulse : BOOL := FALSE;
    DonePrev : BOOL := FALSE;
    ReqPrev : BOOL := FALSE;
    Accept : BOOL := FALSE;
    HiWord : INT := INT#0;
    LoWord : INT := INT#0;
    Hi32 : DINT := DINT#0;
    Lo32 : DINT := DINT#0;
    UnsignedLo : DINT := DINT#0;
    HiShift : DINT := DINT#0;
    Candidate : DINT := DINT#0;
    EnergyCount : DINT := DINT#0;
    CountReal : REAL := REAL#0.0;
    EnergyKWh : REAL := REAL#0.0;
    StaleTimer : TON;
END_VAR
DrvReq := (Enable AND NOT DrvBusy AND NOT DrvDone AND NOT DrvError AND NOT ReqPrev);
ReqPrev := DrvReq;
DonePulse := (Enable AND DrvDone AND NOT DonePrev AND NOT DrvError);
DonePrev := DrvDone;
IF DrvError THEN CommFault := TRUE; END_IF;
IF DonePulse THEN CommFault := FALSE; END_IF;
StaleTimer(IN := (Enable AND NOT DonePulse), PT := T#2000ms);
IF (DonePulse AND NOT WordSwap) THEN HiWord := RegHi; END_IF;
IF (DonePulse AND NOT WordSwap) THEN LoWord := RegLo; END_IF;
IF (DonePulse AND WordSwap) THEN HiWord := RegLo; END_IF;
IF (DonePulse AND WordSwap) THEN LoWord := RegHi; END_IF;
IF DonePulse THEN Hi32 := INT_TO_DINT(HiWord); END_IF;
IF DonePulse THEN Lo32 := INT_TO_DINT(LoWord); END_IF;
IF DonePulse THEN HiShift := LINT_TO_DINT((DINT_TO_LINT(Hi32) * DINT_TO_LINT(DINT#65536))); END_IF;
IF DonePulse THEN UnsignedLo := Lo32; END_IF;
IF (DonePulse AND (LoWord < INT#0)) THEN UnsignedLo := LINT_TO_DINT((DINT_TO_LINT(UnsignedLo) + DINT_TO_LINT(DINT#65536))); END_IF;
IF DonePulse THEN Candidate := LINT_TO_DINT((DINT_TO_LINT(HiShift) + DINT_TO_LINT(UnsignedLo))); END_IF;
Accept := (DonePulse AND (NOT Valid OR (Candidate >= EnergyCount)));
IF (DonePulse AND Valid AND (Candidate < EnergyCount)) THEN CounterRollback := TRUE; END_IF;
IF Accept THEN CounterRollback := FALSE; END_IF;
IF Accept THEN EnergyCount := Candidate; END_IF;
IF Accept THEN Valid := TRUE; END_IF;
IF Accept THEN CountReal := DINT_TO_REAL(EnergyCount); END_IF;
IF Accept THEN EnergyKWh := (CountReal * REAL#0.01); END_IF;
Stale := (NOT Enable OR NOT Valid OR StaleTimer.Q);
END_PROGRAM

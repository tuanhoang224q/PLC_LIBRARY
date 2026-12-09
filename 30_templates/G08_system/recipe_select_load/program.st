(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM recipe_select_load
VAR
    LoadReq : BOOL := FALSE;
    MachineRunning : BOOL := FALSE;
    RecipeNo : INT := INT#0;
    LoadDone : BOOL := FALSE;
    RecipeFault : BOOL := FALSE;
    ActTemp : INT := INT#0;
    ActMixTime : DINT := DINT#0;
    ActSpeed : INT := INT#0;
    LoadedNo : INT := INT#0;
    PrevLoadReq : BOOL := FALSE;
    LoadPulse : BOOL := FALSE;
    LoadAllowed : BOOL := FALSE;
    R1_Temp : INT := INT#300;
    R1_MixTime : DINT := DINT#60;
    R1_Speed : INT := INT#800;
    R2_Temp : INT := INT#650;
    R2_MixTime : DINT := DINT#180;
    R2_Speed : INT := INT#1200;
    R3_Temp : INT := INT#950;
    R3_MixTime : DINT := DINT#600;
    R3_Speed : INT := INT#2500;
    R4_Temp : INT := INT#1200;
    R4_MixTime : DINT := DINT#1200;
    R4_Speed : INT := INT#4200;
END_VAR
RecipeFault := ((RecipeNo < INT#1) OR (RecipeNo > INT#4));
LoadPulse := (LoadReq AND NOT PrevLoadReq);
LoadAllowed := (LoadPulse AND NOT MachineRunning AND NOT RecipeFault);
IF (LoadAllowed AND (RecipeNo = INT#1)) THEN ActTemp := R1_Temp; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#1)) THEN ActMixTime := R1_MixTime; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#1)) THEN ActSpeed := R1_Speed; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#2)) THEN ActTemp := R2_Temp; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#2)) THEN ActMixTime := R2_MixTime; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#2)) THEN ActSpeed := R2_Speed; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#3)) THEN ActTemp := R3_Temp; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#3)) THEN ActMixTime := R3_MixTime; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#3)) THEN ActSpeed := R3_Speed; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#4)) THEN ActTemp := R4_Temp; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#4)) THEN ActMixTime := R4_MixTime; END_IF;
IF (LoadAllowed AND (RecipeNo = INT#4)) THEN ActSpeed := R4_Speed; END_IF;
IF LoadAllowed THEN LoadedNo := RecipeNo; END_IF;
LoadDone := LoadAllowed;
PrevLoadReq := LoadReq;
END_PROGRAM

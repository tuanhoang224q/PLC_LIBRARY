(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM off_delay_fan
VAR
    Heater : BOOL := FALSE;
    FanOverloadOK : BOOL := FALSE;
    Fan : BOOL := FALSE;
    OffTimer : TON;
END_VAR
OffTimer(IN := (NOT Heater AND Fan AND FanOverloadOK), PT := T#30000ms);
Fan := (FanOverloadOK AND (Heater OR (Fan AND NOT OffTimer.Q)));
END_PROGRAM

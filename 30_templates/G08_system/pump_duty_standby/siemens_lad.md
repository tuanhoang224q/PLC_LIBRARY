# Siemens LAD mapping — Alternate two duty and standby pumps



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

TON instance Feedback1Timer: IN=(Pump1Cmd AND NOT Running1); PT=T#3000ms. Read Q in a subsequent network.

## r02

TON instance Feedback2Timer: IN=(Pump2Cmd AND NOT Running2); PT=T#3000ms. Read Q in a subsequent network.

## r03

TON instance StaggerTimer: IN=StaggerHold; PT=T#5000ms. Read Q in a subsequent network.

## r04

Condition StaggerTimer.Q → coil reset StaggerHold.

## r05

Condition StaggerTimer.Q → coil set StaggerGap.

## r06

Condition (NOT StaggerHold AND NOT StaggerTimer.Q) → coil reset StaggerGap.

## r07

Condition (NOT StaggerHold AND NOT StaggerGap) → coil normal StartReady.

## r08

Condition (Reset AND NOT PrevReset) → coil normal ResetRise.

## r09

Condition (ResetRise AND NOT Fault1 AND NOT Feedback1Timer.Q) → coil reset Lock1.

## r10

Condition (ResetRise AND NOT Fault2 AND NOT Feedback2Timer.Q) → coil reset Lock2.

## r11

Condition (Fault1 OR Feedback1Timer.Q) → coil set Lock1.

## r12

Condition (Fault2 OR Feedback2Timer.Q) → coil set Lock2.

## r13

Condition Lock1 → coil set Alarm1.

## r14

Condition NOT Lock1 → coil reset Alarm1.

## r15

Condition Lock2 → coil set Alarm2.

## r16

Condition NOT Lock2 → coil reset Alarm2.

## r17

Condition (Lock1 AND Lock2) → coil normal AllPumpsFailed.

## r18

Condition (Pref1 AND Pref2) → coil normal PrefConflict.

## r19

Condition (DemandRun AND NOT PrevDemand) → coil normal DemandRise.

## r20

Condition (DemandRise AND StopOK AND NOT PrefConflict) → coil normal NewCycle.

## r21

Condition (NewCycle AND NOT Pref1 AND NOT Pref2) → coil normal AutoNewCycle.

## r22

Condition (NOT DemandRun OR NOT StopOK OR PrefConflict) → coil reset RequestActive.

## r23

Condition NewCycle → coil set RequestActive.

## r24

Condition (NewCycle AND ((Pref2 AND NOT Pref1) OR (NOT Pref1 AND NOT Pref2 AND NextDuty2))) → coil set ActiveDuty2.

## r25

Condition (NewCycle AND ((Pref1 AND NOT Pref2) OR (NOT Pref1 AND NOT Pref2 AND NOT NextDuty2))) → coil reset ActiveDuty2.

## r26

Condition ((NextDuty2 AND NOT AutoNewCycle) OR (NOT NextDuty2 AND AutoNewCycle)) → coil normal NextDuty2.

## r27

Condition (Lock1 AND NOT Lock2) → coil set ActiveDuty2.

## r28

Condition (Lock2 AND NOT Lock1) → coil reset ActiveDuty2.

## r29

Condition (RequestActive AND StopOK AND NOT Lock1 AND (NOT ActiveDuty2 OR HighDemand)) → coil normal Desired1.

## r30

Condition (RequestActive AND StopOK AND NOT Lock2 AND (ActiveDuty2 OR HighDemand)) → coil normal Desired2.

## r31

Condition (Desired1 AND (Pump1Cmd OR (StartReady AND (NOT ActiveDuty2 OR Pump2Cmd OR NOT Desired2)))) → coil normal Pump1Cmd.

## r32

Condition (Pump1Cmd AND NOT PrevPump1Cmd) → coil normal Pump1NewStart.

## r33

Condition (Desired2 AND (Pump2Cmd OR (StartReady AND (ActiveDuty2 OR Pump1Cmd OR NOT Desired1) AND NOT Pump1NewStart))) → coil normal Pump2Cmd.

## r34

Condition (Pump2Cmd AND NOT PrevPump2Cmd) → coil normal Pump2NewStart.

## r35

Condition (Pump1NewStart OR Pump2NewStart) → coil set StaggerHold.

## r36

Condition Pump1Cmd → coil normal PrevPump1Cmd.

## r37

Condition Pump2Cmd → coil normal PrevPump2Cmd.

## r38

Condition DemandRun → coil normal PrevDemand.

## r39

Condition Reset → coil normal PrevReset.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

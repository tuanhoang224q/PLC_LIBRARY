# Siemens LAD mapping — Direct-on-line starting of a three-phase motor, faults and HMI



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (StartArmed OR (NOT StartPB AND NOT HMI_Start)) → coil normal StartArmed.

## r02

Condition (StartPB AND NOT PrevLocal) → coil normal LocalRise.

## r03

Condition (HMI_Start AND NOT PrevHMI) → coil normal RemoteRise.

## r04

Condition (ResetPB AND NOT PrevReset) → coil normal ResetRise.

## r05

Condition ((RemoteSelect AND NOT PrevMode) OR (NOT RemoteSelect AND PrevMode)) → coil normal ModeChanged.

## r06

Condition (NOT StopOK OR (RemoteSelect AND HMI_Stop) OR ModeChanged) → coil normal StopRequest.

## r07

Condition (ResetRise AND EStopOK AND OverloadOK AND NOT HighTemp AND NOT KM_Feedback AND NOT KM_Cmd AND NOT StartPB AND NOT HMI_Start) → coil normal ResetAllowed.

## r08

Condition ((FaultEStop OR NOT EStopOK) AND NOT ResetAllowed) → coil normal FaultEStop.

## r09

Condition ((FaultOverload OR NOT OverloadOK) AND NOT ResetAllowed) → coil normal FaultOverload.

## r10

Condition ((FaultTemp OR HighTemp) AND NOT ResetAllowed) → coil normal FaultTemp.

## r11

Condition (NOT StopRequest AND NOT ResetPB AND NOT FaultEStop AND NOT FaultOverload AND NOT FaultTemp AND NOT FaultFeedback AND (KM_Cmd OR (StartArmed AND NOT KM_Feedback AND ((LocalRise AND NOT RemoteSelect) OR (RemoteRise AND RemoteSelect))))) → coil normal RunRequest.

## r12

TON instance PickupTimer: IN=(RunRequest AND NOT KM_Feedback); PT=T#1000ms. Read Q in a subsequent network.

## r13

TON instance DropoutTimer: IN=(NOT RunRequest AND KM_Feedback); PT=T#1000ms. Read Q in a subsequent network.

## r14

Condition ((FaultFeedback OR PickupTimer.Q OR DropoutTimer.Q) AND NOT ResetAllowed) → coil normal FaultFeedback.

## r15

Condition (FaultEStop OR FaultOverload OR FaultTemp OR FaultFeedback) → coil normal Fault.

## r16

Condition NOT Fault → coil normal MasterEnable.

## r17

Condition (RunRequest AND MasterEnable AND NOT KM_Cmd) → coil normal NewStart.

## r18

Condition (RunRequest AND MasterEnable) → coil normal KM_Cmd.

## r19

Condition (KM_Cmd AND KM_Feedback) → coil normal Running.

## r20

Condition (MasterEnable AND NOT StopRequest AND NOT ResetPB AND NOT KM_Cmd AND NOT KM_Feedback AND StartArmed) → coil normal Ready.

## r21

Condition RemoteSelect → coil normal Remote.

## r22

Condition Running → coil normal RunLamp.

## r23

Condition (NOT KM_Cmd AND NOT KM_Feedback) → coil normal StopLamp.

## r24

Condition Fault → coil normal AlarmLamp.

## r25

EN = (NewStart AND (StartCount < INT#99)); StartCount := LINT_TO_INT((INT_TO_LINT(StartCount) + INT_TO_LINT(INT#1))). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

Condition StartPB → coil normal PrevLocal.

## r27

Condition HMI_Start → coil normal PrevHMI.

## r28

Condition ResetPB → coil normal PrevReset.

## r29

Condition RemoteSelect → coil normal PrevMode.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

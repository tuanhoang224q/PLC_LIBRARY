# Siemens LAD mapping — Reversing motor starter with permissive sequence, warning and stop delay



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r01

Condition (NOT FwdPB AND NOT RevPB AND NOT HMI_Fwd AND NOT HMI_Rev) → coil normal Released.

## r02

Condition (StartArmed OR Released) → coil normal StartArmed.

## r03

Condition ((NOT RemoteSelect AND FwdPB) OR (RemoteSelect AND HMI_Fwd)) → coil normal SelectedFwd.

## r04

Condition ((NOT RemoteSelect AND RevPB) OR (RemoteSelect AND HMI_Rev)) → coil normal SelectedRev.

## r05

Condition (StartArmed AND SelectedFwd AND NOT PrevFwd) → coil normal FwdPulse.

## r06

Condition (StartArmed AND SelectedRev AND NOT PrevRev) → coil normal RevPulse.

## r07

Condition ((RemoteSelect AND NOT PrevMode) OR (NOT RemoteSelect AND PrevMode)) → coil normal ModeChanged.

## r08

Condition (NOT StopOK OR (RemoteSelect AND HMI_Stop) OR ModeChanged OR ResetPB) → coil normal StopRequest.

## r09

Condition (EStopOK AND OverloadOK AND CBOK) → coil normal Healthy.

## r10

TON instance CoastTimer: IN=(NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback); PT=T#5000ms. Read Q in a subsequent network.

## r11

TON instance FwdPickup: IN=(KM_Fwd AND NOT FwdFeedback AND NOT StopRequest); PT=T#1000ms. Read Q in a subsequent network.

## r12

TON instance RevPickup: IN=(KM_Rev AND NOT RevFeedback AND NOT StopRequest); PT=T#1000ms. Read Q in a subsequent network.

## r13

TON instance FwdDropout: IN=(NOT KM_Fwd AND FwdFeedback); PT=T#1000ms. Read Q in a subsequent network.

## r14

TON instance RevDropout: IN=(NOT KM_Rev AND RevFeedback); PT=T#1000ms. Read Q in a subsequent network.

## r15

Condition (ResetPB AND NOT PrevReset AND Healthy AND StopOK AND Released AND NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback) → coil normal ResetAllowed.

## r16

Condition (NOT ResetAllowed AND (Fault OR NOT EStopOK OR NOT OverloadOK OR NOT CBOK OR FwdPickup.Q OR RevPickup.Q OR FwdDropout.Q OR RevDropout.Q OR (FwdFeedback AND RevFeedback))) → coil normal Fault.

## r17

Condition (Healthy AND NOT Fault AND NOT StopRequest) → coil normal MasterEnable.

## r17a

Condition (NOT FwdRequest AND NOT RevRequest AND CoastTimer.Q) → coil normal IdleForStart.

## r18

Condition (MasterEnable AND NOT RevRequest AND NOT RevFeedback AND ((FwdRequest AND (KM_Fwd OR NOT FwdFeedback)) OR (FwdPulse AND NOT SelectedRev AND IdleForStart))) → coil normal FwdRequest.

## r19

Condition (MasterEnable AND NOT FwdRequest AND NOT FwdFeedback AND ((RevRequest AND (KM_Rev OR NOT RevFeedback)) OR (RevPulse AND NOT SelectedFwd AND IdleForStart))) → coil normal RevRequest.

## r20

TON instance AlarmTimer: IN=(FwdRequest OR RevRequest); PT=T#3000ms. Read Q in a subsequent network.

## r21

Condition (FwdRequest AND AlarmTimer.Q AND NOT KM_Rev) → coil normal KM_Fwd.

## r22

Condition (RevRequest AND AlarmTimer.Q AND NOT KM_Fwd) → coil normal KM_Rev.

## r23

Condition ((FwdRequest OR RevRequest) AND NOT AlarmTimer.Q) → coil normal Buzzer.

## r24

Condition ((KM_Fwd AND FwdFeedback) OR (KM_Rev AND RevFeedback)) → coil normal RunLamp.

## r25

Condition (NOT KM_Fwd AND NOT KM_Rev AND NOT FwdFeedback AND NOT RevFeedback) → coil normal StopLamp.

## r26

Condition Fault → coil normal AlarmLamp.

## r27

Condition (NOT CoastTimer.Q AND NOT KM_Fwd AND NOT KM_Rev) → coil normal CoastActive.

## r28

Condition (MasterEnable AND StartArmed AND Released AND CoastTimer.Q AND NOT FwdRequest AND NOT RevRequest) → coil normal Ready.

## r29

Condition SelectedFwd → coil normal PrevFwd.

## r30

Condition SelectedRev → coil normal PrevRev.

## r31

Condition ResetPB → coil normal PrevReset.

## r32

Condition RemoteSelect → coil normal PrevMode.

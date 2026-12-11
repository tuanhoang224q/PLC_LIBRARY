# Siemens LAD mapping — Latched Alarm, Acknowledgment and Horn



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

TON instance Filter1: IN=Src1; PT=T#300ms. Read Q in a subsequent network.

## r2

TON instance Filter2: IN=Src2; PT=T#300ms. Read Q in a subsequent network.

## r3

TON instance Filter3: IN=Src3; PT=T#300ms. Read Q in a subsequent network.

## r4

TON instance Filter4: IN=Src4; PT=T#300ms. Read Q in a subsequent network.

## r5

Condition Filter1.Q → coil set Alarm1.

## r6

Condition Filter2.Q → coil set Alarm2.

## r7

Condition Filter3.Q → coil set Alarm3.

## r8

Condition Filter4.Q → coil set Alarm4.

## r9

Condition (Alarm1 AND NOT PrevAlarm1) → coil normal New1.

## r10

Condition (Alarm2 AND NOT PrevAlarm2) → coil normal New2.

## r11

Condition (Alarm3 AND NOT PrevAlarm3) → coil normal New3.

## r12

Condition (Alarm4 AND NOT PrevAlarm4) → coil normal New4.

## r13

Condition (Ack AND NOT PrevAck) → coil normal AckPulse.

## r14

Condition (Reset AND NOT PrevReset) → coil normal ResetPulse.

## r15

Condition (Silence AND NOT PrevSilence) → coil normal SilencePulse.

## r16

Condition (StartBtn AND NOT PrevStart) → coil normal StartPulse.

## r17

Condition AckPulse → coil reset Unacked1.

## r18

Condition AckPulse → coil reset Unacked2.

## r19

Condition AckPulse → coil reset Unacked3.

## r20

Condition AckPulse → coil reset Unacked4.

## r21

Condition New1 → coil set Unacked1.

## r22

Condition New2 → coil set Unacked2.

## r23

Condition New3 → coil set Unacked3.

## r24

Condition New4 → coil set Unacked4.

## r25

Condition (ResetPulse AND NOT Src1 AND NOT Filter1.Q AND NOT Unacked1) → coil reset Alarm1.

## r26

Condition (ResetPulse AND NOT Src2 AND NOT Filter2.Q AND NOT Unacked2) → coil reset Alarm2.

## r27

Condition (ResetPulse AND NOT Src3 AND NOT Filter3.Q AND NOT Unacked3) → coil reset Alarm3.

## r28

Condition (ResetPulse AND NOT Src4 AND NOT Filter4.Q AND NOT Unacked4) → coil reset Alarm4.

## r29

Condition (New1 OR New2 OR New3 OR New4) → coil normal NewAlarm.

## r30

Condition (Alarm1 OR Alarm2 OR Alarm3 OR Alarm4) → coil normal AnyAlarm.

## r31

Condition (Unacked1 OR Unacked2 OR Unacked3 OR Unacked4) → coil normal AnyUnacked.

## r32

Condition (NewAlarm OR NOT AnyUnacked) → coil reset HornMuted.

## r33

Condition (SilencePulse AND AnyUnacked AND NOT NewAlarm) → coil set HornMuted.

## r34

Condition (AnyUnacked AND NOT HornMuted) → coil normal Horn.

## r35

TON instance BlinkOn: IN=(AnyUnacked AND NOT BlinkPhase); PT=T#500ms. Read Q in a subsequent network.

## r36

TON instance BlinkOff: IN=(AnyUnacked AND BlinkPhase); PT=T#500ms. Read Q in a subsequent network.

## r37

Condition BlinkOn.Q → coil set BlinkPhase.

## r38

Condition (BlinkOff.Q OR NOT AnyUnacked) → coil reset BlinkPhase.

## r39

Condition ((AnyUnacked AND BlinkPhase) OR (AnyAlarm AND NOT AnyUnacked)) → coil normal AlarmLamp.

## r40

Condition (NOT Alarm1 AND NOT Alarm2) → coil normal TripOK.

## r41

Condition ((MachineRun OR StartPulse) AND StopOK AND TripOK) → coil normal MachineRun.

## r42

Condition Alarm1 → coil normal PrevAlarm1.

## r43

Condition Alarm2 → coil normal PrevAlarm2.

## r44

Condition Alarm3 → coil normal PrevAlarm3.

## r45

Condition Alarm4 → coil normal PrevAlarm4.

## r46

Condition Ack → coil normal PrevAck.

## r47

Condition Reset → coil normal PrevReset.

## r48

Condition Silence → coil normal PrevSilence.

## r49

Condition StartBtn → coil normal PrevStart.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

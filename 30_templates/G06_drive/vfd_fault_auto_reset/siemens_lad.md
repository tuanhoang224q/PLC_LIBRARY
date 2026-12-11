# Siemens LAD mapping — VFD fault latch / 3 reset attempts in 60 s



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (DrvFault AND NOT PrevFault) → coil normal FaultRise.

## r2

Condition (ResetPB AND NOT RunCmd AND NOT DrvFault AND CommOK) → coil normal ManualClear.

## r3

TON instance WindowTimer: IN=WindowActive; PT=T#60000ms. Read Q in a subsequent network.

## r4

Condition WindowTimer.Q → coil reset WindowActive.

## r5

Condition ManualClear → coil reset WindowActive.

## r6

Condition (FaultRise AND NOT WindowActive) → coil set WindowActive.

## r7

Condition (FaultRise AND AttemptLimit) → coil set Lockout.

## r8

Condition ManualClear → coil reset Lockout.

## r9

Condition FaultRise → coil set PendingReset.

## r10

Condition DrvFault → coil set FaultLatched.

## r11

TON instance ClearTimer: IN=(FaultLatched AND PendingReset AND NOT DrvFault AND CommOK AND NOT Lockout AND Enable AND StopOK); PT=T#5000ms. Read Q in a subsequent network.

## r12

Condition (ClearTimer.Q AND PendingReset AND NOT AttemptLimit AND NOT Lockout AND NOT DrvFault AND NOT DrvRun AND CommOK) → coil normal FaultReset.

## r13

CTU instance Attempts: CU=FaultReset; R=(WindowTimer.Q OR ManualClear); PV=3. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.

## r14

Condition Attempts.Q → coil normal AttemptLimit.

## r15

Condition FaultReset → coil reset PendingReset.

## r16

Condition FaultReset → coil reset FaultLatched.

## r17

Condition (DrvFault OR FaultLatched OR Lockout OR NOT CommOK OR NOT StopOK OR NOT Enable OR NOT RunCmd) → coil reset StartPermit.

## r18

Condition (RunCmd AND NOT PrevRunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT FaultLatched AND NOT Lockout) → coil set StartPermit.

## r19

Condition (FaultReset AND AutoRestart AND RunCmd AND Enable AND StopOK AND CommOK AND NOT Lockout) → coil set StartPermit.

## r20

Condition (RunCmd AND NOT PrevRunCmd AND RevCmd AND NOT DrvRunning) → coil set LatchedRev.

## r21

Condition (RunCmd AND NOT PrevRunCmd AND NOT RevCmd AND NOT DrvRunning) → coil reset LatchedRev.

## r22

Condition (StartPermit AND RunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT FaultLatched AND NOT Lockout AND NOT FaultReset) → coil normal DrvRun.

## r23

Condition (DrvRun AND LatchedRev) → coil normal DrvRev.

## r24

EN = Enable; FreqRef := LIMIT(INT#0, FreqCmd, FreqCeiling). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r25

EN = NOT Enable; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r26

Condition DrvFault → coil normal PrevFault.

## r27

Condition RunCmd → coil normal PrevRunCmd.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

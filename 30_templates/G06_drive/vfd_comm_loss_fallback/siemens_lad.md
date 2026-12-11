# Siemens LAD mapping — VFD communication loss stop and restart interlock



Network instructions for manual implementation in TIA Portal, not an import file.

Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.

Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.



## r1

Condition (RunCmd AND NOT PrevRunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault) → coil set StartPermit.

## r2

Condition (NOT CommOK OR DrvFault OR NOT StopOK OR NOT Enable OR NOT RunCmd) → coil reset StartPermit.

## r3

Condition (RunCmd AND NOT PrevRunCmd AND RevCmd AND NOT DrvRunning) → coil set LatchedRev.

## r4

Condition (RunCmd AND NOT PrevRunCmd AND NOT RevCmd AND NOT DrvRunning) → coil reset LatchedRev.

## r5

Condition (NOT CommOK AND WasRunning) → coil set LossWatch.

## r6

Condition CommOK → coil reset LossWatch.

## r7

TON instance LossTimer: IN=(NOT CommOK AND (WasRunning OR LossWatch)); PT=T#1000ms. Read Q in a subsequent network.

## r8

Condition LossTimer.Q → coil set CommLoss.

## r9

Condition (CommOK AND NOT RunCmd) → coil reset CommLoss.

## r10

Condition CommLoss → coil normal CommAlarm.

## r11

Condition (StartPermit AND RunCmd AND Enable AND StopOK AND CommOK AND NOT DrvFault AND NOT CommLoss) → coil normal DrvRun.

## r12

Condition (DrvRun AND LatchedRev) → coil normal DrvRev.

## r13

Condition (DrvRun AND NOT DrvRun) → coil normal FaultReset.

## r14

EN = Enable; FreqRef := LIMIT(INT#0, FreqCmd, FreqCeiling). Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r15

EN = NOT Enable; FreqRef := INT#0. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.

## r16

Condition DrvRun → coil normal WasRunning.

## r17

Condition RunCmd → coil normal PrevRunCmd.

Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.

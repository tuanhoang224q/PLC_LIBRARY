# vfd_control_word_builder - phase 6.6 - S39 flow B - analog_v1 - software_checked

## Use cases

The bench setup builds a control word from RUN, coast stop, quick stop, enable, acknowledge, and direction commands. This is a **simulation convention word**. The weights are defined as literals in JSON so they can be replaced according to the verified adapter configuration. Do not load this `CtrlWord` directly into a real VFD.

## Variables and FX3U mapping

`program.ladder.json` -> `bindings.mitsubishi_fx3u` is the complete address list. `Enable`, `StopOK`, `CommOK`, `DrvFault`, `RunReq`, `Off2Req`, `Off3Req`, `ResetReq`, `RevReq` are BOOL X inputs. `Always` is the fixed TRUE input of the bench setup. `FreqCmd`, `FreqMax` are INT D inputs, unit 0,01 Hz. `DrvRun`, `DrvRev`, `FaultReset` are BOOL Y outputs. `FreqRef`, `CtrlWord` are INT D outputs. The variables `PrevRun`, `PrevReset`, `RunLatched`, `Permissive`, `StartEdge`, `AckEdge`, `Off2OK`, `Off3OK`, `OnBit`, `EnableBit`, `DirBit` are internal M variables. The six variables `WOn`, `WOff2`, `WOff3`, `WEnable`, `WAck`, `WDir` are internal D variables.

## Abstract inverter interface

The adapter receives `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset`; it updates `DrvFault`, `CommOK` at the start of **each 100 ms scan**. `DrvRun`/`DrvRev` are levels, `FreqRef` is INT 0,01 Hz, and `FaultReset` is a **one-scan pulse** on the rising edge of `ResetReq` when `RunReq=FALSE`, `DrvRun=FALSE`, and control is permitted. The adapter converts the levels into native terminals or cyclic communication transactions. There are no transaction Req/Done/Error signals at this application layer. The adapter monitors timeouts and responses and converts errors into `CommOK=FALSE` / `DrvFault=TRUE` before the scan. Do not use stale status signals as the current state after communication loss.

| Illustrative weight | Meaning of a 1 level | Basis |
|---|---|---|
| 1 | `OnBit = DrvRun` | RUN terminal on S7-1200, `2858fe1bb0a9` p.923; **bit position not confirmed** |
| 2 | `Off2OK = Enable ∧ StopOK ∧ CommOK ∧ ¬Off2Req` | OFF2 active-low on S7-1200, `2858fe1bb0a9` p.923; **bit position not confirmed** |
| 4 | `Off3OK = Enable ∧ StopOK ∧ CommOK ∧ ¬Off3Req` | OFF3 active-low on S7-1200, `2858fe1bb0a9` p.923; **bit position not confirmed** |
| 8 | `EnableBit = Permissive` | Simulation permissive terminal; **native bit requires the VFD manual** |
| 16 | `FaultReset` pulse | F_ACK on S7-1200 `2858fe1bb0a9` p.923 and S7-200 `e01b21f7169d` p.581; **bit position not confirmed** |
| 32 | `DirBit = DrvRev` | DIR terminal, `2858fe1bb0a9` pp.924–925; **bit position not confirmed** |

In this example, `RevReq=TRUE` selects reverse direction. The Siemens DIR terminal interacts with the sign of `SPEED_SP`, so the adapter must set the sign and DIR level consistently according to `2858fe1bb0a9` p.925. Do not interpret the weights above as standard USS/PROFIdrive mapping.

## Logic theo rung

The first rung creates `Permissive` and detects the rising edge of `RunReq`, then resets `RunLatched` when any stop condition occurs and sets it only on a **new start edge**. `DirectionChanged` detects a change in `RevReq` while `DrvRun` is active and resets the latch in the same scan. `DrvRun` is TRUE only when the latch and permissive are both TRUE. `DrvRev` follows the direction only while running. To run in the new direction, release `RunReq`, wait for the sequencer/adapter to confirm a stop based on speed feedback, then issue a start edge. The Ack rung generates a one-scan pulse when there is no run request. The LIMIT rungs clamp `FreqMax` to [0, 5000] (the 50 Hz ceiling is illustrative for the bench setup), then clamp `FreqCmd` to [0, min(FreqMax, 5000)]. When stopped, set `FreqRef=0`. The six weighted branches and ADD instructions build `CtrlWord` in the same scan. At the end of the scan, update `PrevRun`, `PrevReset`, and `PrevRev`.

## Safety, assumptions and limitations

Stop, loss of `CommOK`, loss of `StopOK`, `DrvFault`, Off2, and Off3 take priority over RUN. `StopOK=TRUE` when healthy. After recovery, release RunReq and press it again. `FaultReset` must not run together with a Run command. If `RevReq` changes while `DrvRun` is TRUE, the direction-lock rung cancels the run command and holds OFF until a new RunReq edge. To ensure reversal **only after a complete stop**, the sequencer/adapter must wait for TON or `FreqOut≈0` before allowing another start. The word-builder template has no `FreqOut` feedback, so it cannot independently confirm that the motor has stopped. The `CtrlWord` state does not prove that the VFD has received the command. `Always=TRUE` is a logic constant from the integration layer. The 5000 limit corresponds to 50,00 Hz as a bench-setup assumption and must be selected according to the motor/VFD. E-stop/STO is handled by independent hardware.

## Vendor-specific mapping

`vendor_drive.md` lists Mitsubishi FR terminals and commands, Siemens USS, Veichi VC MODRW, and Inovance Easy320. All control-word bits and frequency conversions must be checked against the manual for the exact VFD. PLC FX3U/FX5 has the IVCK/IVDR/IVRD/IVWR instruction family, which does not mean the convention `CtrlWord` above can be written to the device.

## Files and regeneration

`program.ladder.json` is the source of truth, and `testcases.json` contains the scan sequences. The files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_control_word_builder/program.ladder.json --out 30_templates/G06_drive/vfd_control_word_builder
```

## Testing

Tests cover intentional start/stop/restart, faults, communication loss/recovery, OFF2/OFF3, Ack pulse, Enable, frequency limits, and invariants at each scan. `software_checked` confirms only the model logic, ST/IL, and XSD. It has not been built in an IDE or tested with a real VFD.

# G07_motion – Motion control templates (phase 6.7, S40)

8 servo/stepper axis control templates for training rigs and learning, Ladder-IR profile `analog_v1` (schema 1.1). Verification level: **software_checked**. Verified using the ST + FX3U IL models and PLCopen TC6 2.01 XSD. Not yet imported or built in GX Works/TIA/CODESYS, or run on a physical PLC, servo or stepper.

## Architecture: PLCopen-style abstract axis

Ladder-IR has no motion instructions. Each template is an **application layer** that communicates with an axis adapter:

- **Outputs to adapter:**
  - `AxEnable` (level, equivalent to MC_Power.Enable)
  - `AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`
  - `AxJogFwd`/`AxJogRev` (level)
  - `AxTargetPos`/`AxVelocity` (DINT, units 0,01 mm and 0,01 mm/s)
- **Inputs from adapter, updated at scan start:**
  - `AxPowered`, `AxHomed`, `AxStandstill`
  - `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`
  - `AxActPos`
  - `LimitPosOK`/`LimitNegOK` (TRUE when the travel limit is not reached)

**Handshake contract** (PLCopen Part 1, adac5d8d5f77 pp.19–25): the application holds the `*Exec` command TRUE until Done, Error or Aborted is observed, then lowers the command for at least 1 scan before issuing the next command. Each command has a watchdog. Watchdog expiration latches Alarm.

`vendor_motion.md` in each template is **handwritten**, mapping the adapter to:

| Vendor | Instruction/block | Sources |
|---|---|---|
| PLCopen / CODESYS SoftMotion | MC_Power, MC_Reset, MC_Home, MC_Stop, MC_Halt, MC_MoveAbsolute/Relative/Velocity | adac5d8d5f77 pp.29–45, 80; `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md` (SM3_Basic 4.17) |
| Mitsubishi FX3U/FX5 | DSZR, ZRN, PLSV, DRVI, DRVA (level-held pulse commands, completion flags) | 42ccf0ec3a21 pp.549–563; 31932c6bc71b section 13.1 pp.~1017–1064 |
| Siemens S7-1200 | MC_* on PTO technology object | 2858fe1bb0a9 pp.531–540 |
| Veichi | VC basic ZRN/PLSV/DRVI/DRVA; VC5 EtherCAT MC_* | 8d9225e42bea pp.240–243; 55c9c3ae219d pp.43–64, 106–108 |
| Inovance | — | **motion/servo manual required – not yet in the library** |

The templates do not automatically assign M8029/M8329 flags, Y pulse outputs or pulses/mm. These values must be verified against the exact CPU and manual page when implementing the actual adapter.

## Template list

| Template | Function | Main invariant |
|---|---|---|
| [axis_power_reset](axis_power_reset/README.md) | Enable power and reset faults with handshake, timeout and failure count | Stop/fault removes power; reset only at standstill; no automatic re-enable |
| [axis_jog_manual](axis_jog_manual/README.md) | Hold-to-run forward/reverse jog, cross-interlock, speed clamp | No simultaneous directions; travel limit and soft limit inhibit |
| [axis_home_sequence](axis_home_sequence/README.md) | Homing, Homed latch, watchdog | No homing during fault/Stop; loss of travel limit permissive cancels homing |
| [axis_move_absolute_handshake](axis_move_absolute_handshake/README.md) | Select 1 of 4 absolute positions | Must be homed; position within soft limits; valid travel direction |
| [axis_soft_limits_guard](axis_soft_limits_guard/README.md) | Soft limits, out-of-range target inhibit, slow jog before homing | Soft limit exceeded while Busy ⇒ Stop + Alarm |
| [axis_stop_halt](axis_stop_halt/README.md) | Distinguish Halt and Stop, new Start, stop watchdog | Stop takes priority over Halt/Move; Stop timeout ⇒ Alarm and Enable lowered |
| [pulse_axis_scaling](pulse_axis_scaling/README.md) | Convert 0,01 mm ↔ pulses, mm/s → Hz, DRVA-style absolute target | Prevent DINT overflow; ConfigFault inhibits pulse output |
| [two_axis_pick_place](two_axis_pick_place/README.md) | X/Z gripper with 10 steps, timeout per step | X moves only when Z is in the safe zone and at standstill; no simultaneous MoveAbs commands; no automatic restart |

## General conventions

- Stop takes priority over all commands. Fault, StopOK FALSE or Enable FALSE lowers all motion commands. Absolute motion is inhibited until homed. No movement toward an active travel limit. No automatic restart after faults.
- E-Stop, STO and hard travel limit switches are independent hardware, outside the scope of the templates.
- Speed, limits, watchdog and Z safe zone are simulation parameters that must be adjusted for the actual mechanism.
- Edit only `program.ladder.json`, then run `python tools/ladder_ir.py export <json> --out <directory>`.

## Checks

```
python tools/evaluate_templates.py --group G07_motion
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G07_motion -Expected 8 -ReportPath tracking\template_xml_validation_g07.json
```

In addition to mutations selected by each workstream, this group underwent **systematic mutation testing**: remove each interlock contact in turn from every command coil. Every surviving mutation was killed by a test or documented as equivalent in `tracking/s40_review_sample.json`.

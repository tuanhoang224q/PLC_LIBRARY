# Sequential startup of three conveyor motors

`sequential_start` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use cases
Line of three conveyors in series, with material flow Motor1 → Motor2 → Motor3.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | NO Start pushbutton |
| StopOK | BOOL | Input | X001 | TRUE when the NC quick stop is healthy |
| Overload1OK | BOOL | Input | X002 | TRUE when the thermal overload relay is healthy |
| Overload2OK | BOOL | Input | X003 | TRUE when the thermal overload relay is healthy |
| Overload3OK | BOOL | Input | X004 | TRUE when the thermal overload relay is healthy |
| Motor3 | BOOL | Output | Y000 | contactor command |
| Motor2 | BOOL | Output | Y001 | contactor command |
| Motor1 | BOOL | Output | Y002 | contactor command |
| StartPulse | BOOL | Internal | M0 | Single-scan pulse |
| StartPrev | BOOL | Internal | M1 | Previous scan memory bit |
| Arm2 | BOOL | Internal | M2 | Motor2 run request |
| Arm1 | BOOL | Internal | M3 | Motor1 run request |
| Start2Timer | TON | Timer | T0 | TON 5000 ms |
| Start1Timer | TON | Timer | T1 | TON 5000 ms |

## Operation
- Press Start: Motor3 runs first, Motor2 after 5 s, and Motor1 after another 5 s. The Arm2/Arm1 signals retain the requests after Start is released.
- StopOK FALSE stops all motors in the same scan. Motor3 overload stops all three; Motor2 overload stops Motor2/Motor1; Motor1 overload stops only Motor1.
- After the protective devices recover, a new Start edge is required to start the stopped motors; timers for the canceled phases restart.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Generate a rising-edge pulse from the previous scan memory bit. |
| r2 | OUT StartPrev | `StartPB` | Update the memory bit after generating the pulse. |
| r3 | OUT Motor3 | `(StopOK AND Overload3OK AND (StartPulse OR Motor3))` | Run and latch the downstream conveyor. |
| r4 | OUT Arm2 | `(Motor3 AND Overload2OK AND (StartPulse OR Arm2))` | Retain the Motor2 request; cancel on loss of Motor3 or overload. |
| r5 | TON Start2Timer 5000 ms | `(Motor3 AND Arm2)` | Wait 5 s after the Motor3 command and Motor2 request. |
| r6 | OUT Motor2 | `(Motor3 AND Arm2 AND Start2Timer.Q)` | Run only when Motor3 is commanded to run and the timer has elapsed. |
| r7 | OUT Arm1 | `(Motor3 AND Overload2OK AND Overload1OK AND (StartPulse OR Arm1))` | Retain the Motor1 request; a Motor1/2/3 fault cancels the request. |
| r8 | TON Start1Timer 5000 ms | `(Motor2 AND Arm1)` | Wait 5 s after the Motor2 command and Motor1 request. |
| r9 | OUT Motor1 | `(Motor2 AND Arm1 AND Start1Timer.Q)` | Run only when Motor2 is commanded to run and the timer has elapsed. |

## Wiring and safety
- StopOK and the OverloadOK signals are wired from NC contacts; each thermal overload relay contact must de-energize the corresponding contactor coil through a hardwired circuit. Use hardwired cross-interlocks for loads that are hazardous when energized simultaneously.
- E-Stop is handled by an independent safety circuit. Quick stop in the template is a de-energization command in the current scan and does not guarantee mechanical stopping time.
- If actual downstream conveyor operation must be ensured, add contactor/speed feedback and interlocking according to the risk assessment. Do not use a fixed timer to confirm that all material has been cleared if speed/load varies.

## Assumptions
- Motor1 is at the feed end and Motor3 is at the downstream end; the output signals are run commands only, not contactor feedback.
- StopOK and Overload1OK/2OK/3OK are TRUE when healthy. The StartPB pushbutton uses a rising edge based on the previous scan memory bit; if Start is held through a fault or stop, release and press it again.
- Cold start is non-retentive; StartPB already TRUE at cold start is treated as a rising edge. If the machine requires prevention of startup on power-up, add a startup enable circuit and reset acknowledgement according to the risk assessment.
- TON preset is fixed at 5000 ms. The current model treats the first TRUE as t=0; Q is TRUE at observation 51 (50 scan intervals of 100 ms). The two milestones are exactly 5 s apart in the model; timing error on FX3U depends on the 100 ms tick and scan (p.102).
- E-Stop and safety functions must use an independent hardwired circuit/safety relay; FX3U addresses are examples only. Use actual run feedback, jam monitoring, and hardwired interlocks if required by the risk assessment.
- Motor1 overload stops only Motor1; Motor2 overload stops Motor2 and Motor1; Motor3 overload stops all motors. Healthy downstream conveyors may continue running; a new Start re-establishes requests for stopped conveyors.
- If an upstream fault is already present at Start, healthy downstream conveyors may still run; do not feed material onto a faulty conveyor.
- Profile does not support ET/CV, independent edges, or dynamic presets. FX3U can use SFC/STL for long sequences (42ccf0ec3a21 pp.97, 782), or a D preset (p.102). FX5 has FB TON/TON_10 (31932c6bc71b p.1393); Siemens S7-1200 uses IEC TON with a dedicated instance (2858fe1bb0a9 p.204).

## File

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | TIA Portal network description |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/sequential_start/program.ladder.json --out 30_templates/G02_timer_counter/sequential_start`

## Testing

7 scenarios, 1037 scans per model; invariants in every scan: `NOT (Motor1 AND NOT Motor2)`, `NOT (Motor2 AND NOT Motor3)`, `NOT (Motor3 AND NOT StopOK)`, `NOT (Motor3 AND NOT Overload3OK)`, `NOT (Motor2 AND NOT Overload2OK)`, `NOT (Motor1 AND NOT Overload1OK)`.
- Sequential startup at exactly 5 s and 10 s
- Motor2 overload while all three are running, keeping Motor3 running and requiring a new Start
- Loss of Motor3 while waiting for Motor2, with Start held through the fault
- Stop takes priority over simultaneous Start
- Motor1 overload keeps the two downstream conveyors running, with no automatic restart
- Motor3 overload at the 5 s mark prevents Motor2 startup
- Motor3 overload while all three are running stops all motors

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only sequential_start --no-report`.
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- SFC application example for sequential startup/shutdown of four motors in FX3 Programming Manual, 42ccf0ec3a21 p.782 (1-based PDF page). The sequence of three conveyors, protection, and contact/TON logic in the template are an internal design.
- FX3 Programming Manual, 42ccf0ec3a21 pp.100, 102, 185–193; p.97 on state relay/STL.
- FX5 Programming Manual, 31932c6bc71b tr.1393; Siemens S7-1200 System Manual, 2858fe1bb0a9 tr.204.

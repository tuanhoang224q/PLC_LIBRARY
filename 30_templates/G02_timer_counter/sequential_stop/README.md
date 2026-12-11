# Sequential shutdown of three conveyor motors to clear material

`sequential_stop` · phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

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
| StopReqPB | BOOL | Input | X005 | NO normal stop pushbutton |
| Motor3 | BOOL | Output | Y000 | contactor command |
| Motor2 | BOOL | Output | Y001 | contactor command |
| Motor1 | BOOL | Output | Y002 | contactor command |
| StartPulse | BOOL | Internal | M0 | Single-scan pulse |
| StartPrev | BOOL | Internal | M1 | Previous scan memory bit |
| Healthy | BOOL | Internal | M2 | All protective devices healthy |
| Drain | BOOL | Internal | M3 | Material clearing phase |
| Run | BOOL | Internal | M4 | Run request |
| Stop2Timer | TON | Timer | T0 | TON 5000 ms |
| Stop3Timer | TON | Timer | T1 | TON 5000 ms |
| Start2Timer | TON | Timer | T2 | TON 5000 ms |
| Start1Timer | TON | Timer | T3 | TON 5000 ms |

## Operation
- Start runs Motor3 → Motor2 → Motor1, at 5 s intervals.
- StopReqPB stops Motor1 immediately; Motor2 stops after 5 s; Motor3 stops after another 5 s. Drain latches when StopReqPB is released.
- StopOK or any OverloadOK being FALSE shuts down all three in the same scan, cancels Run/Drain and resets the timers. Once the fault clears, a new Start edge is required.
- If stopped during startup, motors that have yet to run must remain off during the drain phase.

## Rung (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Generate a rising-edge pulse from the previous scan memory bit. |
| r2 | OUT StartPrev | `StartPB` | Update the memory bit after generating the pulse. |
| r3 | OUT Healthy | `(StopOK AND Overload1OK AND Overload2OK AND Overload3OK)` | Loss of any protection signal shuts down all motors. |
| r4 | OUT Drain | `(Healthy AND Motor3 AND (StopReqPB OR Drain))` | Latch the drain request while Motor3 is running; read the Motor3 command from the previous scan. |
| r5 | OUT Run | `(Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3)))` | Normal stop takes priority; accept Start only when the line has stopped. |
| r6 | TON Stop2Timer 5000 ms | `Drain` | Wait 5 s from the normal stop request. |
| r7 | TON Stop3Timer 5000 ms | `(Drain AND Stop2Timer.Q)` | Wait another 5 s. |
| r8 | OUT Motor3 | `(Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q)))` | Keep Motor3 running until draining is complete; do not start it during the drain phase. |
| r9 | TON Start2Timer 5000 ms | `(Run AND Motor3)` | Wait 5 s before starting Motor2. |
| r10 | OUT Motor2 | `(Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q)))` | Keep Motor2 running for up to 5 s during draining. |
| r11 | TON Start1Timer 5000 ms | `(Run AND Motor2)` | Wait another 5 s before starting Motor1. |
| r12 | OUT Motor1 | `(Run AND Motor2 AND Start1Timer.Q)` | Stop material feed immediately when Run is lost. |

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
- StopReqPB TRUE is a normal stop (NO); StopOK FALSE or any overload causes a fast stop of all motors. Fast stop has absolute priority.
- If a stop is requested during partial startup, keep only the running motors on; Motor3 still drains for up to 10 s. Start during the drain phase is ignored; a new edge is required after a complete stop.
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

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/sequential_stop/program.ladder.json --out 30_templates/G02_timer_counter/sequential_stop`

## Testing

9 scenarios, 1680 scans per model; invariants for every scan: `NOT (Motor1 AND NOT Motor2)`, `NOT (Motor2 AND NOT Motor3)`, `NOT (Motor3 AND NOT StopOK)`, `NOT (Motor3 AND NOT Overload3OK)`, `NOT (Motor2 AND NOT Overload2OK)`, `NOT (Motor1 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload2OK)`, `NOT (Motor1 AND Drain)`, `NOT (Run AND Drain)`.
- Startup followed by a normal stop at the correct 5 s and 10 s intervals
- Immediate fast stop during draining
- Normal stop during startup without starting Motor2
- Start and StopReq simultaneously, with Start held while StopReq is released
- Start during the drain phase is ignored even if held through the stop
- Motor1 overload shuts down all motors during the drain phase
- Motor2 overload shuts down all motors during the drain phase
- Motor3 overload shuts down all motors during the drain phase
- Fast stop and Start simultaneously at cold start

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only sequential_stop --no-report`.
Not yet entered/compiled in GX Works, CODESYS, or TIA Portal, or run on a physical PLC.

## Sources
- SFC application example for sequential startup/shutdown of four motors in FX3 Programming Manual, 42ccf0ec3a21 p.782 (1-based PDF page). The sequence of three conveyors, protection, and contact/TON logic in the template are an internal design.
- FX3 Programming Manual, 42ccf0ec3a21 pp.100, 102, 185–193; p.97 on state relay/STL.
- FX5 Programming Manual, 31932c6bc71b tr.1393; Siemens S7-1200 System Manual, 2858fe1bb0a9 tr.204.

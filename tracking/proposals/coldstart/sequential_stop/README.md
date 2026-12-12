# Sequential stop of three conveyor motors for material clearing

`sequential_stop` · Phase 6.2 timer/counter group · profile `core_scan_v1` · status `software_checked`

## Use case
Three conveyors in series, with material moving from Motor1 → Motor2 → Motor3.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U | Notes |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | NO Start button |
| StopOK | BOOL | Input | X001 | TRUE when the NC fast-stop circuit is healthy |
| Overload1OK | BOOL | Input | X002 | TRUE when the thermal overload relay is healthy |
| Overload2OK | BOOL | Input | X003 | TRUE when the thermal overload relay is healthy |
| Overload3OK | BOOL | Input | X004 | TRUE when the thermal overload relay is healthy |
| StopReqPB | BOOL | Input | X005 | NO normal-stop button |
| Motor3 | BOOL | Output | Y000 | Contactor command |
| Motor2 | BOOL | Output | Y001 | Contactor command |
| Motor1 | BOOL | Output | Y002 | Contactor command |
| StartPulse | BOOL | Internal | M0 | One-scan pulse |
| StartPrev | BOOL | Internal | M1 | Previous-scan memory bit |
| Initialized | BOOL | Internal | M5 | FALSE before the first scan, set after sampling StartPB |
| Healthy | BOOL | Internal | M2 | All protection circuits healthy |
| Drain | BOOL | Internal | M3 | Material-clearing phase |
| Run | BOOL | Internal | M4 | Run request |
| Stop2Timer | TON | Timer | T0 | TON 5000 ms |
| Stop3Timer | TON | Timer | T1 | TON 5000 ms |
| Start2Timer | TON | Timer | T2 | TON 5000 ms |
| Start1Timer | TON | Timer | T3 | TON 5000 ms |

## Operation
- Start runs Motor3 → Motor2 → Motor1, with 5 s between starts.
- StopReqPB stops Motor1 immediately, Motor2 after 5 s, and Motor3 another 5 s later. Drain remains latched when StopReqPB is released.
- StopOK or any OverloadOK becoming FALSE stops all three in the same scan, cancels Run/Drain, and resets the timers. A new Start edge is required after the fault clears.
- If stopping during startup, motors that have not started must not turn on during the clearing phase.

## Rungs (Ladder-IR)

| Rung | Action | Condition / input | Notes |
|---|---|---|---|
| r1 | OUT StartPulse | (StartPB AND NOT StartPrev AND Initialized) | Blocks a false rising edge when Start is held during the first scan. |
| r2 | OUT StartPrev | `StartPB` | Updates the memory bit after generating the pulse. |
| r2_init | OUT Initialized | (StartPB OR NOT StartPB) | TRUE after r2 in the first scan and remains TRUE in subsequent scans; must be non-retentive. |
| r3 | OUT Healthy | `(StopOK AND Overload1OK AND Overload2OK AND Overload3OK)` | Any protection fault stops the entire system. |
| r4 | OUT Drain | `(Healthy AND Motor3 AND (StopReqPB OR Drain))` | Holds the clearing request while Motor3 is still running; reads the Motor3 command from the previous scan. |
| r5 | OUT Run | `(Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3)))` | Normal stop has priority; accepts Start only when the conveyor line is stopped. |
| r6 | TON Stop2Timer 5000 ms | `Drain` | Waits 5 s from the normal-stop request. |
| r7 | TON Stop3Timer 5000 ms | `(Drain AND Stop2Timer.Q)` | Waits another 5 s. |
| r8 | OUT Motor3 | `(Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q)))` | Keeps Motor3 running until clearing is complete; does not start it during the clearing phase. |
| r9 | TON Start2Timer 5000 ms | `(Run AND Motor3)` | Waits 5 s before starting Motor2. |
| r10 | OUT Motor2 | `(Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q)))` | Keeps Motor2 running for up to 5 s during clearing. |
| r11 | TON Start1Timer 5000 ms | `(Run AND Motor2)` | Waits another 5 s before starting Motor1. |
| r12 | OUT Motor1 | `(Run AND Motor2 AND Start1Timer.Q)` | Stops material feeding immediately when Run is lost. |

## Wiring and safety
- StopOK and the OverloadOK signals are wired from NC contacts; each thermal overload relay contact must interrupt its corresponding contactor coil through a hardwired circuit. Use hardwired interlocking for loads that would be hazardous if energized simultaneously.
- E-Stop is handled by an independent safety circuit. The fast stop in this example is a command to switch off in the current scan and does not guarantee a mechanical stopping time.
- If actual operation of downstream conveyors must be guaranteed, add contactor/speed feedback and interlocks based on a risk assessment. Do not use a fixed timer to confirm that all material has cleared if speed/load varies.

## Assumptions
- Motor1 is the material infeed and Motor3 is the downstream end; outputs are run commands, not contactor feedback.
- StopOK and Overload1OK/2OK/3OK are TRUE when healthy. StartPB uses a rising edge with a previous-scan memory bit; if Start is held through a fault or stop, it must be released and pressed again.
- Cold start is non-retentive, and Initialized and StartPrev are both FALSE. The first scan only samples StartPB and does not run even if StartPB is TRUE. Release and press it again to generate a rising edge. Verify memory configuration, STOP/RUN behavior, and output state on the target PLC.
- TON presets are fixed at 5000 ms. The current model treats the first TRUE call as t=0; Q becomes TRUE at observation 51 (50 intervals of 100 ms). The two timing points are exactly 5 s apart in the model; FX3U timing error depends on the 100 ms tick and scan (p.102).
- E-Stop and safety functions must use an independent hardwired circuit/safety relay; FX3U addresses are examples only. Use actual run feedback, jam monitoring, and hardwired interlocks if required by the risk assessment.
- StopReqPB TRUE is a normal stop (NO); StopOK FALSE or any overload causes a fast stop of the entire system. Fast stop has absolute priority.
- If a stop is requested during partial startup, only motors that are already running remain on; Motor3 continues clearing for up to 10 s. Start commands during the clearing phase are ignored, and a new rising edge is required after a complete stop.
- The profile does not support ET/CV, independent edges, or dynamic presets. FX3U can use SFC/STL for long sequences (42ccf0ec3a21 p.97, 782), or D presets (p.102). FX5 has TON/TON_10 FBs (31932c6bc71b p.1393); Siemens S7-1200 uses IEC TON with a separate instance (2858fe1bb0a9 p.204).

## Files

| File | Contents |
|---|---|
| program.ladder.json | Canonical Ladder-IR 1.0 source |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | FX3U mnemonics |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | TIA Portal network description |
| testcases.json | Scan scenarios and invariants |

Regenerate: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/sequential_stop/program.ladder.json --out 30_templates/G02_timer_counter/sequential_stop`

## Testing

9 scenarios, 1680 scans per model; invariants checked every scan: `NOT (Motor1 AND NOT Motor2)`, `NOT (Motor2 AND NOT Motor3)`, `NOT (Motor3 AND NOT StopOK)`, `NOT (Motor3 AND NOT Overload3OK)`, `NOT (Motor2 AND NOT Overload2OK)`, `NOT (Motor1 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload2OK)`, `NOT (Motor1 AND Drain)`, `NOT (Run AND Drain)`.
- Start, then normal stop at exactly 5 s and 10 s
- Fast stop while clearing is in progress
- Normal stop during startup does not start Motor2 additionally
- Start and StopReq simultaneously, with Start held while StopReq is released
- Start during the clearing phase is ignored, even if held through the stop
- Motor1 overload stops everything during the clearing phase
- Motor2 overload stops everything during the clearing phase
- Motor3 overload stops everything during the clearing phase
- Fast stop and Start simultaneously during cold start

Run: `python tools/evaluate_templates.py --group G02_timer_counter --only sequential_stop --no-report`.
Not yet imported/compiled in GX Works, CODESYS, or TIA Portal, and not run on a physical PLC.

## Sources
- Sequential start/stop SFC application example for four motors in the FX3 Programming Manual, 42ccf0ec3a21 p.782 (1-based PDF page). The three-conveyor sequence, protection, and contact/TON logic in this example are internal designs.
- FX3 Programming Manual, 42ccf0ec3a21 pp.100, 102, 185–193; p.97 on state relays/STL.
- FX5 Programming Manual, 31932c6bc71b p.1393; Siemens S7-1200 System Manual, 2858fe1bb0a9 p.204.

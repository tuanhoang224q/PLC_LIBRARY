# Alarm latch/seal-in, Ack, Reset and Silence

## Function

The four sources Src1–Src4 are independently filtered by Filter1–Filter4 (TON 300 ms) before latching Alarm1–Alarm4. Each new source generates New1–New4 and Unacked1–Unacked4. A rising edge of Ack acknowledges all alarms, but sources that appear in the same scan remain unacknowledged. A rising edge of Reset clears each alarm only when it has been acknowledged, the input is low and TON.Q is no longer set.

AlarmLamp flashes using two 500 ms TON timers BlinkOn/BlinkOff when any alarm is unacknowledged, stays steadily on when only acknowledged alarms remain and turns off when there are no alarms. Horn turns on for unacknowledged alarms; Silence turns the horn off; any new alarm turns the horn back on. Alarm1 and Alarm2 are trips, setting TripOK to FALSE and interrupting MachineRun. Only a new StartBtn edge after reset permits a restart; StopOK FALSE has stop priority.

Noise pulses shorter than 300 ms are not latched. Each flashing half-cycle is approximately 500 ms in the 100 ms tick model; the initial phase is off. There is no other timeout.

## I/O table and FX3U addresses

| Role | Variable | Address | Description |
|---|---|---|---|
| Input | Src1–Src4 | X000–X003 | Alarm sources, 1 and 2 are trips |
| Input | Ack, Reset, Silence, StartBtn | X004–X007 | Rising-edge pushbuttons |
| Input | StopOK | X010 | TRUE when healthy |
| Output | Alarm1–Alarm4 | Y000–Y003 | Latched alarm for each channel |
| Output | AlarmLamp, Horn, TripOK, MachineRun | Y004–Y007 | Lamp, horn, trip and run |
| Internal | New1–New4, Unacked1–Unacked4, PrevAlarm1–PrevAlarm4 | M0–M11 | Alarm edges and acknowledgment |
| Internal | AckPulse–StartPulse, PrevAck–PrevStart | M12–M19 | Pushbutton edges and scan memory |
| Internal | AnyAlarm, AnyUnacked, NewAlarm, HornMuted, BlinkPhase | M20–M24 | Aggregate states and flashing phase |
| TON | Filter1–Filter4, BlinkOn, BlinkOff | T0–T5 | 300 ms filtering, 500 ms flashing |

## Assumptions and safety invariants

Training/bench template, scan_ms 100 ms, inputs read each scan. Bits and timers are non-retentive according to cold_nonretentive. StopOK is TRUE when healthy. The E-Stop circuit and independent safety protection are out of scope. MachineRun may be TRUE only when StopOK and TripOK are TRUE, with no automatic restart after a trip. Rising-edge pushbuttons are assumed to have been debounced in hardware/HMI.

## Limitations and verification level

software_checked. Ladder-IR schema, ST export, FX3U IL, PLCopen XML, Siemens LAD description, scan model and mutation have been checked. Compilation in the IDE, operation on a real PLC and verification of connected devices have not been performed. Addresses are for bench use only.

## Verification commands

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/alarm_latch_ack/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/alarm_latch_ack/program.ladder.json --out 30_templates/G08_system/alarm_latch_ack
python tools/evaluate_templates.py --group G08_system --only alarm_latch_ack --no-report
python tools/mutate_templates.py --group G08_system --only alarm_latch_ack --targets "^(Alarm[1-4]|AlarmLamp|Horn|TripOK|MachineRun|AnyAlarm|AnyUnacked|NewAlarm|New[1-4]|AckPulse|ResetPulse|SilencePulse|StartPulse|BlinkPhase)$"
```

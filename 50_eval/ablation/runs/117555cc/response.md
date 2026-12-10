# T2 — Mitsubishi FX3U Pump Duty/Standby

## 1\. Canonical template

- **Template ID** pump\_duty\_standby
- **Directory** 30\_templates/G08\_system/pump\_duty\_standby/
- **Schema** 1.1
- **Profile** analog\_v1
- **Execution model** top\_to\_bottom\_immediate
- **Startup** cold\_nonretentive

program.ladder.json is the single editable source. The other files provide exported implementations and documentation.

### Relevant files

| File | Purpose |
| --- | --- |
| README.md | Template overview and limitations |
| vendor\_system.md | Hardware bindings and vendor configuration |
| program.ladder.json | Canonical Ladder representation |
| program.fx3u.il | Mitsubishi FX3U instruction-list export |
| program.st | Structured Text representation |
| program.plcopen.xml | PLCopen XML export |
| siemens\_lad.md | Siemens Ladder porting representation |
| testcases.json | Simulation test cases |

## 2\. Mitsubishi FX3U hardware bindings

### Inputs

| Symbol | Address | Function |
| --- | --- | --- |
| DemandRun | X000 | Pump demand |
| HighDemand | X001 | High-demand request |
| StopOK | X002 | Stop permissive |
| Fault1 | X003 | Pump 1 fault |
| Fault2 | X004 | Pump 2 fault |
| Running1 | X005 | Pump 1 running feedback |
| Running2 | X006 | Pump 2 running feedback |
| Reset | X007 | Fault reset |
| Pref1 | X010 | Prefer Pump 1 |
| Pref2 | X011 | Prefer Pump 2 |

### Outputs

| Symbol | Address | Function |
| --- | --- | --- |
| Pump1Cmd | Y000 | Pump 1 command |
| Pump2Cmd | Y001 | Pump 2 command |
| Alarm1 | Y002 | Pump 1 alarm |
| Alarm2 | Y003 | Pump 2 alarm |
| AllPumpsFailed | Y004 | Both pumps unavailable |
| PrefConflict | Y005 | Preference conflict |

### Internal relays

| Address | Symbol |
| --- | --- |
| M0 | StaggerHold |
| M1 | StaggerGap |
| M2 | StartReady |
| M3 | ResetRise |
| M4 | Lock1 |
| M5 | Lock2 |
| M6 | DemandRise |
| M7 | NewCycle |
| M8 | AutoNewCycle |
| M9 | RequestActive |
| M10 | ActiveDuty2 |
| M11 | NextDuty2 |
| M12 | Desired1 |
| M13 | Desired2 |
| M14 | Pump1NewStart |
| M15 | Pump2NewStart |
| M16 | PrevPump1Cmd |
| M17 | PrevPump2Cmd |
| M18 | PrevDemand |
| M19 | PrevReset |

### Timers

| Address | Symbol | Preset | Purpose |
| --- | --- | --: | --- |
| T0 | Feedback1Timer | K30 | Pump 1 feedback timeout |
| T1 | Feedback2Timer | K30 | Pump 2 feedback timeout |
| T2 | StaggerTimer | K50 | Start staggering |

**Addressing constraint**

Mitsubishi FX3U uses octal numbering for X/Y devices. Consequently, X007 is followed by X010. Do not interpret these addresses as decimal sequences.

M and T devices use their respective device numbering conventions.

Check the physical I/O capacity before assigning these bindings. For example, FX3U-32M provides 16 inputs and 16 outputs, while FX3U-16M provides only 8 inputs.

Source 42ccf0ec3a21, pp. 90–93.

## 3\. Native FX3U control behavior

### 3.1 Automatic duty alternation

The template maintains the next duty selection internally.

- First accepted automatic cycle selects Pump 1.
- Next accepted automatic cycle selects Pump 2.
- Subsequent cycles alternate between the two.
- A new cycle requires a rising edge of DemandRun.
- The cycle is accepted only when StopOK is TRUE and there is no preference conflict.

The automatic alternation state is maintained through M10 and M11.

### 3.2 Preference inputs

Two preference inputs are provided.

- Pref1 selects Pump 1 as duty.
- Pref2 selects Pump 2 as duty.
- Both TRUE activate PrefConflict and inhibit operation.
- Preference selection does not advance the automatic alternation sequence.

### 3.3 High-demand operation

When HighDemand becomes TRUE:

1. Start the selected duty pump.
2. Start the supplemental pump after the staggering interval.
3. Both pumps operate while high demand remains active and both are available.

When HighDemand becomes FALSE, the supplemental pump command is removed immediately.

### 3.4 Feedback timeout

Each pump has an independent feedback timer.

The monitoring condition is:

```
Pump1Cmd AND NOT Running1
Pump2Cmd AND NOT Running2
```

The corresponding timer starts when a pump is commanded but its running feedback is absent.

After 3 seconds:

- The corresponding lockout is activated.
- The alarm is activated.
- The failed pump command is removed.
- The other healthy pump can take over.

### 3.5 Fault lockout and failover

Internal lockout bits:

```
M4 = Lock1
M5 = Lock2
```

The fault input or corresponding feedback timeout activates the lockout.

If one pump fails, the healthy pump becomes available for duty operation.

If both pumps are locked:

```
Y004 = AllPumpsFailed
```

The template does not implement automatic recovery when both pumps fail.

### 3.6 Edge-qualified reset

Reset uses a rising-edge detector.

The reset operation clears an individual lockout only when:

- Its corresponding Fault input is FALSE.
- Its feedback timeout condition is FALSE.
- A new rising edge of Reset is detected.

Holding Reset HIGH while a fault remains active does not automatically clear the lockout when the fault disappears.

### 3.7 Stop behavior

The request is cancelled when any of these conditions occurs:

- DemandRun becomes FALSE.
- StopOK becomes FALSE.
- Preference conflict becomes active.

Releasing StopOK alone does not restart the pumps.

DemandRun must return LOW and subsequently produce another rising edge.

### 3.8 Start staggering

The common stagger timer is T2.

```
OUT T2 K50
```

A new pump command rising edge starts the staggering interval.

The supplemental pump waits for the 5-second interval before starting.

M0 and M1 implement the stagger hold and timer-reset gap behavior.

The actual interval can exceed five seconds by a few PLC scans because the timer reset and restart are scan-dependent.

If failover happens during the stagger interval, duty selection transfers immediately. The supplemental pump still respects the remaining staggering interval.

## 4\. FX3U timer interpretation

The FX3U timer ranges are important when interpreting the native IL program.

| Timer range | Time base | Characteristics |
| --- | --- | --- |
| T0–T191 | 100 ms | Standard timers |
| T192–T199 | Routine timer | Special timer range |
| T200–T245 | 10 ms | Standard timers |
| T246–T249 | 1 ms | Accumulating timers |
| T250–T255 | 100 ms | Accumulating timers |

Source 42ccf0ec3a21, pp. 90, 100–102.

### Actual program presets

```
OUT T0 K30
OUT T1 K30
OUT T2 K50
```

Calculation:

- T0 = 30 × 100 ms = 3 seconds.
- T1 = 30 × 100 ms = 3 seconds.
- T2 = 50 × 100 ms = 5 seconds.

All three timers use the FX3U 100 ms timer range.

## 5\. Standard IEC TON interface

The IEC 61131-3 TON interface is:

| Parameter | Type | Direction | Description |
| --- | --- | --- | --- |
| IN | BOOL | Input | Timer enable |
| PT | TIME | Input | Preset time |
| Q | BOOL | Output | Timer completion |
| ET | TIME | Output | Elapsed time |

Source 63b123cc9026, pp. 40–41.

### Template ST implementation

The template uses three TON instances.

| Instance | PT | Consumed output |
| --- | --: | --- |
| Feedback1Timer | T#3000ms | Q |
| Feedback2Timer | T#3000ms | Q |
| StaggerTimer | T#5000ms | Q |

**Important distinction**

ET is an available standard IEC TON output.

However, this template consumes only Q from each TON instance. ET is not used by the sample's control logic.

## 6\. Cross-vendor implementation notes

### 6.1 Mitsubishi FX5

FX5 requires checking timer instruction semantics and device compatibility.

Relevant instructions include:

```
OUT
OUTH
OUTHS
```

FX5 timer behavior must be checked against the target CPU and applicable timer instruction.

The conversion should account for:

- Timer time base.
- Standard versus accumulating behavior.
- ST timer implementation.
- Latch and retention configuration.
- Device availability.

Sources:

- 31932c6bc71b, pp. 55–56.
- 6ea6d6739f2f, pp. 62–68.
- 6ea6d6739f2f, pp. 129–131.

### 6.2 Siemens S7-1200

Siemens uses byte-based addressing.

Examples:

| Device | Siemens addressing example |
| --- | --- |
| Input bit | I0.0 |
| Output bit | Q0.0 |
| Memory bit | M10.3 |
| Data block bit | DB1.DBX0.0 |
| Input word | IW0 |
| Output word | QW0 |

In SCL, absolute addressing requires %.

Example:

```
%I0.0
%Q0.0
%M10.3
```

Physical I/O mapping must be verified against the actual CPU and module Device Configuration.

Source 2858fe1bb0a9, pp. 88–95.

**Timer implementation**

Siemens S7-1200 IEC timers use an IEC\_Timer structure stored in a DB.

The timer supports:

- IN
- PT
- Q
- ET

The documented timer structure occupies 16 bytes per timer.

Direct DB access can result in updates within a scan. Using output tags provides more consistent scan-level values.

Sources 2858fe1bb0a9, pp. 201–206.

Retention also depends on CPU and project configuration. Source 2858fe1bb0a9, p. 82.

### 6.3 CODESYS / IEC 61131-3

Recommended implementation characteristics:

- Use symbolic I/O mappings.
- Instantiate three independent TON blocks.
- Call each timer instance once per cyclic task scan.
- Preserve edge-detection history between scans.
- Configure cold, nonretentive startup to reproduce the template behavior.
- Verify the installed library declarations and runtime behavior.

Standard IEC TON interface:

```
TON(
    IN := TimerEnable,
    PT := T#3s
);
```

The actual I/O addresses, runtime configuration, library declaration and retention behavior must be checked in the target CODESYS project.

IEC interface reference 63b123cc9026, pp. 40–41.

PLCopen and CODESYS SoftMotion equivalence should not be assumed when extending this template with motion functionality.

## 7\. Verification status and limitations

The template README reports:

- Software checked.
- Simulation performed.
- Export formats checked.

The sample has not been imported and built in the Mitsubishi, Siemens or CODESYS IDEs, and has not been tested on physical PLC hardware.

Additional engineering requirements for a real pump installation include:

- Independent emergency-stop circuitry.
- Motor overload protection.
- Dry-run protection.
- Electrical interlocks.
- Appropriate contactor feedback and protection.

The sample does not implement PID pressure or level control, welded-contactor detection, or inrush-current measurement.

## 8\. Source references

| doc\_id | Pages | Subject |
| --- | --- | --- |
| 42ccf0ec3a21 | 90–93 | FX3U addressing and hardware |
| 42ccf0ec3a21 | 100–102 | FX3U timer ranges and behavior |
| 63b123cc9026 | 40–41 | IEC TON interface |
| 31932c6bc71b | 55–56 | FX5 instruction index |
| 6ea6d6739f2f | 62–68 | FX5 timer conversion |
| 6ea6d6739f2f | 129–131 | FX5 latch and retention |
| 2858fe1bb0a9 | 82 | Siemens retention |
| 2858fe1bb0a9 | 88–95 | Siemens addressing |
| 2858fe1bb0a9 | 201–206 | Siemens IEC timers |

**Retrieval note:** The repository MCP list\_sources attempt returned KeyError: 'groups'. The subsequent template lookup failed because tracking/templates\_done.csv was missing. The findings above use the repository template records and source documents already inspected. The MCP source-discovery step therefore remains unverified.
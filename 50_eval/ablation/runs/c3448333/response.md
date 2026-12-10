# PLC\_LIBRARY – Configuration C – Task T2

## 1\. Canonical template

**Canonical Template ID** — pump\_duty\_standby

Location

```
30_templates/G08_system/pump_duty_standby/
```

Template metadata

| Property | Value |
| --- | --- |
| Template ID | pump\_duty\_standby |
| Schema version | 1.1 |
| Profile | analog\_v1 |
| Execution model | top\_to\_bottom\_immediate |
| Startup | cold\_nonretentive |
| Variables | 39 |
| Ladder rungs | 39 (r01–r39) |
| Target | Mitsubishi FX3U |

### Relevant files

| File | Purpose |
| --- | --- |
| program.ladder.json | Canonical editable source and logic representation |
| README.md | I/O mapping, behavior, assumptions and verification status |
| program.fx3u.il | Native Mitsubishi FX3U instruction-list export |
| program.st | CODESYS Standard profile ST reference |
| program.plcopen.xml | IEC/PLCopen representation |
| siemens\_lad.md | Siemens TIA Portal network-by-network implementation description |
| vendor\_system.md | Cross-vendor implementation and porting notes |
| testcases.json | Simulation cases and behavioral invariants |

The generated representations originate from program.ladder.json.

* * *

## 2\. Mitsubishi FX3U I/O mapping

### Digital inputs

| Address | Symbol | Function |
| --- | --- | --- |
| X000 | DemandRun | Pump system run demand |
| X001 | HighDemand | Request both pumps |
| X002 | StopOK | Stop permissive |
| X003 | Fault1 | Pump 1 external fault |
| X004 | Fault2 | Pump 2 external fault |
| X005 | Running1 | Pump 1 running feedback |
| X006 | Running2 | Pump 2 running feedback |
| X007 | Reset | Fault reset |
| X010 | Pref1 | Prefer Pump 1 |
| X011 | Pref2 | Prefer Pump 2 |

### Digital outputs

| Address | Symbol | Function |
| --- | --- | --- |
| Y000 | Pump1Cmd | Pump 1 run command |
| Y001 | Pump2Cmd | Pump 2 run command |
| Y002 | Alarm1 | Pump 1 alarm |
| Y003 | Alarm2 | Pump 2 alarm |
| Y004 | AllPumpsFailed | Both pumps unavailable |
| Y005 | PrefConflict | Conflicting preferences |

**Addressing constraint**

Mitsubishi FX3U uses octal numbering for X/Y devices.

The available physical I/O depends on the CPU model.

| CPU model | Available base inputs | Available base outputs |
| --- | --- | --- |
| FX3U-16M | X000–X007 | Y000–Y007 |
| FX3U-32M | X000–X017 | Y000–Y017 |
| FX3U-48M | X000–X027 | Y000–Y027 |
| FX3U-64M | X000–X037 | Y000–Y037 |
| FX3U-80M | X000–X047 | Y000–Y047 |
| FX3U-128M | X000–X077 | Y000–Y077 |

The template requires X010 and X011. Consequently, an FX3U-16M without suitable expansion cannot accommodate all its inputs.

Expansion I/O allocation must also be checked against the actual hardware configuration.

Source — doc\_id=42ccf0ec3a21, pp. 92–93.

* * *

## 3\. Internal memory mapping

The template uses decimal M addresses M0–M19.

| Address | Symbol | Function |
| --- | --- | --- |
| M0 | StaggerHold | Start staggering timer enable |
| M1 | StaggerGap | Additional scan gap |
| M2 | StartReady | Permission to start another pump |
| M3 | ResetRise | Reset rising-edge detection |
| M4 | Lock1 | Pump 1 fault lockout |
| M5 | Lock2 | Pump 2 fault lockout |
| M6 | DemandRise | Demand rising-edge detection |
| M7 | NewCycle | Accepted new operating cycle |
| M8 | AutoNewCycle | Automatic alternation cycle |
| M9 | RequestActive | Active operating request |
| M10 | ActiveDuty2 | Pump 2 is current duty pump |
| M11 | NextDuty2 | Next automatic duty selection |
| M12 | Desired1 | Pump 1 requested |
| M13 | Desired2 | Pump 2 requested |
| M14 | Pump1NewStart | Pump 1 new-start detection |
| M15 | Pump2NewStart | Pump 2 new-start detection |
| M16 | PrevPump1Cmd | Previous Pump 1 command state |
| M17 | PrevPump2Cmd | Previous Pump 2 command state |
| M18 | PrevDemand | Previous demand state |
| M19 | PrevReset | Previous reset state |

### Mitsubishi memory constraints

For FX3U:

- M0–M499 are general-purpose auxiliary relays, normally non-latched but configurable.
- M500–M1023 are normally latched, with parameter-dependent configuration.
- M1024–M7679 are latched devices.

The template uses M8002 for initial-scan initialization and clears its internal operating state.

The actual PLC latch parameters must be checked to ensure the intended cold, non-retentive startup behavior.

Source — doc\_id=42ccf0ec3a21, pp. 95–96.

* * *

## 4\. Automatic duty/standby operation

The implementation follows these rules.

### Automatic alternation

1. The first accepted automatic cycle selects Pump 1.
2. The next accepted automatic cycle selects Pump 2.
3. Subsequent accepted automatic cycles alternate between the pumps.
4. Alternation occurs on an accepted DemandRun rising edge.

A cycle is accepted only when:

```
DemandRun rising edge
AND StopOK
AND NOT PrefConflict
```

A preference-selected cycle does not advance the automatic alternation pointer.

### Preference inputs

| Pref1 | Pref2 | Result |
| --- | --- | --- |
| FALSE | FALSE | Automatic duty selection |
| TRUE | FALSE | Pump 1 preferred |
| FALSE | TRUE | Pump 2 preferred |
| TRUE | TRUE | Preference conflict |

When both preference inputs are active, PrefConflict becomes TRUE and the operating request is inhibited or cancelled.

### High-demand operation

When HighDemand becomes TRUE:

- Both healthy and unlocked pumps are requested.
- The current duty pump starts first.
- The second pump waits for the common staggering interval.
- When HighDemand returns FALSE, the supplementary pump command is removed immediately.

The duty pump continues operating while the main operating request remains valid.

### Stop behavior

The operating request is cancelled when any of these conditions occurs:

- DemandRun = FALSE
- StopOK = FALSE
- PrefConflict = TRUE

Restoring StopOK alone does not automatically restart the pumps.

A new DemandRun falling edge followed by a rising edge is required to initiate another cycle.

### Feedback timeout and fault lockout

Each pump has an independent feedback timer.

| Pump | Timer | Timeout |
| --- | --- | --- |
| Pump 1 | T0 | 3 seconds |
| Pump 2 | T1 | 3 seconds |

The timer runs when:

```
PumpNCmd = TRUE
AND RunningN = FALSE
```

If the external fault input becomes TRUE or the feedback timer expires:

1. The corresponding LockN is latched.
2. The corresponding alarm is activated.
3. The affected pump command is removed.
4. The locked pump is excluded from subsequent selection.

If one pump becomes locked, ActiveDuty2 changes to select the healthy pump in the same scan.

The replacement pump remains subject to any outstanding start-staggering requirement.

If both pumps are locked, AllPumpsFailed becomes TRUE.

### Edge-qualified reset

Reset requires a rising edge.

```
ResetRise = Reset AND NOT PrevReset
```

A pump lockout can only be cleared when:

```
ResetRise
AND NOT FaultN
AND NOT FeedbackTimer.Q
```

Holding Reset continuously while the external fault remains active does not clear the lockout after the fault disappears.

The operator must release Reset and generate a new rising edge.

### Start staggering

The common staggering timer is T2.

- Timer preset is 5 seconds.
- A new pump command rising edge initiates the staggering interval.
- StartReady remains inhibited until the timer completes.
- An additional scan gap is used before permitting the next start.
- Two pump command rising edges cannot occur in the same scan.

The actual interval can exceed five seconds by several scans.

The simulation uses a 100 ms scan interval.

The detailed logic and assumptions are documented in README.md, program.ladder.json and testcases.json.

* * *

## 5\. Native Mitsubishi FX3U timer implementation

The native FX3U IL export uses:

```
OUT T0 K30
OUT T1 K30
OUT T2 K50
```

### Timer mapping

| Device | Purpose | Operand | Time base | Effective preset |
| --- | --- | --- | --- | --- |
| T0 | Pump 1 feedback timeout | K30 | 100 ms | 3 seconds |
| T1 | Pump 2 feedback timeout | K30 | 100 ms | 3 seconds |
| T2 | Start staggering | K50 | 100 ms | 5 seconds |

For FX3U, the relevant timer ranges are:

| Timer range | Time base |
| --- | --- |
| T0–T199 | 100 ms |
| T200–T245 | 10 ms |
| T246–T249 | 1 ms, retentive |
| T250–T255 | 100 ms, retentive |
| T256–T511 | 1 ms |

Sources — doc\_id=42ccf0ec3a21, pp. 100–103.

**Important distinction**

Mitsubishi native timers use device addresses and native instructions such as OUT T0 K30.

They are not directly equivalent to an IEC function block interface.

Timer execution and scan-cycle placement affect actual timing accuracy. The Mitsubishi manual documents the timer update behavior and scan-related timing effects.

* * *

## 6\. Standard IEC TON interface

The standard IEC TON interface is:

| Parameter | Data type | Direction |
| --- | --- | --- |
| IN | BOOL | Input |
| PT | TIME | Input |
| Q | BOOL | Output |
| ET | TIME | Output |

TON operation:

- IN = TRUE starts timing.
- When elapsed time reaches PT, Q becomes TRUE.
- When IN = FALSE, the timer resets.
- ET provides elapsed time.

Source — doc\_id=63b123cc9026, pp. 40–41.

### Actual usage in the template

program.st contains three TON instances.

```
Feedback1Timer(
    IN := Pump1Cmd AND NOT Running1,
    PT := T#3000ms
);

Feedback2Timer(
    IN := Pump2Cmd AND NOT Running2,
    PT := T#3000ms
);

StaggerTimer(
    IN := StaggerHold,
    PT := T#5000ms
);
```

The implementation reads the .Q outputs.

**ET is an available standard TON output, but the sample does not consume ET.**

This distinction matters when porting the logic to other IEC environments.

* * *

## 7\. Cross-vendor implementation notes

### A. Mitsubishi FX5

Relevant sources:

- doc\_id=31932c6bc71b, pp. 55–56.
- doc\_id=6ea6d6739f2f, pp. 62–65, 129–131.

FX5 instruction documentation lists:

- OUT
- OUT T
- OUTH T
- OUTHS T
- SET
- RST
- PLS
- PLF
- ALT
- ALTP
- MEP
- MEF

For FX5U timer implementation:

| Instruction | Time base |
| --- | --- |
| OUT T | 100 ms |
| OUTH T | 10 ms |
| OUTHS T | 1 ms |

Additional considerations:

- T resets its current value when its coil turns OFF.
- ST provides retentive timer behavior.
- Timer coils must execute exactly once per scan.
- Routine timer configuration is a CPU parameter, with the documented default being Not use.
- FX5U latch ranges and VAR\_GLOBAL RETAIN configuration require verification in GX Works3.

FX5S and FX5UJ can have different device ranges.

**Porting recommendation**

Recreate the three timers using the appropriate FX5 instructions after checking the target CPU configuration.

Verify physical I/O allocation, internal relay retention, timer configuration and GX Works3 compilation.

Do not assume FX3U addresses transfer unchanged to FX5.

### B. Siemens S7-1200

Source — doc\_id=2858fe1bb0a9.

Relevant pages:

| Topic | Pages |
| --- | --- |
| CPU and I/O configuration | 25–28 |
| Retentive memory configuration | 81–83 |
| Process image and I/Q addressing | 89–91 |
| IEC TON implementation | 201–206 |

Siemens uses:

- I for process inputs.
- Q for process outputs.
- M for internal memory.
- IEC TON instances with associated instance DBs.

Example SCL call:

```
"IEC_Timer_0_DB".TON(
    IN := Pump1Cmd AND NOT Running1,
    PT := T#3000ms,
    Q => Feedback1_Q,
    ET => Feedback1_ET
);
```

The Siemens TON interface also provides:

```
IN  : BOOL
PT  : TIME
Q   : BOOL
ET  : TIME
```

Important implementation details:

1. Each timer uses an IEC timer DB structure.
2. The documented timer structure occupies 16 bytes.
3. Execute the timer instruction consistently in the cyclic program.
4. Use connected Q/ET output variables.
5. Do not directly manipulate timer DB members as a substitute for the timer instruction.
6. Each timer DB should be associated with one timer instruction.
7. Retention behavior depends on the DB configuration.

The template uses cold non-retentive startup, so Siemens DB retention and initialization must match that requirement.

I/O addresses must be assigned according to the actual CPU and module configuration in TIA Portal.

Use symbolic PLC tags to map the original signals.

FX3U X/Y/M/T addresses must not be copied directly into Siemens I/Q/M or timer structures.

### C. CODESYS / IEC 61131-3

Relevant files:

```
program.st
program.plcopen.xml
```

The ST reference uses the CODESYS Standard profile and symbolic I/O variables.

Implementation considerations:

- Use IEC TON instances for feedback timeouts and start staggering.
- Maintain the same IN, PT, Q, ET semantics.
- Execute each TON instance once per program scan.
- Map physical inputs and outputs through the CODESYS device configuration.
- Verify runtime timer resolution and scheduling behavior.
- Verify persistence and startup initialization for the selected target.

The repository contains no CODESYS runtime-specific manual establishing a universal physical address mapping or persistence configuration.

Therefore, exact I/O mapping and runtime behavior require verification against the selected CODESYS device and runtime.

There is no established direct mapping from FX3U X/Y/M/T devices to CODESYS physical addresses.

* * *

## 8\. Verification status

The template README reports:

| Verification level | Status |
| --- | --- |
| source\_checked | Source manuals inspected |
| software\_checked | Yes |
| simulated | Yes |
| IDE\_compiled | Not verified |
| hardware\_tested | Not verified |

The repository reports that its generated representations were compared using repository tooling.

The following limitations remain:

- program.fx3u.il has not been verified through GX Works compilation.
- program.st has not been verified through a CODESYS build.
- siemens\_lad.md is a network-by-network implementation description, not an importable TIA Portal project.
- No physical PLC hardware test is documented.

The repository MCP list\_sources call encountered an implementation error:

```
KeyError: 'groups'
tools/mcp_server.py:187
```

The failure occurred while accessing \_templates.get\_template(limit=1)\['groups'\].

Consequently, the repository MCP discovery did not complete. The relevant structured records, template files and processed source texts were inspected directly as a fallback.

* * *

## 9\. Source reference list

| doc\_id | Source | Relevant PDF pages |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3S/FX3G/FX3GC/FX3U/FX3UC Programming Manual | 90–103 |
| 42ccf0ec3a21 | Mitsubishi instruction reference | 185–198, 202–203, 413–414 |
| 31932c6bc71b | Mitsubishi FX5 Sequence Instruction Manual | 55–56 |
| 6ea6d6739f2f | Mitsubishi FX5U Device Manual | 62–65, 129–131 |
| 2858fe1bb0a9 | Siemens SIMATIC S7-1200 System Manual V4.6 | 25–28, 81–83, 89–91, 201–206 |
| 63b123cc9026 | IEC 61131-3 | 40–41 |

**Final identification**

The canonical sample is pump\_duty\_standby, located in 30\_templates/G08\_system/pump\_duty\_standby/.

Its primary implementation is the 39-rung program.ladder.json, with a Mitsubishi FX3U IL export, IEC ST reference, PLCopen XML representation and Siemens implementation notes.

The implementation covers automatic duty alternation, preference selection, high-demand operation, feedback timeout, fault lockout, failover, edge-qualified reset and staggered pump starting.
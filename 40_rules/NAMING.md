# Naming conventions

Verification level of the rule set: at most **software_checked**. See [README](README.md) for priority and scope.

## N-01 — Valid identifier

- **Level:** MUST
- **Rule:** Use ASCII letters, digits and underscores; start with a letter or underscore, check for duplicates case-insensitively; avoid target keywords.
- **Rationale:** IEC specifies identifiers and case insensitivity.
- **Source:** 63b123cc9026, PDF p. 6
- **Check:** manual — Compare declarations against vendor keywords

## N-02 — Role-based naming

- **Level:** SHOULD
- **Rule:** Use PascalCase to describe functions; input such as StartPB, StopOK, output such as RunLamp, internal such as MasterEnable. The I_/Q_ prefixes are optional because role and bindings distinguish I/O.
- **Rationale:** Maintain compatibility with existing naming conventions.
- **Source:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Check:** manual — Appropriate names and role

## N-03 — Status suffixes

- **Level:** MUST
- **Rule:** OK means a healthy/valid condition is TRUE; Fault/Alarm means a fault is TRUE. Req/Cmd indicates a request/command rather than feedback; specify level or pulse.
- **Rationale:** Prevent polarity reversal and confusion between commands and feedback.
- **Source:** repo_convention — [G05_comm/slave_command_handshake](../30_templates/G05_comm/slave_command_handshake/README.md)
- **Check:** manual — I/O table and handshake contract

## N-04 — Timer and counter names based on function

- **Level:** SHOULD
- **Rule:** Name instances by function: FillTimer, Watchdog, Count, Attempts; prefer clearer names over T0/C0 in symbolic logic.
- **Rationale:** Each instance has its own state and is easy to trace.
- **Source:** repo_convention — [G02_timer_counter/jam_watchdog](../30_templates/G02_timer_counter/jam_watchdog/README.md)
- **Check:** manual — Instance names and functions

## N-05 — Consistent edge memory naming

- **Level:** SHOULD
- **Rule:** Choose either PrevStart or StartPrev throughout the project; use StartPulse/StartEdge for pulses; do not mix both conventions for the same signal.
- **Rationale:** Easily distinguish the previous state from the current pulse.
- **Source:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Check:** manual — Review edge pair names

## N-06 — Unique POU names

- **Level:** MUST
- **Rule:** Name each program/function/FB according to its responsibility and declare its type and instance clearly; for IR, retain snake_case template ids and follow the symbol naming conventions above.
- **Rationale:** Each POU has its own declaration section and type.
- **Source:** 63b123cc9026, PDF page 16
- **Check:** manual — Check POU and instance names

## N-07 — Symbol and address mapping

- **Level:** MUST
- **Rule:** Separate logical names from physical addresses, create a table of symbols, roles, types, addresses, polarity, and units; check for duplicates and occupied words.
- **Rationale:** IEC supports symbolic variables and direct representation.
- **Source:** 63b123cc9026, PDF page 14
- **Check:** manual — I/O table and module configuration

## N-08 — Correct addresses for the target

- **Level:** MUST
- **Rule:** FX3U/FX5 use CPU-specific device conventions; S7-1200 uses I/Q/M/DB with byte.bit or tags; CODESYS assigns devices through configuration. Do not infer actual addresses from templates.
- **Rationale:** Each target has different I/O assignment and storage areas.
- **Source:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Check:** manual — Cross-check vendor_project.md and map_address

## Actual statistics

Count variable declarations in 82 `program.ladder.json` files (31 core, 51 analog, including 6 conformance templates). Each declaration in a program is counted once. 2.300 declarations: 2.296 start with an uppercase letter, with 4 remaining cases. 170 TON and 11 CTU. Prefix styles are inconsistent: the new convention is a recommendation only, and existing template names are retained.

| Role | Declaration count | Common names (count) | OK | Fault | Req | Cmd |
|---|---:|---|---:|---:|---:|---:|
| input | 694 | StopOK 49, Enable 37, StartPB 21, ResetPB 20 | 132 | 13 | 18 | 10 |
| output | 521 | Alarm 22, RunLamp 7, AlarmLamp 7, DrvRun 7 | 2 | 25 | 8 | 9 |
| internal | 904 | StartPulse 16, PrevReset 15, StartPrev 14 | 20 | 14 | 5 | 7 |
| instance | 181 | Watchdog 5, DrainTimer 4, TickTimer 3 | 0 | 0 | 0 | 0 |

### Illustrative mapping table

Source repo_convention: [motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md), [vendor_project](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/vendor_project.md). The FX3U column is taken from the motor_start_stop template bindings; the other columns are illustrative proposals requiring hardware confirmation and further design, with no source for specific addresses. FX3U X/Y use octal addressing, verify the FX5 model; S7 uses byte.bit; CODESYS addresses depend on the device, using I/O mapping.

| Symbol | Role / type | FX3U | FX5 (example) | S7-1200 (example) | CODESYS |
|---|---|---|---|---|---|
| StartPB | input BOOL NO | X000 | X0 | %I0.0 | StartPB → channel input |
| StopOK | input BOOL NC healthy | X001 | X1 | %I0.1 | StopOK → channel input |
| OverloadOK | input BOOL healthy | X002 | X2 | %I0.2 | OverloadOK → channel input |
| KM | output BOOL | Y000 | Y0 | %Q0.0 | KM → channel output |
| RunLamp | output BOOL | Y001 | Y1 | %Q0.1 | RunLamp → channel output |
| TripLamp | output BOOL | Y002 | Y2 | %Q0.2 | TripLamp → channel output |
| MasterEnable | internal BOOL | M0 (example) | M0 (example) | %M0.0 (example) | Internal BOOL variable |
| FillTimer | instance TON | T0 (example) | T0 (example) | IEC TON instance DB | TON instance |

Check system/clock memory areas, latch, timer time base, radix, and occupied words. Veichi VC1/VC1S X/Y use octal addressing according to 8d9225e42bea, PDF 27; consult the target-specific memory area table. Do not map HMI to physical inputs.

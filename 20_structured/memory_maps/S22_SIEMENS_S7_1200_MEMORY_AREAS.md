# S22 · Siemens S7-1200 Memory Areas

The Siemens source is SIMATIC S7-1200 System Manual V4.6, doc_id `2858fe1bb0a9`. Page numbers below refer to PDF pages.

## Memory Areas and Address Ranges

| Area | Meaning and access | Byte range or capacity | Force | Retentive | Source |
| --- | --- | --- | --- | --- | --- |
| `I` | Process image input. Readable/writable from the program, typically used for reading. | 0–1023 on all five CPUs | No | No | `2858fe1bb0a9` pp.26, 87–89 |
| `Q` | Process image output. Readable/writable from the program. | 0–1023 on all five CPUs | No | No | `2858fe1bb0a9` pp.26, 87–90 |
| `I_:P` | Immediate read, reads physical inputs only; the process image copy remains unchanged. | 0–1023 is the tool's lookup range. Actual points depend on Device Configuration. | Yes | No | `2858fe1bb0a9` pp.26, 62, 87–89, 91 |
| `Q_:P` | Immediate write, writes physical outputs only. It also updates the Q process image if the point is configured in the process image. | 0–1023 is the tool's lookup range. Actual points depend on Device Configuration. | Yes | No | `2858fe1bb0a9` pp.26, 62, 87–91 |
| `M` | Global bit memory, readable/writable for control relays and intermediate data. | 1211C and 1212C: 0–4095. 1214C, 1215C, and 1217C: 0–8191. | No | Configurable | `2858fe1bb0a9` pp.26, 82, 87–90 |
| `L` | Temporary memory accessed only by symbolic name, local to an OB/FC/FB. The CPU allocates it when the block runs and may reuse it after the block ends. | 16 Kbytes for startup/program cycle, 6 Kbytes for each additional interrupt event thread. The manual does not specify an absolute address range. | No | No | `2858fe1bb0a9` pp.87–88, 90 |
| `DB` | A Global DB stores shared data. An Instance DB stores FB data. Read/write permissions depend on the DB type. | The manual does not specify a DB number range on the pages reviewed. The limit of 1024 applies to OB + FB + FC + DB combined. | No | Configurable | `2858fe1bb0a9` pp.27–28, 82, 87–91 |

The final boundary of `I/Q/M` is the byte capacity in Table 1-1 minus one. The manual does not specify a separate global physical boundary for `I_:P/Q_:P` on pp.87–91. For `:P` access, all operand bytes must fall within the range assigned to the same device, rounded to a byte boundary. `IW4:P` exceeds the range of an SB that has only one input byte at byte 4. `2858fe1bb0a9` pp.26, 88–91.

| CPU | I / Q (bytes per area) | M (bytes) | Work memory | Load memory | DB in load and work memory, maximum per block | Source |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1211C | 1024 | 4096 | 75 Kbytes | 1 Mbyte | 50 KB | `2858fe1bb0a9` pp.26–28 |
| 1212C | 1024 | 4096 | 100 Kbytes | 2 Mbytes | 75 KB | `2858fe1bb0a9` pp.26–28 |
| 1214C | 1024 | 8192 | 150 Kbytes | 4 Mbytes | 100 KB | `2858fe1bb0a9` pp.26–28 |
| 1215C | 1024 | 8192 | 200 Kbytes | 4 Mbytes | 125 KB | `2858fe1bb0a9` pp.26–28 |
| 1217C | 1024 | 8192 | 250 Kbytes | 4 Mbytes | 150 KB | `2858fe1bb0a9` pp.26–28 |

A DB stored only in load memory is limited to 256 KB per block. The actual size also depends on available memory. Load memory retains the project through power loss. The CPU loads the required parts into work memory for execution and restores values marked Retain when power is available. `2858fe1bb0a9` pp.27–28, 81.

## Address Syntax

| Example | Interpretation | Source |
| --- | --- | --- |
| `I0.0`, `Q1.7`, `M10.3` | Bit in the specified byte. Bit index ranges from 0 to 7. | `2858fe1bb0a9` pp.88–90, 94 |
| `IB0`, `IW64`, `MD10` | B/W/D represent Byte/Word/DWord, 8/16/32 bits. The number after the mnemonic is the starting byte offset, so `IW64` uses bytes 64–65 and `MD10` uses bytes 10–13. | `2858fe1bb0a9` pp.88–90, 94–95 |
| `DB1.DBX0.0`, `DB1.DBB0`, `DB1.DBW2`, `DB1.DBD4` | The number after `DB` is the block number. The number after DBX/DBB/DBW/DBD is the byte offset. When using absolute operands in a project, check Standard block access and the declared offset. Use symbolic names with optimized DBs. The source pages describe absolute syntax and Retain configuration but do not directly compare the two modes for absolute addressing. | `2858fe1bb0a9` pp.82, 88, 90–91 |
| `I0.0:P`, `IW64:P`, `Q0.1:P` | Add the `:P` suffix to read or write the physical device immediately. | `2858fe1bb0a9` pp.62, 87–90 |
| `%I0.0` | In LAD/FBD, STEP 7 adds `%` automatically when required. In SCL, absolute operands must include `%`. The lookup tool accepts both forms. | `2858fe1bb0a9` pp.88, 91 |

The manual does not state the byte order of Word/DWord in the text on pp.88–95. The tool checks that the full operand range fits within the established byte boundaries and recognizes DB syntax. The DB number range and offset must be determined from the project. `2858fe1bb0a9` pp.27–28, 88–95.

## System Memory and Clock Memory

In CPU properties, the user enables and selects an M byte for each function. The CPU initializes these bytes when transitioning from STOP → STARTUP. Avoid overwriting them because they remain part of the M area. Clock memory runs through STARTUP and RUN, asynchronously with the scan cycle. `2858fe1bb0a9` pp.83–84.

| Bit | System memory | Clock memory (frequency / period) | Source |
| ---: | --- | --- | --- |
| 0 | `FirstScan` is 1 in the first scan after the startup OB. | 10 Hz / 0,1 s | `2858fe1bb0a9` pp.83–84 |
| 1 | `DiagStatusUpdate` is 1 for one scan after a diagnostic event. The CPU starts updating the bit only after the first execution of the program-cycle OBs. | 5 Hz / 0,2 s | `2858fe1bb0a9` pp.83–84 |
| 2 | `AlwaysTRUE` is 1. | 2,5 Hz / 0,4 s | `2858fe1bb0a9` pp.83–84 |
| 3 | `AlwaysFALSE` is 0. | 2 Hz / 0,5 s | `2858fe1bb0a9` pp.83–84 |
| 4 | Reserved, value 0. | 1,25 Hz / 0,8 s | `2858fe1bb0a9` p.84 |
| 5 | Reserved, value 0. | 1 Hz / 1,0 s | `2858fe1bb0a9` p.84 |
| 6 | Reserved, value 0. | 0,625 Hz / 1,6 s | `2858fe1bb0a9` p.84 |
| 7 | Reserved, value 0. | 0,5 Hz / 2,0 s | `2858fe1bb0a9` p.84 |

## Retentive Memory and Startup

| Item | Behavior | Source |
| --- | --- | --- |
| Capacity | 14 Kbytes for all five models in the CPU table. M and DB share 14,336 bytes when both the project and firmware are V4.5 or later. The manual specifies 10,240 bytes for V4.x projects in other cases. Compile all DBs containing Retain tags to display the remaining capacity accurately. | `2858fe1bb0a9` pp.26, 82 |
| M | Select Retain in the PLC tag table or Assignment list. Specify the number of consecutive bytes starting at `MB0`, within the model's M area and the available Retain capacity. | `2858fe1bb0a9` pp.26, 82 |
| Global DB | Optimized block access allows Retain to be set per tag. With standard access, all tags share the same Retain state. | `2858fe1bb0a9` p.82 |
| FB and instance DB | An optimized FB allows `Retain`, `Non-retain`, or `Set in IDB` for each tag. Individual changes in the instance DB apply only to tags marked `Set in IDB`. For a standard FB, selecting Retain in the instance DB applies to all tags. | `2858fe1bb0a9` p.82 |
| Warm restart / power-up | The CPU retains retentive values, clears non-retentive M, and initializes non-retentive DBs from load memory. In the startup OB, reading the I process image returns 0. Immediate read can be used to read the current input. | `2858fe1bb0a9` pp.62–64 |
| Memory reset | Clears work memory and both retentive and non-retentive data, reloads from load memory, and sets outputs according to `Reaction to CPU STOP`. The diagnostics buffer and permanently stored IP are retained. | `2858fe1bb0a9` p.62 |
| Download | Downloading a program preserves existing Retain values. The manual specifies a reset to factory settings before download if Retain values must be cleared. | `2858fe1bb0a9` p.82 |

## Onboard I/O, SB, SM, and HSC Addresses

STEP 7 assigns I/Q addresses automatically when a CPU or module is added. The user can change them in Device Configuration. Digital I/O is assigned in groups of 8 points (1 byte). Analog I/O is assigned in groups of 2 points, with 2 bytes per point. The supplied manual text does not specify a default onboard address table by model. The `Ia/Ib` and `Qa/Qb` notation in the HSC/pulse output table describes point groups. `2858fe1bb0a9` pp.26–27, 91.

| CPU | Onboard digital inputs / outputs | Onboard analog inputs / outputs | Source |
| --- | --- | --- | --- |
| 1211C | 6 / 4 | 2 / 0 | `2858fe1bb0a9` p.26 |
| 1212C | 8 / 6 | 2 / 0 | `2858fe1bb0a9` p.26 |
| 1214C | 14 / 10 | 2 / 0 | `2858fe1bb0a9` p.26 |
| 1215C | 14 / 10 | 2 / 2 | `2858fe1bb0a9` p.26 |
| 1217C | 14 / 10 | 2 / 2 | `2858fe1bb0a9` p.26 |

| HSC | Default input memory address | Type | Source |
| --- | --- | --- | --- |
| HSC1 | `ID1000` | DInt | `2858fe1bb0a9` p.528 |
| HSC2 | `ID1004` | DInt | `2858fe1bb0a9` p.528 |
| HSC3 | `ID1008` | DInt | `2858fe1bb0a9` p.528 |
| HSC4 | `ID1012` | DInt | `2858fe1bb0a9` p.528 |
| HSC5 | `ID1016` | DInt | `2858fe1bb0a9` p.528 |
| HSC6 | `ID1020` | DInt | `2858fe1bb0a9` p.528 |

Each HSC uses one DWord in I to store the count or frequency value. The maximum starting point is `I1020.0`. Avoid byte overlap with other devices. `2858fe1bb0a9` p.528.

## Mitsubishi FX3U/FX5U Comparison

| Function | Mitsubishi | Siemens S7-1200 | Source |
| --- | --- | --- | --- |
| Digital input | FX3U `X`, octal numbering. | `I`, decimal byte.bit addressing. | FX3U `42ccf0ec3a21` pp.90–93; Siemens `2858fe1bb0a9` pp.87–89 |
| Digital output | FX3U `Y`, octal numbering. | `Q`, decimal byte.bit addressing. | FX3U `42ccf0ec3a21` pp.90–93; Siemens `2858fe1bb0a9` pp.87–90 |
| Internal relay | FX3U `M`; look up special area `M8000–M8511` by SM function when migrating to FX5U. | `M` for internal relays/data; system and clock memory are assigned by byte. | FX3U `42ccf0ec3a21` pp.90–93, 95–105; FX5U `6ea6d6739f2f` pp.62–68; Siemens `2858fe1bb0a9` pp.83–84, 90 |
| Data register | FX3U `D` is a word. In a 32-bit pair, the lower address contains the low word. Look up FX5U SD functions for area `D8000–D8511`. | Use DB or `MW` for word data. `MW` is numbered by its starting byte. | FX3U `42ccf0ec3a21` pp.90–93, 133–134; FX5U `6ea6d6739f2f` pp.62–68; Siemens `2858fe1bb0a9` pp.90–91, 94–95 |
| Timer and counter | FX3U `T/C`. FX5U uses `T/ST` and `C/LC` depending on the type. Compare the time base, preset, and instruction type before migration. | IEC_Timer/IEC_Counter instances store state in DBs. The manual specifies 16 bytes per timer. Counters use 3/6/12 bytes for 8/16/32-bit count types, respectively. | FX3U `42ccf0ec3a21` pp.100–105, 119–121; FX5U `6ea6d6739f2f` pp.63–65, 298–299; Siemens `2858fe1bb0a9` pp.28, 87, 90–91, 95 |
| Data retention | FX3U has default, configurable, and fixed latch ranges. When migrating to FX5U, compare the device latch parameters. | Retain is configured by the `M` byte range starting at `MB0` or by DB/instance DB settings. | FX3U `42ccf0ec3a21` pp.44–46, 90–93; FX5U `6ea6d6739f2f` pp.129–131; Siemens `2858fe1bb0a9` pp.62–64, 82 |

Mitsubishi sources are referenced from `mitsubishi_fx3u_devices.json` and `S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`. The comparison table supports function-based migration. The available records do not provide an X/Y/M/D range table by FX5U model. The Siemens table has been cross-checked against the V4.6 extract and has not been tested in TIA Portal or on a PLC.

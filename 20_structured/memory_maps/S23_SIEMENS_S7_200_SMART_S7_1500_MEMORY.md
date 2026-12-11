# S23 · S7-200 SMART Memory Areas and S7-1500 Differences

## S7-200 SMART theo model

Source: SIMATIC S7-200 SMART System Manual V2.5, doc_id `e01b21f7169d`. Page numbers below are physical PDF pages. “All models in E.5” comprises CR20s, CR30s, CR40s, CR40, CR60s, CR60, SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60. `e01b21f7169d` pp. 904–905.

| Range | CPU | Usage | Source |
| --- | --- | --- | --- |
| `I0.0–I31.7` | All models in E.5 | CPU samples physical inputs at the start of the scan. | `e01b21f7169d` pp. 68, 76, 757, 767, 778, 789, 905 |
| `I128.0–I1151.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image cho các PROFINET IO Device. | `e01b21f7169d` tr.758, 768–769, 779–780, 791, 906–907 |
| `I1152.0–I1279.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image dành cho I-Device. | `e01b21f7169d` tr.758, 769, 780, 791, 907 |
| `Q0.0–Q31.7` | All models in E.5 | CPU copies the process image to physical outputs at the end of the scan. | `e01b21f7169d` pp. 68, 76, 757, 767, 778, 789, 905 |
| `Q128.0–Q1151.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image cho các PROFINET IO Device. | `e01b21f7169d` tr.758, 768–769, 779–780, 791, 906–907 |
| `Q1152.0–Q1279.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image dành cho I-Device. | `e01b21f7169d` tr.758, 769, 780, 791, 907 |
| `AIW0–AIW110` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Word at an even byte address. Read-only. | `e01b21f7169d` pp. 73–76, 757, 767, 778, 789, 905 |
| `AQW0–AQW110` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Word at an even byte address. Write-only. | `e01b21f7169d` pp. 73–76, 757, 767, 778, 789, 905 |
| `VB0–VB8191` | CR20s, CR30s, CR40s, CR40, CR60s, CR60, SR20, ST20 | Global data and intermediate results. | `e01b21f7169d` pp. 69, 137–138, 757, 767, 778, 789, 904–905 |
| `VB0–VB12287` | SR30, ST30 | Global data and intermediate results. | `e01b21f7169d` pp. 69, 137–138, 767, 904–905 |
| `VB0–VB16383` | SR40, ST40 | Global data and intermediate results. | `e01b21f7169d` pp. 69, 137–138, 778, 904–905 |
| `VB0–VB20479` | SR60, ST60 | Global data and intermediate results. | `e01b21f7169d` pp. 69, 137–138, 789, 904–905 |
| `M0.0–M31.7` | All models in E.5 | Internal relays and control data. | `e01b21f7169d` pp. 69, 137–138, 905 |
| `LB0–LB63` | All models in E.5 | Local memory of the currently executing POU. | `e01b21f7169d` pp. 72–73, 905–906 |
| `S0.0–S31.7` | All models in E.5 | SCR control status bits. | `e01b21f7169d` pp. 74, 905 |
| `SMB0–SMB29` | All models in E.5 | System status and I/O status, read-only. | `e01b21f7169d` pp. 72, 865, 867–868, 905 |
| `SMB30–SMB194` | All models in E.5 | System configuration and control, read/write. | `e01b21f7169d` pp. 72, 866–867, 905 |
| `SMB480–SMB515` | All models in E.5 | Data log status, read-only. | `e01b21f7169d` pp. 72, 865, 887, 905 |
| `SMB566–SMB749` | All models in E.5 | High-speed outputs and motion control, read/write. | `e01b21f7169d` pp. 72, 866–867, 905 |
| `SMB1000–SMB1699` | All models in E.5 | Hardware/firmware identification and module data, read-only. | `e01b21f7169d` pp. 72, 865–866, 905 |
| `SMB1800–SMB1999` | All models in E.5 | PROFINET device status, read-only. | `e01b21f7169d` pp. 72, 865–866, 893, 905–906 |
| `T0` | All models in E.5 | TONR, 1 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T64` | All models in E.5 | TONR, 1 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T1–T4` | All models in E.5 | TONR, 10 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T65–T68` | All models in E.5 | TONR, 10 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T5–T31` | All models in E.5 | TONR, 100 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T69–T95` | All models in E.5 | TONR, 100 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T32` | All models in E.5 | TON/TOF, 1 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T96` | All models in E.5 | TON/TOF, 1 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T33–T36` | All models in E.5 | TON/TOF, 10 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T97–T100` | All models in E.5 | TON/TOF, 10 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T37–T63` | All models in E.5 | TON/TOF, 100 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `T101–T255` | All models in E.5 | TON/TOF, 100 ms resolution. Has a timer bit and a 16-bit INT current value. | `e01b21f7169d` pp. 69, 137, 358–360, 905 |
| `C0–C255` | All models in E.5 | Counter bit and 16-bit INT current value. | `e01b21f7169d` pp. 70, 137–138, 905 |
| `HC0–HC3` | CR20s, CR30s, CR40s, CR40, CR60s, CR60 | Signed 32-bit current value, read-only. | `e01b21f7169d` pp. 20–21, 70, 248, 905 |
| `HC0–HC5` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Signed 32-bit current value, read-only. | `e01b21f7169d` pp. 20–21, 70, 248, 905 |
| `AC0–AC3` | All models in E.5 | 32-bit read/write accumulator. | `e01b21f7169d` pp. 71, 905 |

### Reading addresses

| Example | Usage | Source |
| --- | --- | --- |
| `V10.3`, `SM0.1`, `S0.1`, `L0.0` | `area.byte.bit` format, written with the area name and byte. Bit index is 0–7. | `e01b21f7169d` pp. 67, 69, 72–74 |
| `VB100`, `VW100`, `VD100` | B/W/D selects 8/16/32 bits. The number after the designator is the starting byte. `%VW100` is also accepted by the lookup tool. | `e01b21f7169d` pp. 67–69 |
| `AIW16`, `AQW0` | Use W only at an even byte address. `AIW16` is the starting address for expansion module 0 in the configuration example. `AQW0` illustrates the syntax. | `e01b21f7169d` pp. 73–76 |
| `T37`, `C10` | Element number. A bit operand reads the timer/counter bit, while a word operand accesses the current value. `T37` has a 100 ms time base for TON/TOF. | `e01b21f7169d` pp. 69–70, 358 |
| `HC0`, `AC0` | HC provides read-only access to the current value as a double word. AC allows access to the low byte, low word, or double word depending on the instruction. | `e01b21f7169d` pp. 70–71, 905 |
| `MOVD &VB100, AC1` then `MOVW *AC1, AC0` | Example using the manual syntax. `&` obtains the address, and `*` accesses data through a pointer. The pointer uses V, L, or AC1–AC3. Destination areas include I, Q, V, M, S, AI, AQ, SM, and the current values of T/C. Indirect access excludes individual bits, HC, L, and AC. | `e01b21f7169d` pp. 76–77 |

### Retentive Ranges và SM

| Item | Behavior | Source |
| --- | --- | --- |
| Retentive Ranges | Configure V, M, T (TONR only), and C in the System Block. No retentive ranges are configured by default. For T/C, only current values are retained. Timer bits and counter bits are cleared at power-up. The excerpt does not specify the maximum number of ranges. | `e01b21f7169d` pp. 137–138, 360 |
| Capacity | CR up to 2 Kbytes, SR/ST up to 10 Kbytes. p. 137 lists only CR models with the s suffix. CPU specifications confirm that CR40 and CR60 also have 2 Kbytes. | `e01b21f7169d` pp. 20–21, 137, 778, 789 |
| Configured ranges | MB0–MB31, C0–C255, TONR T0–T31 and T64–T95. V depends on the model. For SR30/ST30, the Retentive Ranges table lists VB12281, while E.5 lists VB12287 for the full V area. Confirm the retentive boundary in the target software. | `e01b21f7169d` pp. 138, 905 |
| Power cycle | CPU saves retentive ranges to permanent memory on power loss. At power-up, CPU clears V/M/C/T, loads initial values into V, then restores the saved ranges. | `e01b21f7169d` p. 138 |
| `SM0.0` | `Always_On` is always TRUE. | `e01b21f7169d` p. 867 |
| `SM0.1` | `First_Scan_On` is TRUE during the first scan and is used to call the initialization routine. | `e01b21f7169d` p. 867 |
| `SM0.5` | `Clock_1s` is FALSE for 0.5 s, then TRUE for 0.5 s. | `e01b21f7169d` p. 868 |
| `SMB30` | Read/write to configure RS485 Port 0. | `e01b21f7169d` p. 866 |
| `SMB480` | Belongs to the read-only Data log status range. CPU rejects downloading a program that writes to a read-only SM area. | `e01b21f7169d` pp. 865, 887 |

E.5 p. 905 shows “--” for AI/AQ on CR. pp. 757, 767, 778, and 789 confirm that the Analog image is unavailable on CR and provides 56 words per direction on SR/ST. The lookup ranges for SR/ST are Analog image addresses. Actual points depend on the installed signal board or expansion module. `e01b21f7169d` pp. 76, 757, 767, 778, 789, 905.

The M cell for SR30/ST30 in E.5 shows “M0”, while some other cells are blank. The MB0–MB31 boundary appears in the Retentive Ranges table. The HC row is blank for SR/ST models from the 30 group, but the feature table and HSC section confirm six HSCs on all eight SR/ST models. The feature table confirms four HSCs on CR40 and CR60, two models omitted from the note on p. 248. Repeated or blank timer cells were cross-checked against the Timer resolution table. `e01b21f7169d` pp. 20–21, 69, 138, 248, 358, 905.

E.5 lists the overall range SM0.0–SM2047.7. Appendix D additionally confirms SMB1800–SMB1999 as read-only for PROFINET device status. The map includes only areas whose read/write or read-only access is specified by D.1. B/W/D lookup requires the entire operand to fall within one region. Results were cross-checked against the source text, but have not been tested in STEP 7-Micro/WIN SMART or on a PLC. `e01b21f7169d` pp. 865–867, 893, 905–906.

## S7-1500 theo Programming Guideline

The library does not contain the S7-1500 System Manual. The Programming Guideline provides the design characteristics below. Model-specific I/Q/M ranges are not yet sourced in the library.

- Both families arrange optimized-block tags by data type and use symbolic addressing. S7-1200 places larger tags first, and the illustration shows multiple bits packed into one byte. S7-1500 allocates one byte per BOOL to avoid masks, separates structures and retain data into areas that can be copied as blocks, and arranges tags for access with a single machine instruction. `fed04eaddbee` pp. 13–15.
- The S7-1500 example shows standard blocks storing multi-byte types in Big Endian. The processor accesses 32-bit values in Little Endian, so optimized blocks store Little Endian to avoid byte swapping when reading REAL. Standard blocks use offsets, while optimized DBs use symbolic addressing, support indexed/slice access, and reserve space for loading changes while preserving current values. `fed04eaddbee` pp. 14–18.
- When assigning between two tags of the same type but with different storage modes, the system converts the representation, increasing structure-processing time. When passing a structure through InOut between different block access modes, data may be copied in and copied back, overwriting asynchronous changes from the HMI or an interrupt OB. `fed04eaddbee` pp. 18–19.
- Use an optimized global DB for global data to avoid dependence on M size, including system/clock flags. Exchange data through In/Out/InOut and use an instance DB for FB local state. The guideline recommends IEC timers/counters as multi-instances. `fed04eaddbee` pp. 61–62, 99.
- Use static tags when a value is needed in the next cycle and temporary tags for intermediate data in the current cycle. In descending order of access speed, the guideline ranks TEMP, FC/FB parameters, and static non-retain tags in optimized blocks ahead of optimized global DBs and retentive FB tags, followed by standard blocks, runtime-calculated indexes, accesses requiring runtime checks, and structure copies between the two block modes. `fed04eaddbee` pp. 62–63.
- For hardware-dependent areas, Table 3-7 specifies retain configuration for M on S7-1200 and for M, timers, and counters on S7-1500. Optimized DBs set Retain per tag, while standard DBs set it for the entire block. IEC timer/counter instances can also be configured as retentive. The CPU saves retentive data to non-volatile memory on power loss. The guideline recommends setting Retain/Non-retain in FBs and notes that MRES can clear retentive values. `fed04eaddbee` pp. 17–18, 64–66.
- Retentive capacity available for bit memory, timers, counters, DBs, and technology objects according to the guideline: CPU 1511-1 PN and 1513-1 PN 88 kByte; CPU 1515-2 PN and 1516-3 PN/DP 472 kByte; CPU 1518-4 PN/DP 768 kByte. The same table lists 10 kByte for every S7-1200 CPU. That figure applies to project V4.x, while System Manual V4.6 specifies 14336 bytes for projects and firmware from V4.5 onward (S22, `2858fe1bb0a9` p. 82). `fed04eaddbee` p. 64.

## Memory-area comparison

The S7-1200 column comes from the S22 map and report. The FX3U column comes from the existing FX3U map. These functional comparisons help interpret programs across PLC families.

| S7-200 SMART | S7-1200 | FX3U | IEC/concept |
| --- | --- | --- | --- |
| `I`, process image input. `e01b21f7169d` pp. 68, 905 | `I`, `I_:P`. `2858fe1bb0a9` pp. 26, 87–91 | `X`, octal suffix. `42ccf0ec3a21` pp. 90–93 | Digital input |
| `Q`, process image output. `e01b21f7169d` pp. 68, 905 | `Q`, `Q_:P`. `2858fe1bb0a9` pp. 26, 87–91 | `Y`, octal suffix. `42ccf0ec3a21` pp. 90–93 | Digital output |
| `AIW`/`AQW`. `e01b21f7169d` pp. 73–74, 905 | Analog within the I/Q areas according to configuration, 2 bytes per point. `2858fe1bb0a9` pp. 26–27, 91 | The FX3U map has no separate analog area. `42ccf0ec3a21` pp. 90–93 | Analog I/O |
| `M`, flag memory. `e01b21f7169d` pp. 69, 905 | `M`, bit memory. `2858fe1bb0a9` pp. 26, 87–90 | `M`, auxiliary relay. `42ccf0ec3a21` pp. 90–93, 95–99 | Internal relay, BOOL |
| `V`, variable memory. `e01b21f7169d` pp. 69, 905 | Global DB or `MW`. `2858fe1bb0a9` pp. 82, 87–91 | `D`, data register. `42ccf0ec3a21` pp. 90–93, 133–134 | Global data |
| `T`, element with a fixed time base by number. `e01b21f7169d` pp. 69, 358 | `IEC_Timer` instance. `2858fe1bb0a9` pp. 28, 87, 90–91, 95 | `T`, time base by group. `42ccf0ec3a21` pp. 90–93, 100–105 | Timer, preset and elapsed time |
| `C`, bit and current value. `e01b21f7169d` pp. 70, 905 | `IEC_Counter` instance. `2858fe1bb0a9` pp. 28, 87, 90–91, 95 | `C`, 16/32-bit internal counter. `42ccf0ec3a21` pp. 90–93, 100–105 | Counter, preset and count value |
| `HC`, read-only current value. `e01b21f7169d` pp. 70, 248, 905 | HSC read through DWord in I. `2858fe1bb0a9` p. 528 | `C235–C255`. `42ccf0ec3a21` pp. 90–93, 119–121 | High-speed counter |
| `SM`, special memory. `e01b21f7169d` pp. 865–868 | System/clock memory provided in M. `2858fe1bb0a9` pp. 83–84 | Special relays/registers from `M8000`/`D8000`. `42ccf0ec3a21` pp. 90–93, 827 | System status and control |
| `S`, status relay for SCR. `e01b21f7169d` pp. 74, 905 | No S area in the S22 table. `2858fe1bb0a9` pp. 87–91 | `S`, state relay. `42ccf0ec3a21` pp. 90–93, 95–105 | Step state |
| Retentive Ranges for V/M and TONR/C current values. `e01b21f7169d` pp. 137–138 | Retain in M and DB. `2858fe1bb0a9` pp. 26, 82 | Latch areas by device and parameter. `42ccf0ec3a21` pp. 44–46, 90–93 | Retain state across power loss |

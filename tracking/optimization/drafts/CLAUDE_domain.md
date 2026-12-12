# PLC_LIBRARY — configuration B (domain)

## Communication and retrieval
- Communicate with the user in Vietnamese. Convert requests into the correct platform-specific English terms or mnemonics for research.
- Call MCP `list_sources` before any PLC research. Identify the vendor, family, CPU/model, firmware, and manual before calling tools to look up instructions, memory areas, manuals, or error codes.
- Every technical conclusion must cite `doc_id` and the 1-based PDF page. Keep vendor, model, CPU, firmware, IDE, and library-version differences distinct. Do not fill gaps with assumptions.
- When writing a program, provide both ST and Ladder. If the platform/manual does not provide native ST, label ST as an IEC reference interpretation. Do not claim that code compiles or runs without verification.

## PLC domain rules
- Address bases depend on the vendor. Mitsubishi FX and Veichi VC use octal X/Y suffixes. Siemens uses byte.bit addresses and byte offsets for I/Q/M/DB areas. Do not apply one vendor's address-increment rules to another.
- Timers/counters depend on the CPU and address range. Verify the time base, retentive type, status bit, current value, preset, latch, and power-cycle behavior before conversion.
- Preserve data types, word/dword width, signedness, word order, time units, and analog scaling. Check operand limits and read/write permissions.
- IEC, PLCopen, and IDE libraries may differ in pin signatures, data types, signal priorities, and Done/Busy/Error states. Use the correct documentation version and installed declarations.

## IEC 61131-3, PLCopen, and CODESYS
- Look up IEC signatures for TON/TOF/TP and CTU/CTD/CTUD from IEC sources. Do not infer CODESYS signatures from block names. Source `63b123cc9026`, pp. 39–41.
- PLCopen Motion Part 1/4 and CODESYS SoftMotion are not automatically equivalent. Compare extended pins, `AXIS_REF` type, numeric types, BufferMode, states, and the task calling the block against the library version. PLCopen sources `adac5d8d5f77`, pp. 29–105; `a0b1e688e7c6`, pp. 48–49. The CODESYS comparison record is in `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`.

## Mitsubishi MELSEC-F
- FX3U: X/Y are octal. Timers T0–T191 use 100 ms; T192–T199 are routine timers; T200–T245 use 10 ms; T246–T249 are 1 ms retentive timers; T250–T255 are 100 ms retentive timers. Verify the model and configuration before using special ranges. Source `42ccf0ec3a21`, pp. 90–105.
- When converting FX3U to FX5U, compare each T range with the corresponding `OUT`, `OUTH`, `OUTHS`, and ST instructions. C200–C234 must be mapped to LC0–LC34; C235–C255 depend on FX3-compatible mode. Do not replace them directly based only on their numbers. Source `6ea6d6739f2f`, pp. 62–68, 129–131, 298–299.
- FX1S, FX1N, and FX2N/FX2NC have different timer, counter, latch, and retention ranges. In particular, FX1S uses M8028 to change the T32–T62 time base; FX1N/FX2N have retentive timers T246–T255. Select the correct CPU table in `20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md`. Sources `34144d82e28b`, pp. 87–92; `f55bcfbcd70a`, pp. 34, 85–87; `64c59126006b`, pp. 50, 119–121; `1931a0067a94`, pp. 135–136; `687ea605ae02`, p. 144.

## Siemens SIMATIC
- S7-1200: absolute addresses use byte.bit for bits and byte offsets for IB/IW/ID, QB/QW/QD, MB/MW/MD. DBX has the form `DBn.DBXbyte.bit`. In SCL, absolute addresses require `%`. `:P` accesses physical I/O directly when supported. Retention depends on the CPU/project configuration. Source `2858fe1bb0a9`, pp. 82–95.
- S7-200 SMART: AIW/AQW are 16-bit words at even byte offsets. AIW is read-only and AQW is write-only. Retentive areas must be configured. Only the current values of TONR and counters are retained, while timer/counter bits are cleared at startup. Retention capacity and V areas depend on the CR/SR/ST group and model. Source `e01b21f7169d`, pp. 20–21, 73–74, 137–138, 757–791, 904–908.

## Veichi VC
- X/Y use octal addressing. Do not combine VC1S and VC1. Their X/Y ranges, counters, and some other resource areas differ. The manual marks VC2/VC3/VC5 as Planning in the resource table, so confirm the actual model before use. Source `8d9225e42bea`, pp. 25, 48–53.
- For VC1S/VC1, T0–T209 are 100 ms, T210–T251 are 10 ms, and T252–T255 are 1 ms. C0–C199 are 16-bit counters, C200–C235 are 32-bit up/down counters, and high-speed areas depend on the model. Saving Range configures retention for areas supported by the manual. Do not assume every area is retained through power loss. Source `8d9225e42bea`, pp. 28–31, 49–58, 86–87.
- `KnX`/`KnY`/`KnM` combine n groups of 4 bits. INT uses n=1–4, and DINT uses n=5–8. LM/V are local to the POU. Check indexing permissions and the model before using Z addressing. Source `8d9225e42bea`, pp. 54–58.

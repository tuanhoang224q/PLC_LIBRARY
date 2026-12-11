# Cascade project mapping

Preserve rung order, two sampling timers and one independent monitoring timer, called every scan. Suggested tags and addresses are in README. The AI/AO adapter is responsible for current normalization and diagnostics according to the actual module.

## S7-1200

- Create I0.0-I0.4, Q0.0-Q0.7, M0.0-M1.7 and separate DINT/IEC TON DB tags according to the README table. Configure the process image and non-retentive DB, avoiding system/clock memory bytes; `2858fe1bb0a9` PDF pp. 81-95.
- Implement IEC TON PT T#1000ms/T#100ms according to `2858fe1bb0a9` pp. 201-206. Recreate the networks in siemens_lad.md; preserve the EN condition for DIV and tracking order. NORM_X/SCALE_X is an analog normalization option when implementing the adapter, pp. 268-269. Verify DINT division truncation toward 0, operand types and LIMIT on the target CPU.

## Mitsubishi FX3U

- X000-X004, Y000-Y007, M0-M15, T0-T2, D0-D53 according to the table; X/Y use octal addressing, DINT occupies a D pair. T0-T2 have a 100 ms time base, K10/K1/K10; `42ccf0ec3a21` pp. 90-105. Do not use exporter temporary areas M7000-M7679, D7000-D7999.
- Mnemonic LD/LDI/ANB/ORB/OUT according to pp. 185-204; DMOV pp. 251-253; DADD/DSUB/DMUL/DDIV pp. 273-282; DINT comparison and DLIMIT pp. 656-665; M8000/M8002 pp. 827/867. The exporter preserves the DINT quotient and EN; do not manually edit IL. Verify non-retentive data areas and cold start execution.

## Mitsubishi FX5U

- Create a GX Works3 project with the same tags and I/O configuration according to the actual CPU/module. Use OUT/contact and timers according to `31932c6bc71b` pp. 55-56, 138-140. Verify the timer time base and device areas; do not import FX3U mnemonics verbatim. Recreate DINT arithmetic and limits using instructions supported by the IDE, and verify division and EN before running.

## CODESYS

- Use program.st or program.plcopen.xml as the basis, assign a 100 ms task and device tags, with variables without RETAIN/PERSISTENT. IEC TON IN/PT/Q according to `63b123cc9026` pp. 40-41. Verify DINT operands, limits, integer division and update order.

## Training rig acceptance testing

Verify polarity, out-of-range raw values on both channels, high-high trip/reset, Manual Apply, bumpless transfer, actual cycle times, power loss and stop. Tune the slave before the master; independent hardwired protection and a fail-close mechanism are mandatory for actual heating equipment. IDE import/build and PLC execution have not been confirmed.

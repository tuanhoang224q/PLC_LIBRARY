# Vendor pump system integration guide

This file is written manually for `pump_duty_standby`. Preserve **scan-based** execution semantics, fault latches must clear only on a valid Reset rising edge, and the common start stagger time follows *every* run command rising edge. Outputs `program.fx3u.il`, `program.st`, `program.plcopen.xml` and `siemens_lad.md` are generated automatically by the exporter from `program.ladder.json`; the following is guidance for integration into the actual device project.

## Mitsubishi FX3U

- Assign `X000`–`X011` and `Y000`–`Y005` according to the README I/O table. X/Y groups use octal addresses. Auxiliary relay M and timer T ranges are shown in the FX3U device table, source **doc_id `42ccf0ec3a21`, PDF pp. 90–95**.
- The template uses `M0`–`M19` for state bits. The auxiliary relay table permits configuration of retained areas through PLC parameters, so verify the **non-retentive** settings of these M bits to preserve the `cold_nonretentive` contract. Source **`42ccf0ec3a21`, pp. 90 and 95–96**. This deployment condition must be confirmed in the actual project.
- `T0`, `T1` monitor feedback for 3.000 ms; `T2` monitors the 5.000 ms stagger time. The timer table specifies a 100 ms base for `T0`–`T191`. Source **`42ccf0ec3a21`, pp. 90 and 100–103**. Preserve rung order and the one-scan `StaggerGap` so the timer input turns off before the next start.
- Contacts, conditional branches and coils are described in **`42ccf0ec3a21`, pp. 185–193, 201–204**. Execute each rung in order so `FaultN` inhibits the command immediately, and preserve Reset/Set order in the IR.
- The Auto alternation bits can be replaced by **`ALTP`** in a native FX3U program once an accurate pulse is generated on the valid request rising edge. Continuous execution `ALT` toggles the value every execution cycle if the input remains ON, while `ALTP` is pulse-based. Preserve the rule for skipping invalid Pref/Stop cycles and leave the failover/start stagger logic intact. Source **`42ccf0ec3a21`, pp. 413–414 (FNC 66 ALT/ALTP)**.

## Mitsubishi FX5

- When porting to GX Works3/FX5, assign corresponding tag names `DemandRun`, `Lock1`, `ActiveDuty2`, `Pump1Cmd` ... then recreate the conditional networks from the IR. The FX5 manual lists `OUT`, `OUT T`, `SET` and `RST` in the output instruction table, source **doc_id `31932c6bc71b`, PDF pp. 55–56**.
- Physical addresses, data retention areas and timer characteristics of the FX5 CPU in use must be checked against the specific project. No source in the library confirms FX3U address mapping to each specific FX5 model; do not copy `M0`–`M19` and `T0`–`T2` directly without checking the target device.

## Siemens S7-1200

- Create BOOL PLC tags corresponding to I/O and state bits, implement the cycle in a cyclically called FB/OB. S7-1200 process image, M area and program memory tables are in **doc_id `2858fe1bb0a9`, PDF pp. 25–28, 81–95**. Assign I/Q addresses according to the actual CPU/module and TIA Portal configuration.
- Bits `PrevDemand`, `PrevReset`, `PrevPump1Cmd`, `PrevPump2Cmd` must retain values between **scans**, while the template cold start policy requires initializing them to FALSE. The S7-1200 manual permits configuring retained M, FB and DB areas; source **`2858fe1bb0a9`, p. 82**. Select the appropriate configuration and check startup in the project.
- Use three on-delay timer instances for feedback monitoring and start staggering, preserve the order of reading `Q` after calling the instance. The TON `IN`, `PT`, `Q` concept and timing diagram are in **doc_id `63b123cc9026`, PDF pp. 40–41**. Specific timer library name syntax for each TIA Portal version must be checked in the IDE, **no source in the library** confirms the exact imported call code for the target CPU.

## CODESYS / IEC 61131-3

- Use ST in `program.st` as a reference input or implement the corresponding LD networks. Each TON instance must be called once per scan. IEC specifies the TON block and `IN`, `PT`, `Q` relationship diagram in **doc_id `63b123cc9026`, PDF pp. 40–41**.
- Place fault latch and edge memory bits in variables with appropriate lifetimes, and configure non-retentive cold start according to the IR contract. I/O addresses, default retention across power loss and specific timer mapping for the deployed CODESYS runtime have **no source in the library**; verification through target configuration is mandatory.

## Veichi VC (reference for manual porting)

- The VC device table lists auxiliary relay `M`, timer `T` and octal X/Y addresses, with ranges varying by CPU series. Source **doc_id `8d9225e42bea`, PDF pp. 49–51**. Therefore create a new mapping table and verify retention area configuration after power loss, source **`8d9225e42bea`, pp. 28–31, 51**.
- The manual describes `ALT` (alternate output) for some VC series, specifically the table in **`8d9225e42bea`, p. 197**. Use only after verifying CPU support and ensuring each valid cycle produces exactly one toggle pulse. For VC1 or other configurations, **no source in the library** confirms an equivalent replacement for this Auto logic.
- This template library has no direct IR-to-VC IDE conversion/test results; implement and recheck timing, instruction order and power interlocks.

## Acceptance testing on the device

During actual integration, verify signal polarity and `FaultN`/`RunningN` against electrical drawings, load 3-second and 5-second parameters appropriate to actual startup times, measure intervals between P1/P2 run edges, test Stop/Fault/Reset on the training rig, then evaluate the independent safety protection circuit. The page numbers above are the numbers in the `<!-- page: N -->` markers in the library source text.

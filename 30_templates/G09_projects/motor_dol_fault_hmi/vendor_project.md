# DOL project mapping guide

Preserve the Ladder-IR rung order; both timers are called every scan, even when IN is FALSE. Faults are combined before the KM coil, and the lamps follow the coil. The variable table in the README is the complete proposed mapping.

## S7-1200

- Use I0.0-I0.6, I1.1 and Q0.0, Q0.3-Q0.5 according to source `aa1f01fc1069`, pages 1-2. M0.0-M0.6 according to their respective roles; additional M0.7, M2.0-M3.5, M1.2/M1.3 for HMI pulses, MW12 for INT StartCount. Check overlapping areas, module addresses and system/clock memory. Source `2858fe1bb0a9`, pages 81-91.
- HMI writes only M1.2/M1.3 as pulses; reads Ready M2.0, Running M2.1, Fault M0.4, Remote M0.6, MW12. Do not write other internal bits. Select non-retentive M and DB areas, initialize to FALSE/0 on cold start (page 82).
- Two separate IEC TON instances, PT T#1s, read Q after the call in each scan (pages 201-206). INT comparison < 99 and ADD 1 conditional on NewStart (pages 214, 219-220). Recreate LAD networks according to siemens_lad.md; verify startup configuration and OB cycle.

## Mitsubishi FX3U

- Use the X/Y/M/D/T table in the README, X/Y in octal. M0-M21 and D0 are non-retentive, check PLC parameters. Source `42ccf0ec3a21`, pages 90-96.
- T0/T1 have a 100 ms time base, set K10 (pages 100-103). Contacts, branches and coils according to pages 185-204. Compare D0 < K99, ADD K1 conditional on the NewStart edge (pages 273-276, 656-657). Initialize D0 with the first-scan pulse M8002 (page 867).
- X010/X011 in IL are training rig proxies. When using a real HMI, map the two commands to unused M22/M23, replace the corresponding X010/X011 contacts in the deployment project; keep the HMI bits non-retentive. HMI only reads M8, M9, M4, M6 and D0. Do not manually edit the library's exported files.

## Mitsubishi FX5U

- Use GX Works3 with corresponding tags, I/O mapping, and bit/word areas according to the actual CPU. The repository has not confirmed direct FX3U address mapping for every FX5 model. Use OUT and contacts according to the instruction table `31932c6bc71b`, pp. 55-56; use two independent timers as on pp. 138-139, selecting the time base to achieve 1000 ms.
- Use CMP with three separate result bits if a less-than condition must be represented, and conditional 16-bit ADD with NewStart; source `31932c6bc71b`, pp. 200-201, 218-219. Initialize non-retentive areas, HMI commands, and counters according to the IR contract. Confirm addresses and timers in the target configuration.

## CODESYS / IEC 61131-3

- Use program.st or program.plcopen.xml as the implementation input. Assign I/O through the device configuration. The HMI writes two pulse-type command variables and reads four status bits. Use two non-retentive TON instances with PT T#1s, called on every scan, and read Q after the call. IEC source `63b123cc9026`, pp. 40-41.
- Retain edge memory across scans, initialize to FALSE/0 on cold start, and retain the conditional addition and limit of 99. Check physical mapping, data types, libraries, and runtime configuration in the IDE.

## Test-bench acceptance

Verify the NC logic of E-stop/Stop/overload, KM feedback, energization/de-energization times, Local/Remote authority, HMI pulses, and independent power cutoff. The exported files have been checked with repository tools. Import/compile in the IDE and operation on the PLC have not been verified. The pages are physical PDF page numbers in the repository.

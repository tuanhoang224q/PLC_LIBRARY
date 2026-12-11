# Vendor-specific conversion of the pneumatic pick-and-place station

Preserve the network order in the IR, use one cyclic task, and configure a non-retentive cold start. Map I/O according to the README table. Verify the actual CPU/module, power supply, and pneumatic circuit before wiring.

## S7-1200

- Use I0.0-I1.7 and Q0.0-Q1.3 according to the source project table `6c11a7ce365e`, PDF pages 1, 3, 5, 7; add PressureOK at I2.0 if the module has the corresponding terminal. Retain the equivalent M addresses in the README; steps and transition edges use a new M area. Configure M/DB as non-retentive on cold start, source `2858fe1bb0a9`, p. 82.
- Use independent IEC TON instances, each called once/scan, with PT 8 s, 300 ms, or 1 s according to the IR. Read Q after the call. Source `2858fe1bb0a9`, pp. 201-206.
- Use DINT for counters in the DB, ADD during Complete, and compare against the saturation threshold. Source `2858fe1bb0a9`, pp. 214, 219-220. Verify enable and value retention when no command is present.
- Recreate networks from `siemens_lad.md`; configure startup, check the DB instances, and build in TIA Portal.

## Mitsubishi FX3U

- X/Y use octal addressing, M0-M47 internal relays, D0-D5 hold three DINT values. Refer to the device table and non-retentive areas in `42ccf0ec3a21`, pp. 90-109; configure initialization according to the IR and exporter.
- T0-T9 time base 100 ms, K80; T10/T11 K3; T12 K10. Source `42ccf0ec3a21`, pp. 100-103.
- Contacts, branches, and coils according to `42ccf0ec3a21`, pp. 185-204; SET/RST pp. 216-217. Preserve the order of fault-induced cycle abortion before transition conditions.
- DADD, DMOV, and 32-bit integer comparisons according to `42ccf0ec3a21`, pp. 251-253, 273-276, 656-657. Use the mnemonic list `program.fx3u.il` for entry/conversion to Ladder as supported by the IDE.

## Mitsubishi FX5U

- Recreate tags and networks in GX Works3. OUT, OUT T, SET, RST according to `31932c6bc71b`, pp. 55-56; DADD according to pp. 230-231. Verify comparison instructions, data transfer, and memory areas against the target CPU manual before recreating the saturation logic.
- Check address configuration, timer time base, and non-retentive areas on the target CPU; preserve the physical PT duration and IN/Q relationship.

## CODESYS

- Refer to the ST and PLCopen XML generated from the IR, using one cyclic task. Check the Standard library, TON, and runtime device mapping. TON and ADD according to IEC `63b123cc9026`, pp. 40-41 and 26.
- State bits, edge memory, Alarm, and DINT values are retained between scans but not across cold start. Verify conditional execution, network order, operand types, and initialization in the IDE.

The instructions are for software conversion only. Emergency stop, hardware interlocking, fall prevention, and load holding in the event of air loss must be independent of the control PLC.

# Vendor-specific mapping

Use the variable table in README. Addresses are configuration examples; verify actual I/O, signal types and non-retentive memory areas. Retain rung order R1-R32, especially the previous scan load image at R9/R10 and load writes after MCR.

## Siemens S7-1200

Retain I0.0-I0.7, Q0.0-Q0.5, M0.0-M1.3 as in the original table; I1.0-I1.2 and M1.4 onward are used for additional variables. Create BOOL tags, normally open/closed contacts, series/parallel branches and standard coils. IEC TON is called every scan using separate instance DBs DB_FillTimer, DB_DrainTimer, PT T#120s and T#180s. Use instance Q or a directly connected Q tag in the fault rung after TON. Configure the bits and instances as non-retentive. Refer to f68fdb80e0e9 pp. 1-2; 2858fe1bb0a9 pp. 81-95, 201-206.

## Mitsubishi FX3U

X/Y octal, X000-X007 followed by X010-X012; Y000-Y005, M0-M23 non-retentive; verify latch parameters on the PLC. Use LD/LDI, AND/ANI, OR/ORI, ANB/ORB, OUT as in the exported IL. T0/T1 time base 100 ms: OUT T0 K1200, OUT T1 K1800. T0/T1 contacts represent Q. Refer to 42ccf0ec3a21 pp. 90-103, 185-193, 202-204.

## Mitsubishi FX5U

Use the same example address table, contacts/OUT/OUT T according to manual 31932c6bc71b pp. 54-55. Verify the actual timer configuration and time unit in GX Works3 before transferring the preset; functional requirements are 120 s and 180 s. Verify latch areas and module mapping. Do not treat FX3U IL as a GX Works3 project file.

## CODESYS

Declare BOOL and two TON instances from the Standard library, call IN/PT every scan, and use Q in the fault rung after the call. PT T#120s/T#180s. Map I/O according to the device, and use the exported PLCopen XML or ST file for reference and import verification. Do not use RETAIN/PERSISTENT for the states. Refer to 63b123cc9026 pp. 40-41 (IEC TON).

None of the mappings have been compiled in vendor IDEs or downloaded to a PLC. Independent hardware protection circuits are mandatory for actual deployment.

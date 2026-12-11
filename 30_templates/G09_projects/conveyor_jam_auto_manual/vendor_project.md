# Vendor mapping - conveyor_jam_auto_manual

## Siemens S7-1200

According to source PDF `316d537c3afb` page 1, retain addresses I0.0-I0.7, Q0.0-Q0.3, M0.0/M0.1/M0.2/M0.5 and DB1/DB2. The README table lists each variable and additional bits M2.0-M3.2. Do not configure retain for the template's M area. Use normally open/closed contacts and standard coils; call each IEC TON instance once per scan, IN according to r06/r09, PT = T#3s/T#15s, use Q. Source `2858fe1bb0a9` pages 82, 88-89 (M and I/Q/M areas), 201-206 (TON).

## Mitsubishi FX3U

According to the README table: X000-X007, Y000-Y003 (octal addresses), M0-M14 non-retentive area with appropriate configuration, T0/T1 timer 100 ms. OUT T0 K30, OUT T1 K150; standard timer resets when the rung condition is FALSE. Use LD/LDI, AND/ANI, OR/ORI, ANB/ORB and OUT as in the export. Source `42ccf0ec3a21` pages 90-95, 100-103, 185-203. Check the non-retain configuration and timer type in GX Works.

## Mitsubishi FX5U

BOOL logic and standard timers can be ported to FX5U; OUT T with a 100 ms time base, K30/K150. Consult the device/retention configuration and assign I/O according to the actual CPU before porting, and check execution order and timer reset. Source `31932c6bc71b` pages 138-140.

## CODESYS

Use BOOL and two Standard.TON instances; IN, PT, Q according to IEC, with each instance called once per scan. PT = T#3s/T#15s. Map I/O according to the device; do not set RETAIN/PERSISTENT for states. Use the automatically exported ST or PLCopen XML as conversion documentation. Source `63b123cc9026` pages 40-41.

The exports have been tested in the software model; import, build or execution on a physical PLC has yet to be verified.

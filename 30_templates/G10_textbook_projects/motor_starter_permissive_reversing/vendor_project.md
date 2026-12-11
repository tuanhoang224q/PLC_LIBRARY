# Reversing motor starter project mapping

Preserve the Ladder-IR network order. Six timers are called every scan, even when IN is FALSE. The addresses in README are proposed; verify against the actual hardware configuration.

## S7-1200

- Map I0.0-I1.1, Q0.0-Q0.5, M0.0-M2.4 and M10.0-M10.2 according to README; check for overlap with system/clock memory. Select non-retentive M bits and DB instance, initialized to FALSE at cold start (`2858fe1bb0a9`, PDF 81-91).
- Use six separate IEC TON instances: PT T#5s, T#1s for four watchdogs and T#3s for the horn; read Q after the call in the cyclic OB (`2858fe1bb0a9`, PDF 201-206). Recreate the networks according to siemens_lad.md.
- The HMI writes only three M10.0-M10.2 bits as pulses. Read Ready, CoastActive, Fault, RemoteSelect and command/feedback states for display.

## Mitsubishi FX3U

- X/Y use octal addressing; M0-M20 are non-retentive as configured. T0-T5 have a 100 ms time base; use K50, K10 for four watchdogs and K30 (`42ccf0ec3a21`, PDF 90-103). Contacts, OUT and branch connections follow PDF 185-204.
- X012-X014 in the exported IL are training rig proxies. For an actual HMI, use the available M21-M23 bits for the three pulses and replace the corresponding contacts in the separate implementation. The HMI reads M15, M14, M10, X007 and command/feedback states. Keep the area non-retentive and do not manually edit the library export.

## Mitsubishi FX5U

- Use GX Works3 and map tags/I/O according to the actual CPU. Contacts and OUT follow `31932c6bc71b`, PDF 55-56; timers follow PDF 138-139, with a time base selected to achieve 5000/1000/3000 ms. Verify timers, memory areas and non-retentive parameters on the target before compilation. Do not assume all FX3U addresses apply directly.

## CODESYS / IEC 61131-3

- Use program.st or program.plcopen.xml as the implementation input and assign I/O in the device configuration. Six independent IEC TON instances with PT T#5s, T#1s, T#3s respectively; call every scan and read Q after the call (`63b123cc9026`, PDF 40-41).
- Do not configure RETAIN for template variables; preserve edge memory across scans and reset it on cold start. The HMI writes command variables as pulses and only reads status variables.

## Training rig acceptance testing

Check hardwired emergency stop, overload, CB, electrical/mechanical interlocks, feedback contacts, control authority and actual stopping time before operation. The exported files have only been software-tested using library tools; they have not been imported/compiled in an IDE or run on an actual PLC. All page numbers refer to PDF pages in the repository.

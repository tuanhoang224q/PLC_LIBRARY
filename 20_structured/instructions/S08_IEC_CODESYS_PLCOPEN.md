# S08 · Phase 5.1, package 2

40 new records. These comprise 24 IEC Common Elements functions, signatures and blocks, 9 ST constructs, and 7 PLCopen Motion Part 1 v2.0 read blocks. Together with S07, the library has 91 source-verified records. ADD/SUB/MUL/DIV/CONCAT variants are identified by input signature, enabling lookup by the exact data type.

| Source in repository | Scope |
|---|---|
| `63b123cc9026` | PDF pp. 25, 29–30, 39–41. NE, BCD, 14 time-table rows, CTU/CTD/CTUD, TON/TOF/TP, RTC |
| `746a3f0dfafc` | PDF pp. 3–6. Assignment, FB call, RETURN, IF, CASE, FOR, WHILE, REPEAT, EXIT |
| `adac5d8d5f77` | PDF pp. 73–79. Axis position, velocity, torque, status, motion, information and errors |

### CODESYS cross-check

| Item | IEC 1996 excerpt | CODESYS Standard 3.5.22.0 |
|---|---|---|
| CTU | R, PV/CV of type INT. Counts up to the implementation's PVmax limit. Q is based on CV ≥ PV. | RESET, PV/CV of type WORD. The documentation describes PV as the upper counting limit. [CTU](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTU.html) |
| CTD | LD loads PV. PV/CV of type INT. Q when CV ≤ 0. | LOAD loads PV. PV/CV of type WORD. Q when CV = 0. [CTD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTD.html) |
| CTUD | R has priority over LD. PV/CV of type INT. QD when CV ≤ 0. | RESET/LOAD, PV/CV of type WORD, QD when CV = 0. The vendor documentation does not state the priority when both requests occur simultaneously. Verify on the runtime. [CTUD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTUD.html) |
| TON/TOF/TP | IN/PT, Q/ET. Use the IEC timing diagrams to check edges and delays. | Same primary pin names and BOOL/TIME types. [TON](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TON.html), [TOF](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TOF.html), [TP](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TP.html) |
| RTC | The diagram uses IN, while the description says EN. CDT is valid within the permitted time. | The signature uses EN. The documentation states that CDT returns to the original time at the falling edge. [RTC](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Miscellaneous/RTC.html) |
| Time addition/subtraction | Table 30 lists the TIME, DATE, TOD and DT signatures. | Cross-check the +/− pairs in the vendor table. CODESYS describes negative TIME/LTIME values as undefined. [ADD](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_add.html), [SUB](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_sub.html) |
| Extract DATE/TOD from DT | DATE_AND_TIME_TO_DATE and DATE_AND_TIME_TO_TIME_OF_DAY. | DT_TO_DATE and DT_TO_TOD. [Date/time conversions](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_date_to.html) |

Do not replace IEC CTU with the CTU profile that saturates at PV from Phase 4. For Motion blocks, check the Valid flag and the E extension pin in the installed version. PLCopen documentation names and types are not automatically the CODESYS SoftMotion interface.

The LD example is pin-connection notation. ST instructions have ST examples in their own syntax. The schema and sources have been checked. The examples have not been compiled in the IDE or run on a PLC.

The next package focuses on PLCopen Motion blocks for axis control and a version-specific SoftMotion cross-check. The three source documents remain INDEXED because only the scopes listed above have been extracted.

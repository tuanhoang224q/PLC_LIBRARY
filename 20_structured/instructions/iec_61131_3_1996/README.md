# Package S07 — IEC 61131-3 basic functions and blocks

51 `source_checked` records extracted from the Common Elements document (1996 excerpt), doc_id `63b123cc9026`. This is the first package in Phase 5.1, not completion of IEC/CODESYS/PLCopen.

| Group | Record count |
|---|---:|
| Single-variable numeric functions | 11 |
| Arithmetic and MOVE assignment | 7 |
| Shift/rotate and bit logic | 8 |
| Selection and comparison | 10 |
| Character strings | 9 |
| Type conversions | 2 |
| SR/RS/R_TRIG/F_TRIG | 4 |

Each JSON contains input/output types, semantics, usage conditions, limits, source pages, an ST example, and a symbolic LD box diagram. ANY_* labels are type groups and do not guarantee that every overload is available on every vendor platform. Mathematical domain conditions and recommendations to avoid out-of-range values are additional technical constraints. They are not descriptions of every runtime's error policy.

LD in this package is illustrative and is not exportable Ladder-IR 1.0. Ladder-IR currently supports a smaller subset. Do not add the new boxes to the exporter before extending the schema and tests. The ST examples have not been compiled. The records are not marked `target_tested`.

Validation: 51 JSON files conform to the schema; IDs/signatures are unique; doc_id and page numbers are valid; PDF hashes match the registry. A random sample of 6/51 items with seed 20261207 (DIV, CONCAT, SIN, XOR, SUB, SEL) was cross-checked against PDF page images 26–29. TRUNC, SR, RS, R_TRIG and F_TRIG were also checked on pp. 25, 38–39. Details are in tracking/s07_review_sample.json and knowledge_validation_iec_61131_3_1996.json.

The following differences must remain explicit:

- The source specifies an ANY_INT output for TRUNC. [Current CODESYS](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_trunc.html) describes a DINT output. Do not change the IEC signature to the CODESYS signature without recording the profile.
- F_TRIG in the source has a stored M state. Q on the first call depends on M and CLK and is not assumed to be always FALSE.
- The CTU table on p. 39 uses PVmax. This is work for the next package. Do not equate it with the CTU profile that saturates at the preset in the illustrative Phase 4 profile.
- Samples use only valid string indexes, ASCII, shift counts within the width, and arithmetic within the defined domain. Do not infer overflow, division-by-zero or out-of-range behavior.

Next package: NE, the remaining type conversions/time overloads, CTU/CTD/CTUD/TP/TON/TOF, followed by PLCopen Motion blocks and a CODESYS cross-check. The Common Elements document remains INDEXED because only part of it has been extracted.

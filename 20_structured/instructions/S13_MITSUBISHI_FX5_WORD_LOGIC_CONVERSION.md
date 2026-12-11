# Mitsubishi FX5 | Arithmetic variants, word logic and data conversion

Phase 5.2 package 4 adds 60 records with Ladder and ST examples from manual JY997D55801-AC, document ID `31932c6bc71b`. Each record specifies operands, execution behavior and source pages.

| Group | New items | PDF pages from 1 | Scope |
| --- | ---: | --- | --- |
| Arithmetic | 28 | 218–253 by instruction, 281–285 | 4 rising-edge variants of signed addition/subtraction, 16 unsigned addition/subtraction/multiplication/division variants, 8 unsigned increment/decrement variants |
| Word logic | 16 | 287, 289, 294, 296, 301, 303, 308, 310 | 16/32-bit AND, OR, XOR and XNOR, three-operand form |
| BCD conversion | 8 | 324–331 | `BCD(P)`, `DBCD(P)`, `BIN(P)`, `DBIN(P)` |
| Bit inversion and byte swapping | 8 | 407–409, 423–424 | `CML(P)`, `DCML(P)`, `SWAP(P)`, `DSWAP(P)` |

- The suffix `P` executes on the rising edge. When combined with unsigned operation, `P` precedes `_U`, for example `DIVP_U`.
- `DIV_U K7 K2 D30` writes quotient 3 to D30 and remainder 1 to D31. `DDIV_U` uses the D30–D31 pair for the quotient and D32–D33 for the remainder. Both forms require a divisor other than 0.
- `WAND D10 D14 D30` performs bitwise AND on the two source words and writes the result to D30. In ST, call `WAND(X0, D10, D14, D30)` and receive the ENO result.
- `BCD` encodes the number 1234 as bit pattern H1234. `BIN` decodes H1234 to the number 1234. Verify each 4-bit group is within 0–9 before decoding.
- `DSWAPP D30` swaps the two bytes within each word D30 and D31 once on the rising edge. For example, D30 changes from H1234 to H3412 and D31 from H5678 to H7856.

227 FX5 items passed schema and source checks. Results of the 6 PDF sample comparisons for this package are in `tracking/s13_review_sample.json`. The examples have not been compiled in GX Works3 or run on a PLC.

# Mitsubishi FX5 | Signed comparison and arithmetic

Phase 5.2 package 3 adds 60 records. Each JSON contains symbols, operands, examples and source PDF pages from JY997D55801-AC, document ID `31932c6bc71b`.

| Group | New items | PDF pages (from 1) | Usage |
| --- | ---: | --- | --- |
| Signed comparison contacts | 36 | 58, 195–199 | `LD` at the start of the rung, `AND` in series and `OR` in parallel. The prefixes `LDD`, `ANDD`, `ORD` are used for 32-bit data. |
| Signed block comparisons | 12 | 59, 208–213 | `BKCMP` uses 16-bit data. `DBKCMP` uses 32-bit data. Each pair of elements writes one result bit. |
| Signed addition, subtraction, multiplication, division | 12 | 218–219, 224–225, 230–231, 236–237, 240–241, 244–245, 248–249, 252–253 | Level-triggered addition/subtraction. Multiplication/division have both level-triggered and rising-edge `P` variants. |

Example comparing four pairs of 32-bit numbers. Reserve D10–D17 and D30–D37 for the sources, M20–M23 for the results.

```text
Ladder: X0 → DBKCMP<> D10 D30 M20 K4
ST:     eno_result := DBKCMP_NE(X0, D10, D30, 4, M20);
```

In Ladder, the destination precedes the element count. In ST, the element count precedes the destination and EN comes first. Native comparison instructions in ST require GX Works3 1.035M or later according to the manual. ST examples in the contact group use expressions equivalent to the rung.

| Instruction | Destination area starting at D30 |
| --- | --- |
| `ADD`, `SUB` | D30 |
| `DADD`, `DSUB`, `MUL(P)` | D30–D31 |
| `DMUL(P)` | D30–D31 contain the low 32 bits, D32–D33 contain the high 32 bits |
| `DIV(P)` | D30 contains the quotient, D31 contains the remainder |
| `DDIV(P)` | D30–D31 contain the quotient, D32–D33 contain the remainder |

The four basic instructions `ADD`, `SUB`, `MUL`, `DIV` are used in Ladder. Standard functions with the same names have separate signatures in ST. Division examples use a divisor other than 0 and a quotient within the destination's representable range.

Schema and source checks for all 167 FX5 items. A sample of 6/60 new items was cross-checked against PDF images in `tracking/s12_review_sample.json`. The examples have not been compiled in GX Works3 or run on a PLC.

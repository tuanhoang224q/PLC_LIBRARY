# Mitsubishi FX5 | Bit processing and standard function blocks

S14 adds 60 records from manual JY997D55801-AC, document ID `31932c6bc71b`. This is the fifth package within the FX5 scope of Phase 5.2.

| Group | New items | PDF pages from 1 |
| --- | ---: | --- |
| Two-operand word logic | 16 | 64–65, 286, 288, 293, 295, 300, 302, 307, 309 |
| Bit processing and range reset | 12 | 314–323 |
| Unsigned 32-bit comparison contacts | 18 | 58, 198–199 |
| Standard functions and blocks | 14 | 1335, 1337, 1339, 1374–1387, 1391–1396 |

- `DXOR D10 D30` reads the source pair D10–D11 and destination pair D30–D31, then writes the result to the destination pair. The same mnemonic has a three-operand record for Ladder, ST and FBD/LD.
- `BSETP D30 K6` in Ladder sets bit 6 at D30. ST calls `BSETP(X0, 6, D30)`. `BRST(P)` and `BKRST(P)` also place the destination address before the index or count in Ladder, and after the index or count in ST.
- `DTEST D10 K20 M20` copies bit 4 of D11 to M20. `ORD>_U` compares within the range 0 to 4294967295.
- The standard group includes `SEL`, `MIN`, `MAX`, `LIMIT`, two latch blocks, two edge detection blocks, three counters and three timers. The vendor's standard timers in this package use 100 ms increments. Declare a separate instance for each block.

## Results and scope

287 items passed schema, signature and source checks. The five packages have cross-checked PDF images for 29/287 items, including 6 samples in S14. The examples have not been compiled in GX Works3 or run on a PLC.

The extended catalog identifies 18 unsigned 16-bit comparison contacts and 36 block comparison variants, including signed rising-edge and unsigned variants. These groups remain available for direct reference in the manual on PDF pages 58–59, 195–197 and 208–213. The next phase is 5.3, focusing on differences between Mitsubishi FX3 and FX1/FX2 and FX5.

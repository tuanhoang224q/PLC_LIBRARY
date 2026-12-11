# S11 · Mitsubishi FX5, package 2 Phase 5.2

59 new records from manual JY997D55801-AC, `doc_id=31932c6bc71b`. All page numbers below are physical PDF page numbers. Combined with S10, the Mitsubishi FX5 group has 107 records.

| Content | Items | PDF pages |
|---|---:|---|
| Bit and word shifts, SFT through WSFL(P) | 22 | 165–184 |
| Master control and sequence termination/stopping | 5 | 185–194 |
| Three-bit output comparisons, CMP/DCMP/ZCP/DZCP | 16 | 200–207 |
| Signed in-place increment/decrement, 16/32 bit | 8 | 281–285 |
| MOV/DMOV/BMOV/FMOV and P variants | 8 | 403–406, 413–416 |

### Points to preserve during program generation

- CMP/DCMP use `d` when s1 > s2, `d+1` when equal and `d+2` when s1 < s2. For ZCP/DZCP, the three bits indicate whether s3 is below, within or above the range, respectively. The middle range includes both limits. The three bits retain their previous results if the instruction does not execute. If the application needs to distinguish old and new data, use a validity condition or an intentional reset.
- The suffix `_U` selects unsigned comparison. The `P` variant executes once on the rising edge. Increment/decrement variants in this package are signed.
- For SFTR/SFTL/WSFR/WSFL shift instructions, Ladder uses `s,d,n1,n2`, ST uses `EN,s,n1,n2,d`. `n2` must not exceed `n1`. The fill source and shift destination range must not overlap.
- BMOV transfers a range of elements, FMOV fills with the same value. Both use `s,d,n` in Ladder and `EN,s,n,d` in ST. BMOV has specific rules when the source and destination overlap.
- MC/MCR define execution regions. The state when MC is OFF depends on the device type and some control instructions still execute. END and FEND are described in Ladder. STOP affects the entire CPU and resets Y outputs.

59 items passed schema, signature and source checks, with 6 randomly selected items directly cross-checked against PDF images. The examples have not been compiled in GX Works3 or tested on a PLC.

The next package prioritizes remaining comparison contacts and block comparisons on PDF pages 195–199, 208–213, followed by binary addition/subtraction/multiplication/division on pages 214–253. [Mitsubishi FX5 manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d55801/jy997d55801ac.pdf)

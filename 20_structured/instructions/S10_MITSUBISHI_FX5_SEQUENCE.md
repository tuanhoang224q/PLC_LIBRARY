# S10 · Mitsubishi FX5, package 1 Phase 5.2

48 records from chapter 6 of manual JY997D55801-AC, `doc_id=31932c6bc71b`, physical PDF pages 120–164. Ladder symbols and execution order were cross-checked against JY997D55701-M, `doc_id=51d7829ad405`, PDF pages 44–45 for the relevant items.

| Group | Items |
|---|---:|
| Basic and pulse contacts, including negated pulse contacts | 18 |
| Block connections, result storage and logic result conversion | 8 |
| Standard OUT/SET/RST, pulse coils, state inversion | 8 |
| Standard and retentive timers | 6 |
| Counter C and long counter LC | 2 |
| Annunciator | 6 |

- FX5 timer resolution is selected by instruction. OUT uses 100 ms, OUTH uses 10 ms and OUTHS uses 1 ms. For example, 1 second corresponds to presets 10, 100, 1000. T resets to 0 when the rung is OFF, while ST retains elapsed time. The setting table and processing section specify different lower limits, so the samples use 1 to 32767 and note that K0 requires separate verification.
- OUT C and OUT LC increment on the rising edge. The FX5 table specifies unsigned 16-bit presets for C and 32-bit presets for LC. ST uses OUT_C for both, distinguished by Coil. Signed or high-speed LC counting according to configuration uses UDCNTF and will be covered in another package.
- Negated pulse contacts are TRUE in scans except for the specified edge. PLS/PLF write a pulse bit, while MEP/MEF convert the entire preceding logic result to a pulse. ALT toggles each scan while the condition is ON, and ALTP toggles on the rising edge.
- ANB/ORB have only Ladder examples as supported by the manual. LD/LDI/AND/ANI/OR/ORI have equivalent ST expressions. The examples use FX5 syntax from the manual and require CPU/project verification before compilation. The Phase 4 Ladder-IR converter has a separate FX3U profile.

S10 checks include schema, uniqueness, SHA-256 and source pages, with 5/48 sampled items cross-checked against the PDF. GX Works3 or PLC execution has not been tested.

The next package starts with Sequence instructions after PDF page 164 and basic instructions in source order, prioritizing comparison, data transfer and arithmetic. Reference [FX5 manual JY997D55801-AC](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d55801/jy997d55801ac.pdf).

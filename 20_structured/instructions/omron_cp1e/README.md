# Omron CP1E — S30, Lane C, package 1

56 records from *CP1E CPU Unit Instructions Reference Manual W483*, doc_id `a06e9257be1d`. Page numbers are physical PDF pages (1-based). Main scope pp.41–68; p.38 defines differentiation notation. Merged operand table cells checked against the original PDF text layer. Function codes are stored in `constraints` because the instruction schema has no dedicated field. Prefix suffixes in file IDs: `_up` (@), `_down` (%), `_immediate` (!), `_immediate_up` (!@), `_immediate_down` (!%).

| Section | PDF pages | Records |
| --- | --- | ---: |
| Sequence Input: LD/AND/OR and confirmed variations | 41–48 | 24 |
| AND LD, OR LD, NOT, UP, DOWN | 49–53 | 5 |
| OUT/OUT NOT, TR | 54–56 | 5 |
| KEEP and DIFU/DIFD | 57–64 | 6 |
| SET/RSET and variations | 65–66 | 12 |
| SETA/RSTA and upward differentiated forms | 67–68 | 4 |
| **Total** | | **56** |

## Limits and review

- The variations tables for LD NOT, AND NOT and OR NOT list edge forms which conflict with p.41 and their Precautions. Only the ordinary and immediate forms are included. Twelve disputed signatures are deferred.
- The DIFU example prose p.62 contradicts p.61 on edge direction. DIFD p.63 uses B in the table and R in the symbol. KEEP p.57 lists TR OK while p.56 restricts TR to LOAD/OUTPUT. See per-record constraints and `tracking/s30_review_sample.json` (lanes.C).
- IL coding excerpts are from the manual where available; LD describes the source diagrams, symbols or function when the extracted example is incomplete. No ST example is supplied in these sections. No CX-Programmer compile or PLC test; status `source_checked` only.
- Next package begins at SETB/RSTB (pp.69–70); including the eight variations here would exceed 60. Note RSTB code discrepancy p.69 vs p.439. Sequence Control, Timer and Counter, Comparison and Data Movement remain pending.

Validate with `python tools/validate_knowledge.py --group omron_cp1e --no-report`.

## S31 Lane A – package 2a

51 new records from W483 (doc_id a06e9257be1d), physical pages 69–126. SETB/RSTB variants (8), Sequence Control (13), Timer/Counter (18), equality input comparison forms (12), before any existing-record skips. Stopped at the equality operator-family boundary (pp.124–126); 60 remaining input comparison variants and comparison pp.127–143 deferred. No ST example in this scope. NOP is IL only. LD examples describe source symbols or diagrams where the text layer does not supply a complete rung. See `tracking/s31_review_sample.json` (lanes.A) for source discrepancies and PDF review samples. No PLC target test.

Validator: official command fails literal matching for AND=SL (p.456 line break) and LD=S (p.125 grouped notation, omitted in p.459 index). Supplemental schema, provenance, and source-aware mnemonic check passes. See review.json. Validator source unchanged.

## S31 Lane B – package 2b
57 new W483 records, physical PDF pp.144–188 (notation p.38; Appendix A p.457 for @ASR).
- Data Movement pp.144–162: 24.
- Data Shift pp.163–182: 25.
- Binary Increment/Decrement pp.183–188: 8.
- Function codes in constraints; differentiation and immediate refresh have separate IDs. No ST examples; LD diagram transcriptions; no target test.
- Manual discrepancies: MOVD, SFTR, WSFT, ASR, NASL/NSLL and NASR/NSRL control data, increment/decrement example wording. See individual constraints and Lane B review.
- Next package begins at p.189 (++B/++BL and --B/--BL), then Symbol Math pp.194–220. Adding the entire BCD group here would exceed 60 records.
- Validate with python tools/validate_knowledge.py --group omron_cp1e --no-report.

## S32 Lane A – package 3a

60 new W483 input comparison records (doc_id a06e9257be1d, physical pp.124–126, index pp.456–461). Five relations (<>, <, <=, >, >=), each with LD/AND/OR and UINT, UDINT, INT, DINT forms. Completes 72 input comparison variants together with S31 equality records. AND< and AND<S use the source LD sample; other entries describe source symbols. No ST example or target test. Review p.125 OR left-bus wording, and C1/C2 labels. All 60 index mnemonics verified; p.461 used for OR > and >= forms. See `tracking/s32_review_sample.json`.

Validator: PASS (224 group records at validation, --no-report).

## S32 Lane B – package 3b

58 new W483 records, doc_id a06e9257be1d, physical PDF pages 127–143 and 189–205. Time comparison (18), other comparison (12), BCD increment/decrement (8), symbol math addition (16), binary subtraction without carry (4). Separate @ and ! variations where confirmed. No ST examples; LD symbols/diagrams transcribed; no target test.

- Function codes, operand areas, types and flags recorded in each JSON.
- Manual conflicts: A351/A352 time comparison example, !CPSL availability, TCMP zero flag parenthetical, BCMP result label, ZCP signedness, BCD table labels, subtraction function codes and flag wording. See Lane B review.
- TST/TSTN not found in W483. Next subsection starts at physical p.206 (-C/-CL); remaining subtraction/multiply/divide deferred to respect 60-record limit.
- Validate with python tools/validate_knowledge.py --group omron_cp1e --no-report.

- Official validator FAIL: AssertionError: AND=DT (W483 p.456 wraps DT onto a separate line). Supplemental in-memory validator with only DT suffix whitespace accommodation PASS (320 group records, all 58 Lane B records); no shared tool/report changes. Checklist, crossref IDs, review samples and UTF-8 check PASS.

## S32 Lane C - package 3c

38 new W483 records (doc_id a06e9257be1d), physical PDF pp.221-264. Conversion 18, Logic 16, Special Math 4. Ordinary and @ forms only. NEGL, SIGN, XNRW and XNRL absent in the assigned pages. No ST example; LD symbols/diagrams transcribed from source; no target test. Manual conflicts and ten PDF review samples are in `tracking/s32_review_sample.json`. Next section starts at p.265 (Floating-point Instructions).

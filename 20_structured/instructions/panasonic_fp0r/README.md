# Panasonic FP0R — Phase 5, Package 1 (S30-D)

Source: FP0R Control Unit Command Manual WUME-FP0RPGR-01, doc_id `cf83f16babc5`. Physical PDF pages, 1-based.

| Scope | Pages | Records |
| --- | --- | ---: |
| Chapter 2 Sequence Basic Instructions | 38–69 | 16 |
| Chapter 3 Basic Function | 72–103 | 11 |
| Chapter 4 Control | 106–122 | 8 |
| Sections 9.1–9.2 Compare Contact | 182–185 | 12 |
| Total | | 58 (47 + 11 symbol variants) |

Chapter 1 (18–21) is used only to look up steps. The 11 slash or arrow symbol variants (ST/, /, AN/, OR/, DF/, ST↑/↓, AN↑/↓, OR↑/↓) were initially left in draft by the regex validator. S30 corrected the validator and included them in the group (Claude cross-checked the device table on p.45 against the PDF text layer). Review is in tracking/s30_review_sample.json (lanes.D). Section 9.3 onward is deferred to a later package. Chapters 5–8 are outside this package's scope.

LD examples describe the rungs or conditions shown in the source. IL is recorded only when code is printed in the source. No ST is provided in the extracted sections. The source_checked records have not been compiled or run on a PLC. Source discrepancies and limitations are documented in constraints and review.json. Operand table cells were lost during Markdown extraction, so the proposed samples require PDF review.

Validation: `python tools/validate_knowledge.py --group panasonic_fp0r --no-report` — PASS (58 records).

# S31 - package 2

Source: cf83f16babc5, physical PDF pages 123-180 and 186-200. 56 new records: step ladder (6), subroutine (3), interrupt (3), special settings (2), comparison contacts (42). SYS1 covers six modes in one signature. LD examples describe source diagrams; no ST supplied. See `tracking/s31_review_sample.json` (lanes.C) for discrepancies, skipped entries and PDF review candidates. No PLC execution testing.

# S32 - package 3a (Lane D)

Source: cf83f16babc5, physical PDF pages 201–244 (instruction details 202–243; steps p23; execution p869). 18 new data-transfer records, covering all 18 listed instructions including P13. No duplicates. LD examples transcribe source diagrams; no ST/IL supplied. See `tracking/s32_review_sample.json` (lanes.D) for source discrepancies and review candidates. No PLC compilation or runtime testing.

# S32 - package 3b (Lane E)

Source: cf83f16babc5, physical PDF pages 245-318; step list pp24-25. 34 new records: chapter 11 binary arithmetic (18), chapter 12 BCD arithmetic (16). F-number distinguishes signatures. Original LD format crops in figures/; no ST given. F32/F33 and F52/F53 return quotient and store remainder in DT90015 (and DT90016 for 32-bit). See `tracking/s32_review_sample.json` (lanes.E) for source discrepancies. No PLC execution testing. Next: chapter 13, p319.

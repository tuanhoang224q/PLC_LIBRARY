# Panasonic FP0R — GĐ 5, gói 1 (S30-D)

Nguồn: FP0R Control Unit Command Manual WUME-FP0RPGR-01, doc_id `cf83f16babc5`. Trang PDF vật lý, 1-based.

| Phạm vi | Trang | Bản ghi |
| --- | --- | ---: |
| Chương 2 Sequence Basic Instructions | 38–69 | 16 |
| Chương 3 Basic Function | 72–103 | 11 |
| Chương 4 Control | 106–122 | 8 |
| Mục 9.1–9.2 Compare Contact | 182–185 | 12 |
| Tổng | | 58 (47 + 11 biến thể ký hiệu) |

Chương 1 (18–21) chỉ dùng tra steps. 11 biến thể dấu / hoặc mũi tên (ST/, /, AN/, OR/, DF/, ST↑/↓, AN↑/↓, OR↑/↓) ban đầu để draft do regex validator; S30 đã sửa validator và đưa vào nhóm (Claude đối chiếu bảng thiết bị tr.45 với lớp chữ PDF). Review ở tracking/s30_review_sample.json (lanes.D). Mục 9.3 trở đi để gói sau. Chương 5–8 chưa thuộc phạm vi gói.

Ví dụ LD mô tả rung hoặc điều kiện từ nguồn, IL chỉ ghi khi có mã in trong nguồn. Không có ST trong các mục đã trích. Các bản ghi source_checked chưa biên dịch hoặc chạy PLC. Các mâu thuẫn và giới hạn nguồn được ghi tại constraints và review.json. Bảng operand bị mất ô khi trích Markdown; cần rà lại PDF các mẫu đề xuất.

Kiểm tra: `python tools/validate_knowledge.py --group panasonic_fp0r --no-report` — PASS (58 records).

# S31 - package 2

Source: cf83f16babc5, physical PDF pages 123-180 and 186-200. 56 new records: step ladder (6), subroutine (3), interrupt (3), special settings (2), comparison contacts (42). SYS1 covers six modes in one signature. LD examples describe source diagrams; no ST supplied. See `tracking/s31_review_sample.json` (lanes.C) for discrepancies, skipped entries and PDF review candidates. No PLC execution testing.

# S32 - package 3a (Lane D)

Source: cf83f16babc5, physical PDF pages 201–244 (instruction details 202–243; steps p23; execution p869). 18 new data-transfer records, covering all 18 listed instructions including P13. No duplicates. LD examples transcribe source diagrams; no ST/IL supplied. See `tracking/s32_review_sample.json` (lanes.D) for source discrepancies and review candidates. No PLC compilation or runtime testing.

# S32 - package 3b (Lane E)

Source: cf83f16babc5, physical PDF pages 245-318; step list pp24-25. 34 new records: chapter 11 binary arithmetic (18), chapter 12 BCD arithmetic (16). F-number distinguishes signatures. Original LD format crops in figures/; no ST given. F32/F33 and F52/F53 return quotient and store remainder in DT90015 (and DT90016 for 32-bit). See `tracking/s32_review_sample.json` (lanes.E) for source discrepancies. No PLC execution testing. Next: chapter 13, p319.

# Luồng D – kiểm toán GĐ 7.4

## Phương pháp và nền kiểm tra

Seed 20261209. Đã đọc CLAUDE.md và GOAL_MAP.md. Chọn mẫu phân tầng theo category trong mỗi nhóm: đọc JSON theo thứ tự đường dẫn, dùng random.Random(seed), đảo thứ tự category đã sắp xếp và các bản ghi, lấy luân phiên. PLCopen gồm 13 Part 1 và toàn bộ 2 Part 4.

Đối chiếu văn bản trích xuất theo marker trang PDF 1-based và registry. Kiểm tên/mnemonic, toán hạng, kiểu, hướng, thiết bị, dải, hành vi, constraints, ví dụ và nguồn. Nếu bảng thiết bị bị mất dấu hoặc sơ đồ không có trong văn bản thì đánh dấu unverifiable khi không có lỗi độc lập đã xác nhận. Các mâu thuẫn đã ghi trong manual không tính là lỗi dữ liệu.

Lệnh nền `python tools/validate_knowledge.py --group <group> --no-report` đã trả PASS schema_and_provenance cho cả năm nhóm: iec_61131_3_1996 (84), plcopen_motion_part1_v2 (45), plcopen_motion_part4_v2 (2), mitsubishi_fx5 (287), panasonic_fp0r (166). Đã sửa lỗi encoding của notes ở lần ghi đầu. Không import/compile hoặc chạy PLC thật.

## Tiến độ thực tế

- IEC: 15 bản ghi, 12 ok, 1 issue, 2 unverifiable; FOR thiếu constraint, RTC đã ghi lỗi manual.
- PLCopen: 15 bản ghi, 6 ok, 9 issue; kiểm nguyên văn 9 trích dẫn trước khi ghi. Tổng 30 bản ghi, 10 phát hiện.
- FX5 lô 1: 10 bản ghi, 7 ok, 3 issue; Python kiểm nguyên văn PASS. Tổng 40 bản ghi, 13 phát hiện.
- FX5 lô 2–3: 10 bản ghi, 5 ok, 5 issue; Python kiểm nguyên văn PASS. Tổng 50 bản ghi, 18 phát hiện.
- FX5 lô 4–5: 10 bản ghi, 6 ok, 4 issue; Python kiểm nguyên văn PASS. Tổng 60 bản ghi, 22 phát hiện.
- FP0R lô 1: 5 bản ghi, 2 issue, 3 unverifiable; Python kiểm nguyên văn PASS. Tổng 65 bản ghi, 24 phát hiện.
- FP0R lô 2: 5 bản ghi, 1 ok, 2 issue, 2 unverifiable; Python kiểm nguyên văn PASS. Tổng 70 bản ghi, 26 phát hiện.
- FP0R lô 3–4: 10 bản ghi, 3 ok, 1 issue, 6 unverifiable; Python kiểm trích dẫn và ID duy nhất trả `PASS 80 27`.
- Kiểm cuối bằng Python: mở CSV/JSON, kiểm ID, schema phát hiện, liên kết issue, registry, marker trang của mọi nguồn, trích dẫn nguyên văn và UTF-8 không BOM; mở rộng bằng chứng 10 bản ghi. Kết quả thực tế: `PASS 80 unique records, findings linkage, registry, source page markers, quote substrings, UTF-8 no BOM`. Có 34 đoạn trích được kiểm.

## Tổng hợp

| Nhóm | Kiểm | ok | issue | unverifiable | Tỷ lệ issue trong mẫu xác minh được | Wilson 95% thô |
|---|---:|---:|---:|---:|---:|---:|
| IEC | 15 | 12 | 1 | 2 | 7.7% | 1.4–33.3% |
| PLCopen | 15 | 6 | 9 | 0 | 60.0% | 35.7–80.2% |
| FX5 | 30 | 18 | 12 | 0 | 40.0% | 24.6–57.7% |
| FP0R | 20 | 4 | 5 | 11 | 55.6% | 26.7–81.1% |
| Tổng | 80 | 40 | 27 | 13 | 40.3% | 29.4–52.3% |

Tỷ lệ lỗi xác nhận trên toàn mẫu: 27/80 = 33.8%. Nếu cả 13 bản ghi chưa xác minh đều có lỗi thì giới hạn trên là 50.0%. Tỷ lệ này mô tả mẫu phân tầng lấy luân phiên, chưa có trọng số theo quy mô category và chưa đại diện cho toàn bộ thư viện. Khoảng Wilson chỉ là ước lượng thô trên 67 bản ghi xác minh được.

Severity: high 6, medium 21, low 0. Cause: missing_data 27, wrong_data 0, retrieval 0. Tất cả phát hiện cần người dùng duyệt trước khi đề xuất được áp dụng.

## Ưu tiên và giới hạn

Ưu tiên mở rộng PLCopen (9/15) và FX5 (12/30), tập trung vào ràng buộc chuyển động, thiết bị, cờ lỗi và hành vi theo scan. Với FP0R, cần đối chiếu trực quan bảng thiết bị/sơ đồ PDF cho 11 bản ghi chưa xác minh rồi mới mở rộng. IEC có 2 bản ghi cần đối chiếu bổ sung. Không suy diễn ô bảng mất dấu từ OCR. Chưa kiểm toán tùy chọn aliases_en.json. Không nâng mức kiểm chứng hoặc thay đổi tri thức.

Chỉ ghi ba file trong tracking/_parallel/D/. Không tự duyệt, không áp dụng sửa, không git add/commit.

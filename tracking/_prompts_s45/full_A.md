HÃY THỰC HIỆN NGAY bằng công cụ (sửa file, chạy lệnh), không dừng ở "kế hoạch", không dừng trước khi xong phần kiểm tra. Trả lời cuối ngắn gọn.

# Bối cảnh
Repo PLC_LIBRARY (thư mục làm việc hiện tại): thư viện tri thức cho AI lập trình PLC. Tiếng Việt cho văn bản; mã/ID tiếng Anh. Đọc nhanh trước: CLAUDE.md (mục Quy tắc dữ liệu, GĐ 6.x, 8.1), GOAL_MAP.md mục GĐ 7, 20_structured/schemas/LADDER_IR_SPEC.md và ANALOG_V1_NOTES.md, 30_templates/G10_textbook_projects/README.md (quy ước mẫu).
Đang làm GĐ 7.1–7.3, chia 5 luồng song song (A–E) ghi vào các file KHÁC NHAU. CHỈ được tạo/sửa file thuộc phạm vi luồng của bạn (ghi ở cuối). Không sửa file nào khác, không sửa tracking/registry.csv, không đụng 00_raw/, không chạy git commit/add.

# Quy tắc chung
- Mọi tri thức trích từ tài liệu phải ghi nguồn: doc_id (12 ký tự) + số trang PDF 1-based. Văn bản trích xuất ở 10_processed/text/<nhóm>/<doc_id>.md (dấu `<!-- page: N -->`); tra doc_id ở tracking/registry.csv. Sandbox của bạn không đọc được 60_index/library.db — đọc các file .md đó. Không bịa nguồn/trang; nếu không xác minh được thì ghi rõ "thiết kế thêm, không có nguồn".
- Không tuyên bố đã kiểm trên PLC thật/IDE. Mức kiểm chứng tối đa: software_checked.
- Mã hoá UTF-8 không BOM. Windows hay biến ký tự "–", "→", chữ có dấu thành "?" khi ghi qua shell: ghi file bằng công cụ ghi file/Python với encoding='utf-8', rồi grep kiểm lại không có ký tự "?" chen giữa chữ (regex [0-9A-Za-z]\?[0-9A-Za-z] hoặc từ tiếng Việt bị hỏng).
- Ghi tiến độ vào tracking/_parallel/<LUỒNG>/notes.md ngay từ đầu và sau mỗi lô nhỏ (kết quả lệnh kiểm tra, quyết định, điểm cần người duyệt, việc chưa xong). Nếu bị ngắt, sản phẩm trên đĩa vẫn dùng được.
- Không đếm "đột biến bị bắt"/"pass" theo lời mình: chạy lệnh thật và dán số thật vào notes.md.
- Không sửa đáp án/bộ đề hiện có (50_eval/eval_v0.json) để nâng điểm.
- Kết thúc: liệt kê file tạo/sửa, lệnh kiểm tra đã chạy + kết quả thật, điểm chưa chắc chắn.
# LUỒNG A – GĐ 7.1: `40_rules/` (quy tắc an toàn, đặt tên, cấu trúc chương trình)
Phạm vi ghi: thư mục `40_rules/` (mới) và tracking/_parallel/A/.

Mục tiêu: bộ quy tắc mà AI PHẢI theo khi sinh code PLC, cô đọng, kiểm tra được. Rút từ: quy ước thực tế đã dùng trong 82 mẫu (đọc README các nhóm 30_templates/G01..G10, 00_conformance, các `vendor_*.md`, tools/plc_lint.py L001–L012), 20_structured/schemas, và tài liệu nguồn trong kho (tìm đoạn nói về an toàn, E-stop, interlock, đặt tên, cấu trúc chương trình, scan cycle, retentive, tại: IEC 61131-3 (nhóm 17_PLCOPEN, 63b123cc9026), PLC Handbook 6a68d631c972, Lessons In Industrial Instrumentation 22256a8f4e25, manual FX5/S7-1200/VC trong registry). Mỗi quy tắc có nguồn tài liệu (doc_id + trang) HOẶC ghi `source: "repo_convention"` + tên mẫu minh hoạ.

Tạo:
1. `40_rules/README.md` – mục lục, cách dùng, độ ưu tiên (MUST/SHOULD/MAY), cách liên kết với lint/validate.
2. `40_rules/SAFETY.md` – quy tắc an toàn bắt buộc (khoảng 20–30 mục): E-stop/mạch an toàn là phần cứng độc lập; Stop ưu tiên và dùng tiếp điểm NC (healthy=TRUE); khoá chéo cứng tải loại trừ; reset sau lỗi theo cạnh, không tự chạy lại; mất tín hiệu analog → trạng thái an toàn; watchdog/timeout bước; không tự khởi động lại khi cấp điện; không ghi output ở nhiều nơi; tách Auto/Manual; giới hạn analog; chống chia 0; không dùng REAL ==; thiếu thông tin an toàn thì HỎI người dùng, không đoán; từ chối/cảnh báo với ứng dụng an toàn tính mạng (cần PLC an toàn/SIL) ... Mỗi mục: id (S-01…), mức, nội dung, lý do, nguồn, cách kiểm (lint id L0xx nếu có / "kiểm bằng testcase" / "rà soát người").
3. `40_rules/NAMING.md` – chuẩn đặt tên biến/POU/timer/counter, tiền tố I/O, quy ước hậu tố trạng thái (…OK, …Fault, …Req, …Cmd), tên địa chỉ vendor (FX3U/FX5/S7-1200/CODESYS) và bảng ánh xạ symbol→địa chỉ. Dựa theo cách đặt tên đang dùng trong các mẫu (thống kê thật bằng script rồi tóm tắt, không đoán).
4. `40_rules/PROGRAM_STRUCTURE.md` – cấu trúc chương trình: thứ tự rung (đọc input → trạng thái → điều kiện → lệnh → output), quy ước một coil ghi một nơi, khởi động nguội, retentive, cạnh lên dựng bằng bit nhớ, timer phi-retentive, tách xử lý lỗi, cấu trúc cho máy tuần tự (one-hot), cho analog (scale → lọc → so sánh → hysteresis), cho truyền thông (driver trừu tượng). Kèm 5–8 mẫu có sẵn làm ví dụ chuẩn (đường dẫn).
5. `40_rules/CODE_OUTPUT_CHECKLIST.md` – checklist AI phải đi qua trước khi trả code cho người dùng (hỏi đủ thông tin → tra nguồn → ST + Ladder → validate_code → khai giả định, địa chỉ, cold-start → nêu giới hạn chưa thử PLC thật → trích nguồn).
6. `40_rules/rules.json` – bản máy đọc của mọi quy tắc: [{id, file, level, title, text, rationale, source:{doc_id,pages}|"repo_convention", check:{type:"lint"|"testcase"|"manual"|"property", ref}}]. Có `version`.
7. `tools/validate_rules.py` – kiểm: JSON hợp lệ, id duy nhất, id trong rules.json khớp tiêu đề trong các .md, doc_id tồn tại trong tracking/registry.csv và trang nằm trong số trang của tài liệu (registry có cột pages hoặc dùng file .json cạnh .md), check.ref kiểu lint phải là id có thật trong tools/plc_lint.py (LINT_RULES hoặc tên tương đương; chấp nhận L013–L030 dự trữ cho luồng E nhưng ghi cảnh báo). Có `--self-test`.
Kiểm tra: `python tools/validate_rules.py` và `python tools/validate_rules.py --self-test` phải 0 lỗi. Với ≥10% quy tắc có nguồn, mở trang PDF/văn bản và xác nhận nội dung khớp.

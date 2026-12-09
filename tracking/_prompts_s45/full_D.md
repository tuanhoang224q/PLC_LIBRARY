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
# LUỒNG D – GĐ 7.3: parser + trình thông dịch ST (cho `validate_code` kiểm ST viết tay)
Phạm vi ghi: `tools/st_parser.py`, `tools/st_interp.py`, `tools/fixtures/st/` (mới), `tools/plc_validate.py` (chỉ phần ST, xem dưới), tracking/_parallel/D/. Không sửa plc_lint.py (luồng E).

Hiện `tools/evaluate_templates.py` có `STTemplateModel` chỉ chạy được ST do exporter sinh ra, và plc_validate báo "ST tự viết (chưa có parser, GĐ 7.3)". Hãy làm parser thật cho tập con ST (profile CODESYS Standard) đủ cho code PLC cơ bản:
- Lexer/parser (viết tay, không thêm thư viện ngoài; Python 3 stdlib, jsonschema đã có): comment `(* *)` và `//`, PROGRAM/FUNCTION_BLOCK(chỉ gọi, không định nghĩa nếu quá lớn)/VAR/VAR_INPUT/VAR_OUTPUT/VAR_GLOBAL…END_VAR (có AT %IX0.0 và giá trị khởi tạo), kiểu BOOL/INT/DINT/REAL/TIME + khai báo TON/TOF/TP/CTU/CTD/R_TRIG/F_TRIG; biểu thức đủ ưu tiên toán tử IEC (NOT, **, *, /, MOD, +, -, <,>,<=,>=,=,<>, AND/&, XOR, OR), hằng T#500ms/T#1s/…, TRUE/FALSE, số, hằng REAL, ép kiểu INT_TO_REAL… ; câu lệnh gán, IF/ELSIF/ELSE, CASE, FOR, WHILE, REPEAT, gọi FB có tham số `inst(IN:=…, PT:=…)` và truy cập `inst.Q`, `inst.ET`, `inst.CV`; RETURN/EXIT.
- Lỗi cú pháp: thông báo tiếng Việt có dòng:cột và trích dòng (không crash); đa lỗi nếu làm được.
- Phân tích ngữ nghĩa nhẹ: biến chưa khai báo, gán sai kiểu, ghi vào VAR_INPUT/hằng, gọi FB sai tham số, đọc `inst.Q` chưa gọi, chia cho 0 không bảo vệ (cảnh báo), vòng lặp không kết thúc (giới hạn bước).
- Trình thông dịch scan-based (`tools/st_interp.py`): `STProgram.scan(inputs, dt_ms) -> dict` cùng giao diện với STTemplateModel hiện có (đọc evaluate_templates.py), mô phỏng TON/TOF/TP/CTU/CTD/R_TRIG/F_TRIG đúng IEC (xem 20_structured/instructions/iec_61131_3_1996 và S08 notes), kiểu INT 16 bit/DINT 32 bit tràn có xử lý nhất quán với ladder_ir (xem check_number), REAL float.
- Kiểm tra chéo: với MỌI mẫu 30_templates/G*/*/program.st (82 mẫu), parser phải parse không lỗi và chạy toàn bộ testcases.json cho cùng kết quả như mô hình hiện tại (viết `python tools/st_interp.py --check-templates` in số mẫu/ca qua; đây là bài kiểm đúng đắn quan trọng nhất).
- Tích hợp vào `tools/plc_validate.py`: thêm nhận file `.st` (ST viết tay) — `python tools/plc_validate.py prog.st --interface <json hoặc testcases.json>` kiểm cú pháp + ngữ nghĩa, và nếu có testcases thì chạy; cập nhật NOT_TESTED để bỏ dòng "ST tự viết"; kiểm hàm `validate_code` mà tools/mcp_server.py gọi (đọc cách gọi, KHÔNG sửa mcp_server.py; ghi vào notes.md điểm Claude cần nối).
- Fixtures: tools/fixtures/st/ ≥ 15 file ok và ≥ 25 file lỗi (kèm .expect ghi mã/ thông điệp lỗi mong đợi), kèm `python tools/st_parser.py --self-test` chạy tất cả.
Kiểm tra bắt buộc: `python tools/st_parser.py --self-test`, `python tools/st_interp.py --self-test`, `python tools/st_interp.py --check-templates`, `python tools/plc_validate.py --self-test`, `python tools/evaluate_templates.py` (không được hỏng). Dán số thật vào notes.md.

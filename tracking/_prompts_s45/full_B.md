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
# LUỒNG B – GĐ 7.2 (phần 1): thêm ~40 câu eval nhóm instruction / address / cross / manual
Phạm vi ghi: `50_eval/parts/B_items.json` (mới) và tracking/_parallel/B/.

Đọc 50_eval/README.md, 50_eval/eval_v0.json (44 câu mẫu, đủ schema: id, group, lang, style, question, answer, facts, sources, checks), tools/evaluate_eval.py (cách kiểm gold + nguồn + checks). File của bạn là JSON `{"part":"B","items":[...]}` với item cùng schema, id bắt đầu bằng "B" (B01…), KHÔNG trùng nội dung câu hỏi của eval_v0.
Yêu cầu bộ ~40 câu: instruction ~16, address ~12, cross (khác biệt giữa dòng/hãng, dùng 20_structured/crossref/instruction_equivalents.json) ~8, manual ~4. Phủ nhiều hãng/dòng có dữ liệu: IEC/CODESYS, PLCopen Motion, Mitsubishi FX5/FX3U/FX1N/FX2N, Siemens S7-1200/S7-200 SMART (+ PID_Compact + mã lỗi), Veichi VC, Omron CP1E/CP1H, Panasonic FP0R, AutomationDirect DL405. ≥ 60% tiếng Việt, ≥ 30% style "paraphrase" (không chứa mnemonic trong câu hỏi). Mỗi câu: đáp án lấy từ dữ liệu có cấu trúc ở 20_structured/ (instructions, memory_maps, error_codes, crossref) và đã đối chiếu trang nguồn trong 10_processed/text; `sources` đúng doc_id + trang; `facts` là nhóm cách viết tương đương (ý ≤3 ký tự khớp nguyên từ); `checks` gọi MCP (get_instruction / map_address / get_error_code / search_manual) với as literal/translated, expect đúng id/region có thật. Chạy thử check bằng `python tools/mcp_server.py call <tool> '<json>'` để chắc chắn expect đúng (search_manual cần library.db: sandbox của bạn không đọc được → nếu không chạy được, ghi check search_manual theo mẫu v0 và đánh dấu trong notes.md "chưa chạy thử").
Kiểm tra: viết script tạm (ngoài repo hoặc trong tracking/_parallel/B/) import hàm kiểm gold của tools/evaluate_eval.py (không sửa file đó) để chạy trên file của bạn; mọi câu phải qua kiểm gold (doc_id/trang/id bản ghi/vùng nhớ tồn tại). Đối chiếu tay ≥10% câu với trang PDF. Ghi kết quả thật vào notes.md.

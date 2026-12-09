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
# LUỒNG C – GĐ 7.2 (phần 2): ~30 đề code có test case + bộ chấm `tools/evaluate_code_eval.py`
Phạm vi ghi: `50_eval/code/` (mới), `tools/evaluate_code_eval.py` (mới), tracking/_parallel/C/. KHÔNG sửa 30_templates/.

Mục tiêu: đề bài viết code PLC (ST + Ladder-IR) cho AI giải, chấm tự động bằng test case mô phỏng. Mỗi đề là thư mục `50_eval/code/<id>/` gồm:
- `task.json`: {id, lang "vi"|"en", style "keyword"|"paraphrase", difficulty 1–3, family (vd "FX3U"|"CODESYS"|"S7-1200"), profile ("core_scan_v1"|"analog_v1"), question (đề bài như người dùng nói: mô tả I/O, hành vi, điều kiện an toàn; KHÔNG liệt kê rung sẵn), interface: danh sách biến bắt buộc {name,type,role} (AI phải dùng đúng tên input/output này để chấm), source_hint {doc_id,pages} hoặc "design", requires:["interlock","stop_priority",…] tuỳ chọn, rubric_notes}.
- `testcases.json`: cùng định dạng testcases.json của các mẫu (xem 30_templates/G10_textbook_projects/*/testcases.json): scan_ms, invariants, cases với steps/in/scans/expect/expect_each. Test phải đủ chặt: có ca bình thường, ca biên, ca an toàn (stop ưu tiên, khoá chéo, mất tín hiệu nếu analog), ca cold start.
- `reference.ladder.json`: lời giải chuẩn hợp lệ Ladder-IR, qua `python tools/plc_validate.py <file> --testcases <testcases.json>` không lỗi, lint 0 error.
Nguồn đề: (a) ~15 đề từ khái niệm trong giáo trình (PLC Handbook 6a68d631c972, Lessons In Industrial Instrumentation 22256a8f4e25, tìm trang thật bằng đọc 10_processed/text/20_TEXTBOOKS/*.md), (b) ~15 đề từ 5 dự án sa bàn cũ trong 00_raw/21_PROJECTS (xem 30_templates/G09_projects/README.md "Khác bản gốc" để biết cái gì đã làm; đề mới phải là biến thể nhỏ hơn, KHÁC các mẫu đã có trong 30_templates/ — kiểm tên và mô tả). Đa dạng: đèn/relay/motor, đếm, timer, tuần tự 3–5 bước, báo động, analog scale/ngưỡng/hysteresis, đảo chiều, luân phiên. ≥50% đề tiếng Việt; ≥20% paraphrase. Chỉ dùng tính năng profile hỗ trợ.
Bộ chấm `tools/evaluate_code_eval.py`: 
 - `python tools/evaluate_code_eval.py` → với mọi đề chạy reference qua schema + lint + testcases (dùng tools/plc_validate.py / evaluate_templates.run_case, import chứ đừng sao chép), in bảng, ghi tracking/code_eval_reference.json.
 - `--answers <thư mục>`: chấm lời giải ứng viên `<id>.ladder.json` (và tuỳ chọn `<id>.st` — nếu tools/st_parser.py tồn tại thì chạy, nếu chưa thì báo "ST chưa chấm" chứ không lỗi): điểm = schema ok + interface khớp (đủ biến, đúng kiểu/role) + % test case qua + lint error = 0; xuất JSON điểm từng đề, từng nhóm.
 - `--mutate-check`: với mỗi đề, bỏ lần lượt từng contact trên coil output của reference (có thể import logic từ tools/mutate_templates.py) và báo số đột biến không bị test bắt; mục tiêu ≥85% bị bắt, phần lọt phải có lý do trong notes.md. Nếu lọt nhiều → tăng chặt test.
 - `--self-test`.
Kiểm tra: chạy lệnh thật, dán số thật. Reference của mọi đề phải qua 100%.

TIẾP TỤC luồng B: lượt trước bị dừng giữa chừng. Đọc tracking/_parallel/B/notes.md và các file đã tạo trong phạm vi luồng, KIỂM TRA chúng rồi LÀM TIẾP/hoàn thiện các bước còn thiếu cho tới khi xong toàn bộ (không làm lại từ đầu phần đã đúng, không dừng sau khảo sát).

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Luồng B – Kiểm tính toàn vẹn tri thức và CI. Phạm vi ghi: `tools/check_library.py`, `tools/ci.py`, `tracking/optimization/integrity_*.json|md`.
1. Đọc các validator có sẵn (tools/validate_knowledge.py, validate_memory_map.py, validate_rules.py, ladder_ir.py, evaluate_templates.py, plc_templates.py, knowledge_issues.py, verification_levels.py, status.py) để KHÔNG làm trùng; chỉ thêm kiểm còn thiếu.
2. `tools/check_library.py` (chỉ đọc) kiểm toàn thư viện, mỗi lỗi có mã + đường dẫn + chi tiết:
   - Truy vết nguồn: mọi bản ghi trong 20_structured (instructions, memory_maps, error_codes, crossref, aliases_en.json) và 30_templates (README/vendor_*.md có doc_id), 40_rules/rules.json, 50_eval: doc_id tồn tại trong tracking/registry.csv và không phải DUP/SKIP; trang nằm trong 1..số trang (lấy từ 10_processed/text/<nhóm>/<doc_id>.json hoặc số mốc page trong .md); trang có văn bản (không rỗng).
   - Bản ghi trùng: id trùng; cùng (vendor/family, mnemonic, chữ ký operands) ở 2 file; alias trỏ id không tồn tại; crossref trỏ id không tồn tại hoặc nhóm sai.
   - Chữ ký lệnh: operands có name/role/data_types; mnemonic khớp file/id quy ước của nhóm; languages hợp lệ.
   - Vùng nhớ: dải start<=end, không chồng lấn trong cùng model/area trừ khi ghi chú, radix hợp lệ.
   - Mẫu: mỗi template có đủ program.ladder.json, ST, IL, PLCopen XML, Siemens, testcases.json, README; số mẫu khớp tracking/templates_done.csv.
   - Đồng bộ: instructions_done.csv ↔ file JSON (thiếu/thừa), verification level hợp lệ.
   Có `--json`, `--only <check>`, mã thoát ≠0 khi có lỗi mức error; mức warning không làm fail. Chạy thật trên repo, ghi `tracking/optimization/integrity_report.json` + `integrity_report.md` (đếm theo mã, 20 ví dụ đầu mỗi mã). KHÔNG sửa dữ liệu; lỗi thật ghi vào báo cáo để Claude xử lý.
3. `tools/ci.py`: chạy tuần tự các kiểm tra hồi quy có sẵn + check_library, chế độ `--quick` (nhanh, < 2 phút: self-test các module, validate_knowledge mọi nhóm --no-report, validate_memory_map, validate_rules, check_library, knowledge_issues check, verification_levels check) và `--full` (thêm evaluate_ladder, evaluate_templates mọi nhóm, evaluate_code_eval, evaluate_eval, evaluate_mcp_tools). In bảng PASS/FAIL + thời gian, ghi `tracking/optimization/ci_last.json`. Lệnh cần DB (evaluate_eval, search) đánh dấu SKIP khi không mở được DB thay vì FAIL. Chạy `--quick` thật và báo kết quả. Ghi danh sách lệnh vào notes để Claude chạy `--full` ngoài sandbox.

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Luồng H – Tool đối chiếu lệnh tương đương và kiểm độ phủ tri thức. Phạm vi ghi: `tools/crossref_lookup.py` (mới, hàm + CLI), `tracking/optimization/coverage_report.*`, `50_eval/retrieval_en.json` chỉ KHÔNG sửa (đọc). KHÔNG sửa mcp_server.py/dữ liệu.
1. `tools/crossref_lookup.py`: nhận id lệnh hoặc (mnemonic, family) → trả các lệnh tương đương hãng khác từ `20_structured/crossref/instruction_equivalents.json` (compact: id, vendor, family, mnemonic, ghi chú ngắn, doc_id+trang), có lọc `--vendor`, kiểm id tồn tại trong 20_structured/instructions, chiều ngược (từ id hãng B tìm A), `--self-test`. 12 ca "related" trong `50_eval/retrieval_en.json` hiện bị SKIP vì chưa có tool: chạy chúng thật bằng module này và báo Hit@1/Hit@5.
2. Báo cáo độ phủ tri thức (script `tools/coverage_report.py`, chỉ đọc): theo hãng/family: số lệnh, tỷ lệ có alias tiếng Anh (aliases_en.json), có operands đầy đủ kiểu dữ liệu, có constraints, có ví dụ, có crossref; vùng nhớ (hãng/model nào CÓ/KHÔNG có bảng: ví dụ FX5 chưa có memory map), mã lỗi theo nhóm, mẫu theo nhóm; tài liệu nguồn trong registry chưa có bản ghi cấu trúc nào (liệt kê doc_id, tiêu đề, trạng thái) = "tài liệu chưa dùng"; khoảng trống ưu tiên (xếp theo độ quan trọng với lập trình). Ghi `coverage_report.json` + `.md`. Mọi số do script sinh thật.

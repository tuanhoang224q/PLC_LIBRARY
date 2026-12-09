TIẾP TỤC luồng D: lượt trước bị dừng giữa chừng. Đọc tracking/_parallel/D/notes.md và các file đã tạo trong phạm vi luồng, KIỂM TRA chúng rồi LÀM TIẾP/hoàn thiện các bước còn thiếu cho tới khi xong toàn bộ (không làm lại từ đầu phần đã đúng, không dừng sau khảo sát).

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Luồng D – Benchmark truy xuất tiếng Anh. Phạm vi ghi: `tools/benchmark_retrieval.py`, `50_eval/retrieval_en.json`, `tracking/optimization/retrieval_baseline.*`.
1. Đọc tools/mcp_server.py (get_instruction, map_address, get_error_code, get_template, search_manual), tools/search.py, 20_structured/instructions/aliases_en.json, crossref.
2. Tạo `50_eval/retrieval_en.json` (~150 truy vấn, CHỈ tiếng Anh/mnemonic), gold sinh từ dữ liệu thật, chia loại: exact_mnemonic (mỗi nhóm lệnh ≥8, gồm mnemonic ký hiệu và biến thể như DMOV/MOVP, F32), english_alias (dùng câu mô tả kỹ thuật tiếng Anh viết lại, KHÔNG chép nguyên alias), family_filter (cùng mnemonic khác hãng/family phải ra đúng bản ghi), signature (truy vấn theo kiểu operand/chức năng), address (map_address), error_code, related (crossref: từ id một hãng tìm tương đương hãng khác), manual_page (search_manual: gold doc_id+trang lấy từ source của bản ghi; ghi rõ cần DB), template (get_template query tiếng Anh). Ghi cách sinh gold để tránh rò rỉ (paraphrase không chứa nguyên chuỗi alias).
3. `tools/benchmark_retrieval.py`: chạy bộ truy vấn qua hàm MCP, đo hit@1, hit@5, MRR theo loại và theo nhóm/hãng; DB lỗi → SKIP. `--out`, `--compare`. Chạy thật, ghi `tracking/optimization/retrieval_baseline.json` + `.md`: điểm theo loại, danh sách truy vấn trượt + nguyên nhân (alias thiếu, xếp hạng, filter family không khớp chuỗi, mnemonic ký hiệu, biến thể P/D…). Đề xuất sửa cụ thể (ưu tiên sửa ranking/khớp chính xác trong code; alias chỉ từ manual nguồn) nhưng KHÔNG sửa mcp_server.py hay dữ liệu.

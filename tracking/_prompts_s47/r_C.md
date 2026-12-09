TIẾP TỤC luồng C: lượt trước bị dừng giữa chừng. Đọc tracking/_parallel/C/notes.md và các file đã tạo trong phạm vi luồng, KIỂM TRA chúng rồi LÀM TIẾP/hoàn thiện các bước còn thiếu cho tới khi xong toàn bộ (không làm lại từ đầu phần đã đúng, không dừng sau khảo sát).

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Luồng C – Đo baseline MCP (TRƯỚC khi tối ưu). Phạm vi ghi: `tools/measure_mcp.py`, `tracking/optimization/mcp_baseline.*`, `50_eval/mcp_bench.json`.
1. Đọc tools/mcp_server.py (8 tool) và tools/evaluate_mcp_tools.py.
2. Tạo `50_eval/mcp_bench.json`: ~60 lời gọi tool đại diện, đầu vào tiếng Anh/mnemonic (không tiếng Việt), phủ: get_instruction theo mnemonic chính xác (≥5 hãng), theo query tiếng Anh, full=True/False; map_address (FX3U, FX5, S7-1200, S7-200 SMART, Omron, FP0R, Veichi); get_error_code; list_sources; search_manual (ghi rõ cần DB); get_template (tìm + lấy từng định dạng); validate_code (ladder + ST nhỏ); convert_ladder. Mỗi lời gọi có `expect` kiểm được bằng máy (id/doc_id/trang/khóa có mặt) lấy từ dữ liệu thật trong repo.
3. `tools/measure_mcp.py`: gọi trực tiếp hàm trong mcp_server (import), đo cho từng lời gọi: kích thước JSON (bytes, ký tự), token ước lượng (chars/4; nếu có tiktoken thì thêm cl100k, ghi rõ là ước lượng), độ trễ (median của 3 lần), đúng/sai theo expect, số lần lặp metadata (ví dụ cùng source path/doc title lặp trong một kết quả), các trường lớn nhất (top 5 khóa theo bytes). Tổng hợp theo tool: median/p90/max bytes, tokens, latency, accuracy. Tham số `--out`, `--tag`, `--compare <file cũ>` (so 2 lần đo, in chênh lệch %). Lời gọi lỗi DB → SKIP, không tính sai.
4. Chạy thật, ghi `tracking/optimization/mcp_baseline.json` + `.md` (bảng theo tool, top 10 lời gọi nặng nhất, phân tích: phần nào có thể nén – lặp metadata, trường dài, nhiều định dạng trả cùng lúc). Đề xuất progressive disclosure cụ thể cho từng tool (tham số mới, mặc định compact, fields, pagination, section/format) nhưng KHÔNG sửa mcp_server.py.

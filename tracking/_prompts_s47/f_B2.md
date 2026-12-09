HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

LUỒNG B2 (tiếp tục sau khi luồng cũ A/B bị ngắt do mất đăng nhập; sản phẩm cũ đã có trên đĩa, KIỂM TRA rồi làm tiếp, không làm lại). Ghi tracking/_parallel/B2/notes.md. Chỉ ghi các file nêu dưới đây.
Phạm vi ghi: tools/check_library.py, tracking/optimization/integrity_report.json|md. Việc: báo cáo hiện có 21 error SOURCE_PAGE_MISSING (vd 50_eval/mcp_bench.json 'chưa khai báo trang nguồn') và 3 warning MEMORY_OVERLAP_REVIEW. Với từng nhóm lỗi: xác định là lỗi dữ liệu thật hay checker quá chặt (đọc file nguồn thật, đối chiếu 10_processed). Nếu checker sai thì sửa checker (file bench/eval là dữ liệu kiểm thử: chỉ cần doc_id hợp lệ, trang tùy chọn → nên là warning/info); nếu dữ liệu sai thì giữ error và ghi rõ trong báo cáo (không sửa dữ liệu). Chạy 'python tools/check_library.py --self-test' rồi chạy toàn thư viện, sinh lại báo cáo. Xác nhận đủ các nhóm kiểm trong prompt gốc tracking/_prompts_s47/r_B.md mục 2 (đọc để đối chiếu, thiếu thì bổ sung).

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

LUỒNG A2 (tiếp tục sau khi luồng cũ A/B bị ngắt do mất đăng nhập; sản phẩm cũ đã có trên đĩa, KIỂM TRA rồi làm tiếp, không làm lại). Ghi tracking/_parallel/A2/notes.md. Chỉ ghi các file nêu dưới đây.
Phạm vi ghi: tracking/optimization/drafts/DEVELOPMENT.md và tracking/optimization/drafts/coverage_check.json. Việc: (1) với MỌI lệnh python/powershell trong DEVELOPMENT.md, xác minh cú pháp bằng '--help' hoặc đọc argparse trong tools/ (không chạy lệnh nặng), sửa lệnh sai; (2) viết script nhỏ trong tracking/_parallel/A2/ liệt kê doc_id (12 hex), tên file, mnemonic, địa chỉ, đường dẫn xuất hiện trong CLAUDE.md gốc mà KHÔNG có trong DEVELOPMENT.md ∪ drafts/CLAUDE_domain.md; ghi kết quả coverage_check.json; bổ sung vào DEVELOPMENT.md phần còn thiếu cho tới khi rỗng hoặc có lý do (ví dụ nội dung chỉ lịch sử). Không sửa file khác.

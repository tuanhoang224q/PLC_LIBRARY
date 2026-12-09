HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

LUỒNG A1 (tiếp tục sau khi luồng cũ A/B bị ngắt do mất đăng nhập; sản phẩm cũ đã có trên đĩa, KIỂM TRA rồi làm tiếp, không làm lại). Ghi tracking/_parallel/A1/notes.md. Chỉ ghi các file nêu dưới đây.
Phạm vi ghi: tracking/optimization/drafts/CLAUDE_minimal.md (hiện RỖNG, phải viết: cấu hình C, ≤60 dòng: giao tiếp tiếng Việt, tra cứu bằng tiếng Anh/mnemonic, gọi MCP list_sources trước, luôn trích doc_id+trang, giữ khác biệt hãng/CPU/firmware, đầu ra code gồm ST + Ladder, trỏ DEVELOPMENT.md), kiểm lại CLAUDE_domain.md (cấu hình B, không lịch sử/quy trình), rồi chạy 'python tools/inventory_instructions.py' sinh lại tracking/optimization/inventory.json|md có bytes/token ước lượng (chars/4) của 4 bản nháp so với gốc (CLAUDE.md, SKILL.md). Đọc CLAUDE.md gốc để viết đúng. Không sửa DEVELOPMENT.md/SKILL_compact.md.

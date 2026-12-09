HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

LUỒNG A3 (tiếp tục sau khi luồng cũ A/B bị ngắt do mất đăng nhập; sản phẩm cũ đã có trên đĩa, KIỂM TRA rồi làm tiếp, không làm lại). Ghi tracking/_parallel/A3/notes.md. Chỉ ghi các file nêu dưới đây.
Phạm vi ghi: tracking/optimization/drafts/SKILL_compact.md và tracking/_parallel/A3/. Việc: so sánh từng dòng .claude/skills/plc-programming/SKILL.md với SKILL_compact.md; mọi ràng buộc kỹ thuật (tên tool MCP, thứ tự quy trình, quy tắc trích nguồn, ST+Ladder, giới hạn) phải còn; liệt kê bảng 'ràng buộc gốc → có trong compact?' vào tracking/_parallel/A3/constraints.md; bổ sung phần thiếu; đo bytes trước/sau. Không sửa file khác.

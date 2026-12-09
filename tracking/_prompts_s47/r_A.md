TIẾP TỤC luồng A: lượt trước bị dừng giữa chừng. Đọc tracking/_parallel/A/notes.md và các file đã tạo trong phạm vi luồng, KIỂM TRA chúng rồi LÀM TIẾP/hoàn thiện các bước còn thiếu cho tới khi xong toàn bộ (không làm lại từ đầu phần đã đúng, không dừng sau khảo sát).

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Luồng A – Kiểm kê và phân loại chỉ dẫn cho agent. Phạm vi ghi: `tracking/optimization/inventory.*`, `tracking/optimization/drafts/`, `tools/inventory_instructions.py`.
1. Viết `tools/inventory_instructions.py`: liệt kê mọi văn bản agent đọc: CLAUDE.md, GOAL_MAP.md, `.claude/skills/**/SKILL.md`, `.mcp.json`, `40_rules/*.md` + rules.json, `20_structured/schemas/*.md`, README nhóm trong 20_structured/instructions/*/ và 30_templates/*/ (chỉ README cấp nhóm), `20_structured/**/S??_*.md`, `tracking/SESSION_LOG.md`, `tracking/*README*.md`, `tracking/proposals/README.md`. Mỗi file: bytes, số dòng, ước lượng token (chars/4 và ghi rõ là ước lượng), số heading; phát hiện đoạn trùng lặp (câu/dòng ≥60 ký tự xuất hiện ở ≥2 file, chuẩn hoá khoảng trắng) và "mức dùng thực tế" = số lần đường dẫn file được nhắc trong CLAUDE.md/SKILL.md/tools/*.py (tham chiếu tĩnh, ghi rõ hạn chế).
2. Phân loại từng mục/đoạn (theo heading hoặc bullet) của CLAUDE.md, SKILL.md, GOAL_MAP.md vào: redundant (đã có trong code/dữ liệu – ghi chỗ), enforceable (kiểm được bằng máy – ghi validator đã có hoặc cần viết), domain (tri thức PLC thiết yếu), judgment (phán đoán kỹ thuật không tự động được), historical. Ghi `tracking/optimization/inventory.json` (máy đọc: file, section, class, evidence, bytes) và `inventory.md` (bảng tổng hợp theo class, top trùng lặp, đề xuất). Phân loại bằng đọc thật, có lý do ngắn.
3. Viết bản nháp (KHÔNG thay file thật) trong `tracking/optimization/drafts/`:
   - `CLAUDE_minimal.md` (cấu hình C): chỉ dẫn gốc tối thiểu cho truy xuất tri thức (≤ 60 dòng): giao tiếp tiếng Việt, tra cứu bằng tiếng Anh/mnemonic, gọi MCP list_sources trước, luôn trích doc_id+trang, giữ khác biệt hãng/CPU/firmware, đầu ra code gồm ST + Ladder, trỏ tới DEVELOPMENT.md cho việc phát triển thư viện.
   - `CLAUDE_domain.md` (cấu hình B): minimal + chỉ các mục class=domain/judgment cần cho truy xuất và hiểu tri thức (ví dụ khác biệt FX3U/FX5 timer, Siemens addressing byte, Veichi bát phân, REAL→INT…), không có lịch sử/quy trình phát triển.
   - `DEVELOPMENT.md`: toàn bộ phần phát triển thư viện (quy trình phiên, ingest, Codex, lệnh validator từng nhóm, lịch sử theo GĐ rút gọn) – nội dung giữ đủ, sắp xếp theo chủ đề thay vì theo phiên; mục nào là enforceable thì ghi lệnh kiểm tra tương ứng.
   - `SKILL_compact.md`: bản rút gọn của SKILL.md giữ nguyên các ràng buộc kỹ thuật.
   Ghi bytes/token ước lượng của từng bản nháp so với gốc vào inventory.md. Mọi tri thức PLC, ràng buộc hãng, ví dụ, nguồn trong CLAUDE.md phải còn ở ít nhất một bản nháp (kiểm bằng script: liệt kê doc_id, tên file, mnemonic, địa chỉ xuất hiện trong CLAUDE.md gốc mà không có trong DEVELOPMENT.md ∪ CLAUDE_domain.md; kết quả phải rỗng hoặc có lý do).

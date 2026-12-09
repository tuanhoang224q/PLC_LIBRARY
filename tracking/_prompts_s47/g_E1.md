TIẾP TỤC/LÀM MỚI luồng E1. Lượt trước chưa tạo được sản phẩm; hãy làm TOÀN BỘ tới khi xong, ghi notes sớm.

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd), Windows, Python 3. Không có `rg`. Sandbox không mở được `60_index/library.db` (nếu cần tìm kiếm FTS thì ghi rõ trong notes là phần đó phải để Claude chạy; dùng `10_processed/text/<nhóm>/<doc_id>.md` với mốc `<!-- page: N -->` thay thế).

Bối cảnh: đang tối ưu PLC_LIBRARY thành thư viện tri thức nhẹ, chính xác, có nguồn cho AI agent: độ chính xác tri thức, truy xuất chỉ bằng thuật ngữ/mnemonic tiếng Anh, tiết kiệm token, truy vết nguồn (doc_id + trang), hiệu năng MCP, dễ bảo trì. KHÔNG mở rộng thành ứng dụng lập trình PLC tự động. KHÔNG làm tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động.

Quy tắc cứng:
- Chỉ tạo/sửa file trong phạm vi luồng của bạn (nêu bên dưới) và `tracking/_parallel/<luồng>/`. KHÔNG sửa `20_structured/`, `30_templates/`, `00_raw/`, `CLAUDE.md`, `GOAL_MAP.md`, `.claude/`, `tools/mcp_server.py`, registry/checklist. KHÔNG git commit.
- KHÔNG bịa số liệu: mọi con số trong báo cáo phải do script bạn chạy thật sinh ra; ghi lệnh đã chạy.
- Ghi `tracking/_parallel/<luồng>/notes.md` ngay từ đầu và sau mỗi bước nhỏ (cầu nối hay ngắt luồng). File UTF-8 không BOM; kiểm không có "?" thay cho "–" hay dấu tiếng Việt.
- Script mới phải có `--self-test` và chạy được bằng `python tools/<tên>.py`.
- Kết thúc bằng bảng tóm tắt kết quả thật + danh sách file đã tạo.

Hợp đồng chung cho hai luồng E1/E2 (ablation). Ba cấu hình chỉ dẫn: A = CLAUDE.md + .claude/skills/plc-programming/SKILL.md hiện tại; B = tracking/optimization/drafts/CLAUDE_domain.md; C = tracking/optimization/drafts/CLAUDE_minimal.md. Hai nhiệm vụ: T1 = lấy chữ ký lệnh, operands, ràng buộc, địa chỉ vùng nhớ và trang manual cho một family chỉ định; T2 = lấy mẫu chương trình phù hợp + tri thức kỹ thuật hỗ trợ. 3 bản lặp × 2 nhiệm vụ × 3 cấu hình = 18 lượt.
Định dạng gold (E1 tạo, E2 đọc): `50_eval/ablation/gold/T1.json` và `T2.json`:
{"task":"T1","prompt":"<đề cho agent, tiếng Anh>","family":"...","expect":{"instruction_ids":[...],"mnemonics":[...],"operand_names":[...],"constraint_keywords":[[...],[...]],"addresses":[{"text":"...","area":"..."}],"sources":[{"doc_id":"...","pages":[a,b]}],"vendor_terms":[...],"forbidden_terms":["tên hãng/family sai"]}} ; T2 thay `instruction_ids` bằng `template_ids` và thêm `template_files`.
Thang điểm (pre-register): chính xác kỹ thuật 35, liên quan truy xuất 25, trích nguồn 20, đúng theo hãng 15, đầy đủ 5.
Lưu ý quan trọng: ĐỌC ÍT. Chỉ mở đúng vài bản ghi cần thiết (không đọc cả thư mục, không đọc CLAUDE.md dài, SESSION_LOG, GOAL_MAP); luồng trước đã hết ngữ cảnh vì đọc quá nhiều.

Luồng E1 – chỉ tạo `50_eval/ablation/PREREGISTRATION.md` và `50_eval/ablation/gold/T1.json`, `T2.json` (đăng ký trước, ngày 2026-12-09, KHÔNG chạy thí nghiệm). Phạm vi ghi: `50_eval/ablation/` ngoại trừ tools. PREREGISTRATION gồm: giả thuyết; 2 nhiệm vụ cụ thể chọn từ dữ liệu thật (T1: một lệnh có biến thể rõ giữa hãng, ví dụ FX5 DMOV hoặc TON — tự chọn và xác minh bản ghi + trang trong 20_structured; T2: một mẫu trong 30_templates như luân phiên bơm hay sao-tam giác nếu có); gold đầy đủ theo hợp đồng; 18 lượt, thứ tự ngẫu nhiên có seed ghi trước; rubric từng tiêu chí (phần tự động / phần giám khảo độc lập); đo riêng token/thời gian/số lời gọi MCP/file đã đọc; quy tắc quyết định (giữ cấu hình lớn chỉ khi median +≥2 điểm hoặc ngăn lỗi kỹ thuật nghiêm trọng — định nghĩa "nghiêm trọng" cụ thể; ngang nhau thì chọn ít token); ẩn danh hoá. Mọi trường trong gold phải kiểm lại với bản ghi thật (doc_id, trang, operands).

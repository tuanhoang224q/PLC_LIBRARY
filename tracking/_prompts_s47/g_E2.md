TIẾP TỤC/LÀM MỚI luồng E2. Lượt trước chưa tạo được sản phẩm; hãy làm TOÀN BỘ tới khi xong, ghi notes sớm.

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

Luồng E2 – chỉ tạo `tools/run_ablation.py` và `tools/grade_ablation.py` (phạm vi ghi: hai file này, `50_eval/ablation/runs/`, `50_eval/ablation/selftest/`). Gold thật do luồng E1 tạo song song ở `50_eval/ablation/gold/` (có thể chưa có khi bạn chạy): đừng đợi, hãy lập trình theo hợp đồng và tự thử bằng gold giả trong `50_eval/ablation/selftest/`.
- run_ablation.py: đọc gold T1/T2 → sinh 18 thư mục `50_eval/ablation/runs/<mã ngẫu nhiên>/prompt.md` (nhúng nội dung chỉ dẫn của cấu hình + đề; dặn agent chỉ dùng công cụ `python tools/mcp_server.py call <tool> @file.json` và đọc 20_structured/30_templates, KHÔNG đọc CLAUDE.md/GOAL_MAP/SESSION_LOG/50_eval/tracking trừ khi cấu hình tự nhúng), bảng ánh xạ bí mật `key.json` (mã → nhiệm vụ, cấu hình, lặp), thứ tự ngẫu nhiên theo seed cố định; `--print` in lệnh codex (`codex.exe exec -C <repo> -s workspace-write -m chatgpt-web/gpt-6.2-sol -c model_reasoning_effort=high -o <out> - < prompt`, 5 chạy đồng thời); KHÔNG chạy Codex. `--self-test`.
- grade_ablation.py: chấm tự động theo rubric hợp đồng (id/mnemonic, operands, ràng buộc theo từ khóa, địa chỉ, doc_id+trang, template id, thuật ngữ hãng, phạt forbidden_terms); audit `run.log` (đếm lời gọi `mcp_server.py call`, file đã đọc, đọc file cấm, token ước lượng chars/4); xuất bảng ẩn danh và, khi cho `--key`, median theo cấu hình + quy tắc quyết định (≥2 điểm hoặc lỗi nghiêm trọng, ngang nhau chọn ít token). `--self-test` với ≥2 câu trả lời giả (đúng/sai) chứng minh phân biệt được. Báo thật kết quả self-test.

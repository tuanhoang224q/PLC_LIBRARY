HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt. Repo PLC_LIBRARY (cwd). Đọc CLAUDE.md mục "GĐ 7.4" và `tracking/proposals/README.md`, `tools/fixtures/proposals/valid_set.json`, `20_structured/schemas/knowledge_proposal.schema.json`.

Nhiệm vụ: với MỖI phát hiện kiểm toán trong file đầu vào (danh sách JSON; mỗi mục có issue_id, record, doc_id, pages, evidence, suggested_fix), lập ĐỀ XUẤT sửa `tracking/proposals/<issue_id>.json` để bổ sung phần còn thiếu/sai vào bản ghi `20_structured/instructions/<nhóm>/<record>.json` (tìm file bằng `id` = record; đọc kỹ bản ghi hiện có).

Quy tắc cứng:
- CHỈ dùng nội dung có trong trang PDF nguồn: đọc `10_processed/text/<nhóm>/<doc_id>.md` (mốc `<!-- page: N -->`), tự đọc lại đoạn đó, KHÔNG dựa riêng vào "suggested_fix". Nếu nguồn không chứng minh được phần nào thì bỏ phần đó và ghi vào notes. Không bịa, không suy diễn ngoài nguồn.
- Dùng op `set` (hoặc `add`-kiểu mà README cho phép) trên trường đã có (ví dụ constraints / notes / reset_behavior / operands[i].description). `old` phải khớp nguyên văn giá trị hiện tại; `value` = giá trị mới giữ nguyên nội dung cũ và thêm phần bổ sung ngắn, đúng ngôn ngữ của bản ghi (tiếng Việt như các bản ghi cùng nhóm; thuật ngữ/tên tham số giữ tiếng Anh). Mỗi op có `source` {doc_id, pages:[đầu,cuối]} khớp trang chứng minh. Một đề xuất có thể có nhiều op nhưng chỉ trên bản ghi của issue đó.
- Với phát hiện "wrong_data": sửa đúng chỗ sai; với "missing_data": bổ sung.
- KHÔNG sửa trực tiếp bất kỳ file nào trong 20_structured/, KHÔNG ghi tracking/approvals.csv, KHÔNG chạy `apply_proposal.py apply`, KHÔNG đổi trạng thái issue, KHÔNG git commit. `created_by` = "codex-agent"; `rationale` tiếng Việt, nêu trang nguồn.
- Sau khi viết mỗi đề xuất chạy: `python tools/apply_proposal.py validate tracking/proposals/<issue_id>.json` và `python tools/apply_proposal.py plan tracking/proposals/<issue_id>.json`; sửa tới khi PASS. Cuối cùng `git status --short 20_structured` phải rỗng.
- Cẩn thận ký tự: ghi file UTF-8 không BOM, không để "–"/dấu tiếng Việt biến thành "?"; kiểm lại bằng cách đọc file.
- Ghi tiến độ vào `tracking/_parallel/<tên luồng>/notes.md` ngay từ đầu và sau mỗi đề xuất (issue_id, kết quả validate/plan, phần nào bị bỏ vì nguồn không chứng minh). Kết thúc bằng bảng issue_id → PASS/FAIL.

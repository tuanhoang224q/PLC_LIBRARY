# Quy tắc sinh code PLC — GĐ 7.1

Phiên bản 1.0.0. Đọc trước khi sinh code và trước bàn giao; dùng cùng schema, mẫu và manual đúng target. Bộ quy tắc là tiêu chí kiểm tra phần mềm, không thay đánh giá an toàn máy hay nghiệm thu thực tế.

| Tài liệu | Phạm vi |
|---|---|
| [SAFETY](SAFETY.md) | S-01…S-26, bảo vệ và phản ứng lỗi |
| [NAMING](NAMING.md) | N-01…N-08, tên và địa chỉ |
| [PROGRAM_STRUCTURE](PROGRAM_STRUCTURE.md) | P-01…P-18, scan và tổ chức logic |
| [CODE_OUTPUT_CHECKLIST](CODE_OUTPUT_CHECKLIST.md) | C-01…C-08, bàn giao |
| [rules.json](rules.json) | Bản máy đọc cùng ID |

**MUST** bắt buộc khi áp dụng; thiếu thông tin an toàn thì hỏi, không bỏ qua. **SHOULD** khuyến nghị, nếu khác phải ghi lý do. **MAY** tùy chọn. An toàn và yêu cầu target đã xác minh ưu tiên trước tiện lợi; schema quyết định phần có thể biểu diễn trong IR; không hạ MUST theo warning lint. Các mẫu cũ có thể có ngoại lệ; phải rà theo từng máy, không tuyên bố đã đạt toàn bộ quy tắc.

**Quy trình:** đọc S trước, N/P khi thiết kế, C trước trả code. Dùng `get_template`, `validate_code`, `convert_ladder` đúng phạm vi MCP. Dùng `python tools/ladder_ir.py validate <file>`, `python tools/plc_lint.py --help` và `python tools/evaluate_templates.py --group <group> --only <template> --no-report` theo loại đầu ra. Lint là heuristic; lint L012 không chứng minh khóa chéo phần cứng, L009 không chứng minh mọi đường thực thi, L010 không chứng minh dung sai phù hợp. Với testcase/property chạy mô hình và kiểm log; manual cần người rà soát. Không đánh dấu đạt khi chưa kiểm.

**Nguồn:** `source` là doc_id và mảng trang PDF 1-based, hoặc `repo_convention` với `example` là đường dẫn mẫu. Quy tắc bổ sung được ghi rõ là thiết kế thêm nếu chưa có nguồn. Dữ liệu gốc nằm trong registry và văn bản trích xuất, không sửa nguồn. `rules.json` là object có version và rules. Khi cập nhật phải đồng bộ tiêu đề ID, nội dung và nguồn Markdown/JSON.

Kiểm bộ quy tắc bằng `python tools/validate_rules.py` và `python tools/validate_rules.py --self-test`. Validator kiểm metadata, liên kết ID, nguồn và lint ID, không chứng minh nội dung nguồn hay an toàn chức năng. Mức tối đa software_checked; cần duyệt người trước tích hợp sản xuất.

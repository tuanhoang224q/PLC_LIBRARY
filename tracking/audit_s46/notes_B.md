# Luồng B

Bắt đầu: đọc quy tắc, validator và dữ liệu mẫu. Chỉ ghi phạm vi B.

Đã đọc CLAUDE.md, GOAL_MAP.md, SESSION_LOG và validator. jsonschema OK; rg không có trên máy. aliases_en.json là map theo instruction ID, mỗi mục gồm text/doc_id/pages. validate_knowledge hỗ trợ --no-report. Git status ban đầu đã có nhiều thay đổi ngoài B; sẽ so sánh trước/sau kiểm thử.

Đã tạo CLI, schema Draft 2020-12, hai CSV chỉ header, tám fixture. Lệnh `python -B tools/apply_proposal.py --self-test` lần 1: `SELF-TEST: 17/17 PASS`; validator thật trả lỗi `None is not of type 'string'` cho trường name bị cố ý làm sai, `ROLLBACK: restored original files`, sau đó kiểm tra nhóm thật `{"records": 2, "schema_and_provenance": "PASS"}`. Fixture có nguồn a0b1e688e7c6 trang 48–49 và 63b123cc9026 trang 30, đã đọc mốc trang. Crossref hiện có: không trùng concept, không có tham chiếu ID thiếu.

Quyết định: dùng journal snapshot byte + SHA-256 để revert chính xác; mỗi giao dịch một change_id, mỗi file một dòng. Cổng yêu cầu issue APPROVED và proposal đúng đường dẫn sổ lỗi A. B không tự ghi duyệt hay chuyển trạng thái. Từ chối nâng target_tested ở B, giao cho luồng bằng chứng C. Bổ sung kiểm thử add_record mới, remove_field và kiểm tra duyệt lần nữa sau validator. Chạy lại toàn bộ kiểm thử trước khi kết thúc.

## Kết quả cuối

- `python tools/apply_proposal.py --self-test`: exit 0, `SELF-TEST: 20/20 PASS`. Validator thực chạy nhóm plcopen_motion_part4_v2 ba lần, mỗi lần báo `{"records": 2, "schema_and_provenance": "PASS"}`. Ca lỗi cố ý `None is not of type 'string'` trả lỗi và `ROLLBACK: restored original files`.
- `python tools/apply_proposal.py validate <fixture>`: `FIXTURES: 8 / 8 PASS`. valid_alias, valid_operand, valid_set exit 0; invalid_old, invalid_pages, invalid_path, invalid_pointer, invalid_source exit 1 đúng kỳ vọng.
- `python tools/apply_proposal.py plan tools/fixtures/proposals/valid_set.json`: exit 0, diff có hunk `@@`.
- `python tools/apply_proposal.py apply KI-9901 --dry-run`: exit 1, `ERROR: No valid human approval for KI-9901`.
- So trước/sau cùng lô kiểm thử: `git status identical: True`, `git diff --stat identical: True`, `real file hashes identical: True`, `approval lines: 1`, `change lines: 1`. Các thay đổi từ những luồng khác đã tồn tại trước khi B kiểm thử.
- File mới: tools/apply_proposal.py; 20_structured/schemas/knowledge_proposal.schema.json; tracking/proposals/README.md; tracking/approvals.csv; tracking/knowledge_changes.csv; 8 JSON tools/fixtures/proposals/; tracking/_parallel/B/notes.md.

Chưa có duyệt hoặc áp dụng tri thức thật. Validator memory map, Ladder, error code và rules được định tuyến theo file, chưa chạy giao dịch apply/revert riêng cho từng loại trong self-test. Cổng CSV phụ thuộc người vận hành giữ nguyên proposal sau duyệt; chưa có hash/chữ ký duyệt và chưa bảo đảm tự phục hồi nếu tiến trình bị kill giữa giao dịch. Không có git add/commit.

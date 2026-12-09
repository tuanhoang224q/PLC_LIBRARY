# Sổ lỗi tri thức (GĐ 7.4)

`knowledge_issues.csv` lưu vấn đề từ eval, ghi chú agent và kiểm toán. CLI Python stdlib chạy từ gốc repo. Không tự sửa tri thức hoặc ghi `approvals.csv`.

Vòng đời: OPEN → PROPOSED (proposal tồn tại tại `tracking/proposals/<issue_id>.json`) → APPROVED (quyết định của người dùng trong `tracking/approvals.csv`) → APPLIED (sau áp dụng và validate) → VERIFIED (eval chạy lại đạt, ghi bằng chứng trong `--note`). OPEN/PROPOSED có thể chuyển REJECTED hoặc WONTFIX; APPLIED có thể trở lại OPEN nếu eval sai. Các bước áp dụng/validate do công cụ phụ trách riêng thực hiện. Bốn issue lịch sử S45b được nhập VERIFIED theo yêu cầu, có ghi cách sửa và không có duyệt hồi tố. Không dùng ngoại lệ này cho issue mới. VERIFIED của sổ lỗi không nâng mức kiểm chứng PLC thành target_tested.

Các cột: `issue_id,created,source,area,record,doc_id,pages,cause,severity,summary,evidence,suggested_fix,status,proposal,approval,verified_by,notes`. `doc_id` và `pages` lấy từ nguồn gold hoặc kiểm toán; lỗi công cụ không có nguồn PDF để trống. Trang là PDF 1-based, lưu `277`, `138-140` hoặc danh sách phân cách dấu phẩy. `notes` ghi phân loại cần người xem và lịch sử chuyển trạng thái của CLI. Sổ chống trùng theo area, record, cause, summary chuẩn hóa Unicode, khoảng trắng, chữ hoa/thường. `check` kiểm lịch sử nếu có, proposal và phê duyệt theo trạng thái; CSV không có lịch sử độc lập cho các chỉnh sửa tay.

```text
python tools/knowledge_issues.py ingest-eval
python tools/knowledge_issues.py ingest-agent-notes tracking/_eval82/out/T1_issues.md
python tools/knowledge_issues.py ingest-findings path/to/findings.json
python tools/knowledge_issues.py list --status OPEN --cause retrieval --area search
python tools/knowledge_issues.py show KI-0014
python tools/knowledge_issues.py set-status KI-0014 PROPOSED
python tools/knowledge_issues.py report
python tools/knowledge_issues.py check
python tools/knowledge_issues.py --self-test
```

`ingest-findings` kiểm trường bắt buộc, enum, doc_id trong registry và phạm vi trang trước khi ghi. Bằng chứng kiểm toán phải do người/luồng kiểm toán đối chiếu nguyên văn. `ingest-agent-notes` dùng mẫu nhận diện lỗi và thiếu dữ liệu, cần rà tay với diễn đạt mới. `ingest-eval` đọc cả eval_last/baseline và điểm E2E dưới 0,8; chấm thấp không tự xác nhận tri thức sai. Thực hiện các lệnh ghi CSV tuần tự để tránh hai tiến trình ghi đè nhau.

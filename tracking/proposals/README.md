# Đề xuất cập nhật tri thức (GĐ 7.4)

Mỗi issue có một đề xuất `tracking/proposals/KI-xxxx.json`, theo schema
`20_structured/schemas/knowledge_proposal.schema.json` (Draft 2020-12).
`source.pages` là cặp trang PDF vật lý `[trang_đầu, trang_cuối]`, tính từ 1.
Nguồn phải có trong registry và có mốc trang trong bản trích MD.

## Quy trình

1. Agent lập proposal, chạy `python tools/apply_proposal.py validate <file>` và
   `python tools/apply_proposal.py plan <issue_id|file>`. Hai lệnh chỉ đọc dữ liệu.
2. Chuyển issue sang `PROPOSED` qua `tools/knowledge_issues.py`.
3. **Người dùng** xem diff và tự ghi quyết định vào `tracking/approvals.csv`
   (`issue_id,decision,approver,date,note`). Agent không ghi dòng duyệt. Giữ nguyên
   proposal sau khi duyệt, nếu thay đổi phải duyệt lại. CSV không có cơ chế chữ ký
   xác thực danh tính hoặc hash proposal.
4. Chuyển issue sang `APPROVED` qua công cụ sổ lỗi sau khi có duyệt hợp lệ.
   Chạy `python tools/apply_proposal.py apply KI-xxxx --dry-run` để xem lại diff,
   sau đó `python tools/apply_proposal.py apply KI-xxxx`.
5. Nếu mọi validator đạt, công cụ ghi nhật ký và in lệnh chuyển sang `APPLIED`.
   Chạy lại eval liên quan và ghi kết quả trước khi chuyển `VERIFIED`. Nếu eval
   vẫn sai, chuyển `APPLIED` về `OPEN` theo quy trình sổ lỗi.

## Các phép sửa JSON

- `set`: pointer đến giá trị hiện hữu, bắt buộc `old` khớp chính xác và có `value`.
- `remove_field`: pointer đến trường/phần tử hiện hữu, bắt buộc `old` khớp.
- `add_alias`: với `20_structured/instructions/aliases_en.json`, pointer là
  `/instruction_id` chưa có và `value` gồm `text`, `doc_id`, `pages` khớp `source`.
  Đối với mảng alias có sẵn, pointer kết thúc bằng `/aliases/-` hoặc `/aliases_en/-`,
  `value` là chuỗi chưa trùng. Validator đích vẫn phải cho phép trường này.
- `add_record`: pointer rỗng `""`, file JSON mới trong thư mục nhóm đã có,
  `value` là bản ghi đầy đủ, ID khớp tên file và chưa trùng. Phải qua schema nhóm.

Hỗ trợ bản ghi instructions, error_codes, memory_maps, aliases_en, crossref
instruction_equivalents, template `program.ladder.json` và `40_rules/rules.json`.
Nhóm validator lấy từ đường dẫn. File thiếu validator phù hợp bị từ chối.
Không sửa schema, registry, nguồn gốc hoặc các đường dẫn ngoài phạm vi.
Không nâng `target_tested` qua công cụ này; sử dụng quy trình bằng chứng GĐ 7.4.

## Nhật ký và hoàn tác

Mỗi lần apply có một `change_id` dùng chung cho các file của giao dịch. Mỗi file
có một dòng CSV; nếu nhiều op trên cùng file, `pointer` rỗng biểu thị toàn file.
`old` và `new` là JSON snapshot (giá trị tại pointer, cờ `present`, SHA-256 và
byte UTF-8 gốc mã hoá Base64); `null` biểu thị file chưa tồn tại. `eval_result`
được để trống để điền sau khi eval. `validator_result=PASS` chỉ xác nhận kiểm tra
phần mềm/schema/nguồn, không phải bằng chứng chạy PLC.

`python tools/apply_proposal.py revert <change_id>` hoàn tác toàn bộ giao dịch
nếu byte hiện tại còn khớp snapshot mới và không có thay đổi mới hơn trong nhật
ký trên các file đó. Công cụ ghi giao dịch `REVERTED` riêng, giữ lịch sử và khôi
phục chính xác byte gốc. Người vận hành xử lý trạng thái issue phù hợp sau đó.

Khi validator hoặc ghi nhật ký lỗi, công cụ khôi phục các file đã ghi từ bản sao
tạm. Lệnh apply/revert có khóa giữa các tiến trình cùng công cụ. Không chạy đồng
thời công cụ chỉnh sửa khác trên cùng file; sự cố mất điện hoặc kill cưỡng bức
giữa giao dịch không có cơ chế khôi phục tự động.

## Kiểm thử

`python tools/apply_proposal.py --self-test` chỉ sửa bản sao trong thư mục tạm.
Các fixture tại `tools/fixtures/proposals/` chỉ dùng kiểm tra, không phải proposal
đang chờ duyệt và không được áp dụng vào dữ liệu thật.

# 50_eval – Bộ kiểm thử PLC_LIBRARY

`eval_v0.json` (GĐ 7.0, S18) có 44 câu: 29 câu tiếng Việt, 14 câu diễn đạt theo ý. Chia 5 nhóm: instruction 15, address 11, cross 8, manual 3, code 7.

## Cấu trúc một câu
| Trường | Ý nghĩa |
|---|---|
| `question`, `answer` | Câu hỏi và đáp án chuẩn |
| `sources` | `doc_id` + trang PDF (1-based) của đáp án |
| `facts` | Các ý bắt buộc. Mỗi nhóm là danh sách cách viết tương đương; ý ≤ 3 ký tự phải khớp nguyên từ |
| `code` | Với nhóm code: yêu cầu có ST và/hoặc Ladder |
| `checks` | Lệnh gọi MCP mô phỏng người hỏi. `as=literal`: dùng nguyên từ của câu hỏi. `as=translated`: từ khóa tiếng Anh hoặc mnemonic như model sẽ tự dịch |

## Chạy
```
python tools/evaluate_eval.py                      # kiểm gold + truy xuất → tracking/eval_last.json, so với baseline
python tools/evaluate_eval.py --baseline --session Sxx   # ghi tracking/eval_baseline.json (chỉ khi chốt mốc mới)
python tools/evaluate_eval.py --answers a.json     # chấm câu trả lời end-to-end {id: "text"}
```
- `literal` đo khả năng tìm kiếm thô. `assisted` tính là đạt nếu literal đạt hoặc các check translated đạt.
- Chấm end-to-end gồm: tỉ lệ facts, có trích `doc_id` nguồn, có ST/Ladder (nhóm code). Đây là chấm tự động thô; câu code vẫn cần người duyệt logic và an toàn.

## Quy tắc
- Không sửa đáp án để "làm đẹp" điểm. Đổi bộ đề thì tăng `version` và ghi baseline mới kèm lý do trong SESSION_LOG.
- Thêm câu mới phải có nguồn kiểm chứng được. Script từ chối bộ đề có doc_id, trang, id bản ghi hay vùng nhớ không tồn tại.

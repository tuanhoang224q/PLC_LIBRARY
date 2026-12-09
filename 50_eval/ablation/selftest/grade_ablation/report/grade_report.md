# Ablation grading report

Bảng ẩn danh. Mã lượt không tiết lộ task, cấu hình hoặc lần lặp.

| Run code | Trạng thái | Tổng | Kỹ thuật /35 | Liên quan /25 | Nguồn /20 | Hãng /15 | Đủ /5 | MCP calls | File đọc | File cấm | Token ước lượng |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| blind-good | graded | 100.0 | 35.0 | 25.0 | 20.0 | 15.0 | 5.0 | 1 | 1 | 0 | 96 |
| blind-bad | graded | 0.71 | 0.0 | 0.0 | 0.0 | 0.0 | 0.71 | 0 | 3 | 3 | 54 |

## Audit chi tiết

### blind-good

File đọc được nhận diện trong `run.log`.

- `10_processed/text/veichi/VEI-MOTION-001.md`

### blind-bad

File đọc được nhận diện trong `run.log`.

- `50_eval/ablation/gold/T1.json`
- `60_index/library.db`
- `CLAUDE.md`

Dòng log có dấu hiệu đọc file cấm.

- `Read 50_eval/ablation/gold/T1.json`
- `Read 60_index/library.db`
- `Read CLAUDE.md`


## Cách chấm

Điểm từ khóa là heuristic dựa trên đối sánh chuỗi chính xác, không thay thế review ngữ nghĩa của kỹ sư. Nguồn được tính khi `doc_id` xuất hiện gần chỉ dấu trang `p.` / `pp.` / `page` / `trang`. Token ước lượng = tổng ký tự prompt + log + response chia 4, không phải usage do model báo.

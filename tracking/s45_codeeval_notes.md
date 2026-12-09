
## Start C - GĐ 7.2

- 30 task folders generated; validate_code on all 30: 30/30 OK, 0 lint errors. Sources verified in extracted page markers and registry.

## Kết quả cuối GĐ 7.2 - software_checked

- Tạo 30 đề (ce01-ce30), 90 file JSON; 15 đề giáo trình và 15 đề biến thể từ 5 sa bàn. I/O, ngưỡng và các ca kiểm thử cụ thể là thiết kế thêm. Đã đối chiếu tên, mô tả mẫu G09/G10; một số nguyên lý cơ bản có thể trùng nhưng bài toán là biến thể nhỏ.
- Phân bố thực tế: 23/30 tiếng Việt (76,67%), 7 tiếng Anh; 9/30 paraphrase (30%); mỗi họ FX3U, CODESYS, S7-1200 có 10 đề; core_scan_v1 24, analog_v1 6; độ khó 1/2/3 lần lượt 10/15/5.
- Nguồn giáo trình: 6a68d631c972 trang 20, 27-29, 37-38, 40-45; 22256a8f4e25 trang 769, 795-796, 851-853, 856-857, 2541-2542. Nguồn dự án: 316d537c3afb trang 1; f68fdb80e0e9 trang 1-2; aa1f01fc1069 trang 1; 6c11a7ce365e trang 1, 3; 9d6386c3bf57 trang 1, 3. Đã kiểm tra lại dấu page trong văn bản trích xuất của toàn bộ 30 đề.
- `python tracking/_parallel/C/generate_code_tasks.py`: sinh bộ đề; đã bổ sung ca STOP khi đang nâng ở ce27 và cố định cách phân họ PLC theo ID.
- `python tools/evaluate_code_eval.py --self-test`: 8/8 đạt, gồm ST đúng và ST sai hành vi.
- `python tools/evaluate_code_eval.py`: 30/30 đề, 232/232 ca, điểm trung bình 100, lint error 0. Báo cáo `tracking/code_eval_reference.json`.
- `python tools/evaluate_code_eval.py --mutate-check`: 88/103 đột biến bị bắt (85,44%), 15 lọt, 0 đột biến không hợp lệ; exit 0. Báo cáo `mutation_results.json`.
- `python tools/evaluate_code_eval.py --answers <thư mục tạm>`: dùng bản sao 30 reference và ST ce01; 30/30 đề Ladder, 232/232 ca, trung bình 100; ST 1/1 đạt 100. Exit 0, đã dọn thư mục tạm. Báo cáo `answer_results.json`.
- Chạy trực tiếp `python tools/plc_validate.py <reference> --testcases <testcases>` cho cả 30 đề: 30/30 OK, lint error 0. Exit 0.
- Kiểm tra bằng Python: 96 file sản phẩm UTF-8 không BOM, không khớp regex lỗi dấu hỏi chen giữa chữ hoặc ký tự thay thế Unicode. run.log có dấu hỏi hợp lệ trong tham số URL của tài liệu trích xuất, không phải lỗi mã hóa; loại log khỏi kiểm tra sản phẩm.

### Giải thích 15 đột biến lọt

- ce06 Stable/Permit, ce07 MissingFlow/Running, ce08 Warning/Enable, ce17 EntryReady/Enable và ce23 NoFeedback/CmdOn (5): điều kiện đã chặn đầu vào TON, TON được cập nhật trước coil trong cùng scan nên contact lặp không thay đổi hành vi mô phỏng.
- ce09 BatchReady/Active và NOT Clear, ce10 Quota/Enabled và NOT Clear, ce18 LotDone/DispatchEnabled và NOT ResetLot (6): CTU đã reset ưu tiên trước coil khi điều kiện không thỏa; contact lặp không thay đổi đầu ra.
- ce15 LampB/NOT Clear (1): NextB đã được xóa trước coil trong cùng scan.
- ce27 DownCmd, GripCmd, UpCmd/StopOK (3): Stage đã về 0 trước ba coil khi STOP. Ca STOP ở các bước vẫn đạt sau khi bỏ contact lặp.

Các giải thích trên dựa vào thứ tự thực thi trong profile mô phỏng; giữ các contact tường minh để người đọc thấy điều kiện an toàn. Mutation chỉ kiểm tra bỏ contact trên coil BOOL output; không đại diện cho mọi lỗi PLC.

### Quyết định và giới hạn

- Ladder dùng bốn tiêu chí đồng trọng số 25 điểm: schema/ngữ nghĩa, interface, tỷ lệ test qua, lint không lỗi. ST chấm riêng ba tiêu chí parser, interface, test nếu có interpreter; lint IR không áp dụng. Nếu thiếu parser/interpreter thì báo rõ chưa chấm toàn bộ ST.
- Chỉ kiểm chứng phần mềm, chưa import/compile trong IDE hoặc thử PLC thật. Cần người duyệt xác nhận tính phù hợp của biến thể và ngữ nghĩa theo hãng. Bộ chấm ứng viên được thử bằng bản sao reference và một lời giải ST, chưa đánh giá tập lời giải AI độc lập.

# Đảo chiều động cơ có khoá chéo và thời gian dừng tối thiểu

`forward_reverse` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Động cơ quay hai chiều: cửa cuốn, băng tải đảo chiều, tời.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| FwdPB | BOOL | Input | X000 |  |
| RevPB | BOOL | Input | X001 |  |
| StopOK | BOOL | Input | X002 | TRUE khi nút Stop (NC) không bị nhấn |
| OverloadOK | BOOL | Input | X003 | TRUE khi rơ-le nhiệt chưa tác động |
| KM_Fwd | BOOL | Output | Y000 |  |
| KM_Rev | BOOL | Output | Y001 |  |
| IdleTimer | TON | Timer | T0 |  |

## Hoạt động
- FwdPB/RevPB khởi động chiều tương ứng; tự giữ qua KM của chiều đó.
- Khoá chéo: KM_Fwd chỉ hút khi KM_Rev nhả và ngược lại. Nhấn cả hai nút cùng lúc thì không chạy.
- Đang chạy mà nhấn nút chiều kia thì không có tác dụng. Phải dừng, đợi IdleTimer 1 s (động cơ dừng hẳn) rồi mới đổi chiều.
- IdleTimer đếm từ khi cả hai contactor nhả, nên 1 s đầu sau khi PLC RUN cũng chưa cho chạy.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON IdleTimer 1000 ms | `(NOT KM_Fwd AND NOT KM_Rev)` | Đếm thời gian động cơ đã dừng; chỉ cho khởi động lại sau 1 s (chống đảo chiều khi rotor còn quay). |
| r2 | OUT KM_Fwd | `(StopOK AND OverloadOK AND NOT KM_Rev AND ((FwdPB AND NOT RevPB AND IdleTimer.Q) OR KM_Fwd))` | Chạy thuận: khoá chéo bằng KM_Rev, không khởi động nếu nhấn cả hai nút. |
| r3 | OUT KM_Rev | `(StopOK AND OverloadOK AND NOT KM_Fwd AND ((RevPB AND NOT FwdPB AND IdleTimer.Q) OR KM_Rev))` | Chạy ngược: khoá chéo bằng KM_Fwd (đã cập nhật ở rung trên trong cùng scan). |

## Đấu nối và an toàn
- BẮT BUỘC khoá chéo cứng: tiếp điểm phụ NC của KM_Rev nối tiếp cuộn KM_Fwd và ngược lại. Mitsubishi yêu cầu khoá chéo ngoài cho tải thuận/nghịch (16bc81d5945a tr.187; 9a2f5b0ba897 tr.217). Mạch đảo chiều có khoá chéo: 22256a8f4e25 tr.770–771.
- Lý do: contactor nhả chậm hơn chu kỳ scan; nếu chỉ khoá trong chương trình có thể chập pha.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- BẮT BUỘC có khoá chéo cứng: tiếp điểm phụ NC của KM_Rev nối tiếp cuộn KM_Fwd và ngược lại (Mitsubishi 16bc81d5945a tr.187, 9a2f5b0ba897 tr.217). Khoá chéo trong chương trình không đủ vì contactor nhả chậm hơn scan.
- Đang chạy chiều này mà nhấn nút chiều kia thì không có tác dụng; phải dừng và chờ IdleTimer (1 s) rồi mới chạy chiều kia.
- IdleTimer cũng tính từ lúc PLC RUN: 1 s đầu sau khởi động không cho chạy. Chỉnh preset theo quán tính tải (bội số 100 ms).

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/forward_reverse/program.ladder.json --out 30_templates/G01_basic/forward_reverse`

## Kiểm thử

4 kịch bản; bất biến kiểm tra mọi scan: `NOT (KM_Fwd AND KM_Rev)`.
- chờ 1 s sau RUN rồi chạy thuận
- nhấn ngược khi đang chạy thuận không có tác dụng; dừng rồi chờ 1 s mới đảo
- nhấn đồng thời hai nút thì không chạy
- quá tải ngắt khi đang chạy ngược

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

> Kiểm thử đột biến: bỏ tiếp điểm khoá chéo KM trong chương trình không làm test fail, vì IdleTimer đã chặn khởi động khi đang chạy. Khoá chéo KM được giữ làm lớp bảo vệ thứ hai, không được xoá.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 16bc81d5945a FX3G User's Manual Hardware, tr.187
- 9a2f5b0ba897 FX5 User's Manual Hardware, tr.217
- 22256a8f4e25 Lessons In Industrial Instrumentation 2.33, tr.770–771

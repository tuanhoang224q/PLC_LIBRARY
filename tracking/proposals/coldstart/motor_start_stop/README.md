# Khởi động/dừng động cơ tự giữ, có rơ-le nhiệt và đèn báo

`motor_start_stop` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Bơm, quạt, băng tải chạy một chiều, điều khiển bằng nút Start/Stop tại chỗ.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE khi nút Stop (NC) không bị nhấn |
| OverloadOK | BOOL | Input | X002 | TRUE khi rơ-le nhiệt chưa tác động |
| KM | BOOL | Output | Y000 |  |
| RunLamp | BOOL | Output | Y001 |  |
| TripLamp | BOOL | Output | Y002 |  |
| StartReleasedPrev | BOOL | Internal | M100 | TRUE khi StartPB đã nhả ở scan trước; khởi tạo FALSE, không lưu |

## Hoạt động
- Sau ít nhất một scan StartPB=FALSE, nhấn StartPB tạo cạnh lên: KM hút và tự giữ qua tiếp điểm KM. Giữ StartPB=TRUE ngay scan đầu khi PLC vào RUN không làm KM hút.
- StopOK hoặc OverloadOK về FALSE (nhấn Stop, đứt dây, rơ-le nhiệt tác động) thì KM nhả ngay. Dừng luôn ưu tiên hơn Start.
- TripLamp sáng khi rơ-le nhiệt tác động. Sau khi reset rơ-le, động cơ không tự chạy lại khi StartPB vẫn đang giữ; cần nhả và nhấn lại.
- Rung r1 dùng StartReleasedPrev trước khi rung r2 cập nhật bit này thành NOT StartPB, vì vậy chỉ nhận cạnh Start sau một scan đã nhả.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT KM | `(StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM))` | Chỉ nhận cạnh lên Start sau khi nhả; mất StopOK/OverloadOK ưu tiên ngắt. |
| r2 | OUT StartReleasedPrev | `NOT StartPB` | Cập nhật trạng thái nhả cho scan tiếp theo (phải sau r1). |
| r3 | OUT RunLamp | `KM` | Đèn chạy theo lệnh contactor (nên dùng tiếp điểm phụ KM nếu cần phản hồi thật). |
| r4 | OUT TripLamp | `NOT OverloadOK` | Đèn báo quá tải khi rơ-le nhiệt tác động. |

## Đấu nối và an toàn
- Nút Stop dùng tiếp điểm NC → X001 (StopOK). Tiếp điểm rơ-le nhiệt 95-96 (NC) → X002 (OverloadOK).
- Nên nối thêm tiếp điểm rơ-le nhiệt nối tiếp cuộn KM ngoài PLC để ngắt kể cả khi PLC lỗi.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- Sau khi rơ-le nhiệt reset, động cơ KHÔNG tự chạy lại; phải nhả rồi nhấn StartPB.
- StartReleasedPrev phải là bit không lưu và khởi tạo FALSE khi CPU vào RUN. Cần kiểm tra cấu hình nhớ M100 và trạng thái output khi CPU STOP/RUN trên phần cứng đích.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại từ bản đề xuất: `python tools/ladder_ir.py export tracking/proposals/coldstart/motor_start_stop/program.ladder.json --out tracking/proposals/coldstart/motor_start_stop`

## Kiểm thử

4 kịch bản; bất biến kiểm tra mọi scan: `NOT (KM AND NOT StopOK)`, `NOT (KM AND NOT OverloadOK)`.
- khởi động và tự giữ
- dừng ưu tiên khi nhấn đồng thời
- quá tải ngắt và không tự chạy lại
- cold start, Start=TRUE ngay scan đầu: không chạy tới khi nhả rồi nhấn lại

Chạy trên bản đề xuất: `python tools/plc_validate.py tracking/proposals/coldstart/motor_start_stop/program.ladder.json --testcases tracking/proposals/coldstart/motor_start_stop/testcases.json` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193

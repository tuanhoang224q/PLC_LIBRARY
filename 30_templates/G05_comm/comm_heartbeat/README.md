# comm_heartbeat - GĐ 6.5 - S38 luồng B - analog_v1 - software_checked

## Dùng cho
Mô hình heartbeat ứng dụng Modbus. PLC tăng `TxHeartbeat` mỗi chu kỳ TON 1 s, từ 0 tới 1000 rồi quay về 0. Driver đọc `PeerHb` và chỉ báo `DrvDone` khi có snapshot hợp lệ. Nếu đối tác không thay đổi trong 3 s thì `LinkLost` và `SafeStateReq` cùng bật, yêu cầu logic ứng dụng dừng.

## Biến và ánh xạ FX3U
`Enable`, `DrvBusy`, `DrvDone`, `DrvError` là input BOOL X, `PeerHb` input INT D. `DrvReq`, `LinkLost`, `SafeStateReq` output BOOL Y, `TxHeartbeat` output INT D. `LastPeer` INT D và các cờ `TickReset`, `PeerChanged`, `PeerValid` BOOL M nội bộ. `TickTimer` T0 và `WatchTimer` T1. Địa chỉ chi tiết trong JSON, chỉ vùng FX3U thông thường D0–D6999, M0–M6999.

## Hợp đồng driver
`DrvReq` là **xung một scan** báo driver tiến hành chuỗi ghi `TxHeartbeat` và đọc heartbeat đối tác, **một request Modbus trên đường truyền tại một thời điểm**. Driver có thể thực hiện hai transaction tuần tự trong một chu trình tổng, `DrvBusy` TRUE khi đang chạy, `DrvDone` TRUE một scan sau khi đọc thành công, `DrvError` TRUE một scan nếu bất kỳ phần nào lỗi; Done/Error loại trừ nhau. `PeerHb` ổn định tại scan Done. Không cập nhật `LastPeer` nếu lỗi. Giả định ứng dụng và driver đã cấu hình đúng địa chỉ holding register; driver chịu trách nhiệm timeout và retry. Xung trùng Busy bị bỏ qua để tới chu kỳ sau.

## Logic theo rung
R1–R3 tạo xung 1 s, kiểm tra Busy. R4–R5 tăng và wrap INT ở ngưỡng 1000. R6 so sánh heartbeat mới chỉ trên Done, chấp nhận lần hợp lệ đầu làm mốc. R7 lưu `LastPeer`. R8–R9 quản lý `PeerValid` theo Enable. R10 chạy TON 3 s khi có mẫu hợp lệ mà không có thay đổi; R11–R12 phát `LinkLost` và `SafeStateReq`.

## An toàn, giả định và giới hạn
`TxHeartbeat` trong 0..1000, tránh tràn INT. `SafeStateReq` chỉ yêu cầu tầng điều khiển ứng dụng chuyển trạng thái an toàn, không điều khiển cơ cấu chấp hành. Khi Enable tắt, timeout và cờ dừng xóa, bộ đếm TX giữ mức; lần đọc hợp lệ mới sau bật lại thiết lập mốc. Nếu không bao giờ có Done đầu tiên, watchdog chưa kích hoạt: driver phải giám sát timeout khởi tạo và ứng dụng tích hợp cần xét trạng thái chưa có mẫu (`PeerValid=FALSE`). Mô hình kiểm thử scan 100 ms, chỉ phục vụ học tập.

## Ánh xạ sang hãng thật
Xem [vendor_comm.md](vendor_comm.md). S7-1200 `MB_CLIENT` cấu hình transaction ghi và đọc tuần tự, dùng `REQ`, `DONE`, `ERROR`, `BUSY`. FX5 dùng FB client đọc và cấu hình ghi tương ứng trong dự án, cần kiểm tra lệnh ghi cụ thể theo manual. FX3U ADPRW qua RS-485 chỉ có ý nghĩa với Modbus RTU. CODESYS Modbus chưa có nguồn trong kho.

## File và sinh lại
Nguồn chuẩn `program.ladder.json`, `testcases.json`. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh bằng `python tools/ladder_ir.py export 30_templates/G05_comm/comm_heartbeat/program.ladder.json --out 30_templates/G05_comm/comm_heartbeat`.

## Kiểm thử
Validate, export, evaluate_templates và PLCopen XSD theo quy trình G05. Test phủ chu kỳ, Busy, giá trị không đổi, lỗi đọc, phục hồi, Enable tắt và bất biến an toàn. Software_checked chỉ xác nhận mô hình logic, chưa xác nhận PLC thật.

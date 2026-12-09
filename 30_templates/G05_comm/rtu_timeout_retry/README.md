# rtu_timeout_retry - GĐ 6.5 - S38 luồng A - analog_v1 - software_checked

**RTU master: watchdog timeout và retry ba lần**

## Dùng cho

Giao dịch đọc một slave trên RS-485, watchdog 500 ms, tối đa ba lần thử tổng cộng (lần đầu và hai lần thử lại) trước khi chốt `CommFault`. Mẫu học tập/sa bàn, không nối thiết bị thật.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Role | FX3U minh họa |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `Ack` | BOOL | input | `X001` |
| `DrvBusy` | BOOL | input | `X002` |
| `DrvDone` | BOOL | input | `X003` |
| `DrvError` | BOOL | input | `X004` |
| `DrvErrCode` | INT | input | `D0` |
| `ReadWord` | INT | input | `D1` |
| `DrvReq` | BOOL | output | `Y000` |
| `CommFault` | BOOL | output | `Y001` |
| `DataValid` | BOOL | output | `Y002` |
| `DriverFailure` | BOOL | output | `Y003` |
| `AppTimeout` | BOOL | output | `Y004` |
| `ReqIndex` | INT | output | `D2` |
| `FailureCount` | INT | output | `D3` |
| `DriverErrorCount` | INT | output | `D4` |
| `TimeoutCount` | INT | output | `D5` |
| `LastErrCode` | INT | output | `D6` |
| `LastFailure` | INT | output | `D7` |
| `Active` | BOOL | internal | `M0` |
| `Gap` | BOOL | internal | `M1` |
| `Good` | BOOL | internal | `M2` |
| `Bad` | BOOL | internal | `M3` |
| `TimedOut` | BOOL | internal | `M4` |
| `FailEvent` | BOOL | internal | `M5` |
| `Complete` | BOOL | internal | `M6` |
| `Recovered` | BOOL | internal | `M7` |
| `Trip` | BOOL | internal | `M8` |
| `Watchdog` | TON | instance | `T0` |
| `GapTimer` | TON | instance | `T1` |
| `Attempts` | CTU | instance | `C0` |

Các thanh ghi dữ liệu `INT` là word 16-bit, một D/biến. Biến input là ảnh kết quả từ driver, không map cứng vào module analog. `DrvErrCode` là mã lỗi quy ước ứng dụng, không ép kiểu trực tiếp từ STATUS WORD của hãng.

## Hợp đồng driver

Driver đơn lẻ, **một request tại một thời điểm**. `DrvReq` **giữ mức TRUE** trong lúc Active và trở về FALSE ngay scan nhận kết thúc hoặc khi Enable FALSE. Driver nhận một request mới theo cạnh lên của Req, khóa `ReqIndex` và dữ liệu lúc nhận, giữ `DrvBusy` khi xử lý. `DrvDone` hoặc `DrvError` là **xung đúng một scan**, loại trừ nhau, chỉ xuất hiện sau khi đã nhận request. Không giữ xung kết thúc khi đã hạ Req. Driver phải hỗ trợ abort hoặc giải phóng giao dịch trên Enable FALSE và chỉ nhận request sau khi Busy đã FALSE. Khoảng nghỉ sau completion bằng TON 200 ms. Các input được cập nhật đầu scan, mọi output cuối scan. Nếu driver trả Done đồng thời Error thì logic ưu tiên Error, nhưng đó là vi phạm hợp đồng cần xử lý tại adapter.

## Logic theo rung

`Watchdog` TON 500 ms chỉ chạy lúc Active, không Done/Error. `Bad` và `TimedOut` tạo hai xung riêng, `FailEvent` dùng CTU preset 3. `Trip` khi lỗi lần ba chốt CommFault. Lỗi tổng/loại được đếm INT bão hòa 32767. Success xóa CTU, đánh dấu Recovered. Ack chỉ xóa CommFault khi đã có Good sau Trip (Ack trước Good không đủ). Sau Trip vẫn poll thăm dò qua Gap 200 ms; người dùng có thể Ack sau khi thăm dò thành công. Enable FALSE hạ Req và xóa timer, vẫn lưu CommFault và bộ đếm lỗi.

## An toàn, giả định và giới hạn

Không có chức năng truyền thông trong Ladder-IR; CRC, parity, t3.5, response timeout của cổng, phát lại tầng dưới và chống trùng lặp lệnh ghi thuộc driver. TON 200 ms là nhịp ứng dụng, lớn hơn t3.5 trong ví dụ, nhưng không chứng minh thời gian RTU thực tế. Driver cần đảm bảo thời gian im lặng t3.5 theo tốc độ baud và turnaround nếu broadcast (`85a91e278b26` tr.10,13). Không dùng broadcast ở đây. Đầu ra là mô hình logic. Test với scan 100 ms, cold-start nonretentive. Cần chọn timeout đủ dài theo driver và slave ngoài sa bàn.

## Ánh xạ sang hãng thật

`vendor_comm.md` chứa bảng chân nguồn và đoạn minh họa FX3U ADPRW (`2276624772d5` tr.726-729), FX5 ADPRW (`31932c6bc71b` tr.1113-1115), S7-1200 MB_COMM_LOAD + MB_MASTER (`2858fe1bb0a9` tr.1070-1074). CODESYS **chưa có nguồn trong kho**, cần kiểm thư viện Modbus trên target.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn, `testcases.json` là kiểm thử. Các file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh tự động, không sửa tay.

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/rtu_timeout_retry/program.ladder.json --out 30_templates/G05_comm/rtu_timeout_retry
```

## Kiểm thử

4 chuỗi: 3 lần lỗi, timeout, phục hồi + Ack, disable giữa transaction, ưu tiên Done và biên bộ đếm. `testcases.json` có invariants kiểm tính an toàn Req/Enable, dải chỉ số và validity, bộ đếm. Đánh giá `software_checked`, chưa build trong IDE PLC hay trên phần cứng.

## Nguồn đã đọc (trang PDF 1-based)

`85a91e278b26` tr.7-8,10,13; `f80d0d7132fd` tr.47-48; `2276624772d5` tr.726-729; `31932c6bc71b` tr.1113-1115; `59d55abddfe3` tr.540; `2858fe1bb0a9` tr.1070-1076. Chính sách poll, retry, Ack là thiết kế nội bộ.

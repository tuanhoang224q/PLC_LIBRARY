# runtime_hour_meter – Đếm giờ chạy và bảo trì

Mẫu Ladder-IR 1.1 `analog_v1` đếm thời gian khi phản hồi `MotorRunning` là TRUE, cộng `Seconds` kiểu INT, chuyển mỗi 3600 giây sang `Hours` kiểu DINT, tính `Minutes` để hiển thị và phát `ServiceDue` khi `HoursSinceService >= ServiceInterval`. Mẫu chỉ **giám sát** động cơ, không phát lệnh chạy hoặc dừng tải.

## I/O và ánh xạ Mitsubishi FX3U

Các địa chỉ dưới đây dành cho mô phỏng. DINT dùng hai word D liền nhau, word thấp trước. Mọi biến, kể cả biến nội bộ và timer, có ánh xạ đầy đủ trong `program.ladder.json`.

| Biến | Vai trò / kiểu | FX3U | Ý nghĩa |
| --- | --- | --- | --- |
| `MotorRunning` | Input BOOL | X000 | Phản hồi động cơ đang chạy |
| `ServiceAck` | Input BOOL | X001 | Nút xác nhận bảo trì |
| `AckAuthorized` | Input BOOL | X002 | Quyền xác nhận do adapter cấp |
| `RestoreReq` | Input BOOL | X003 | Yêu cầu khôi phục trong scan đầu |
| `RestoreHours` | Input DINT | D0–D1 | Tổng số giờ từ bản lưu |
| `RestoreSinceService` | Input DINT | D2–D3 | Số giờ từ lần bảo trì gần nhất |
| `ServiceInterval` | Input DINT | D4–D5 | Ngưỡng bảo trì tính theo giờ |
| `RestoreSeconds` | Input INT | D6 | Số giây lẻ 0–3599 từ bản lưu |
| `Hours` | Output DINT | D10–D11 | Tổng số giờ, bão hòa ở 2147483647 |
| `HoursSinceService` | Output DINT | D12–D13 | Giờ từ lần xác nhận bảo trì |
| `Seconds` | Output INT | D14 | Giây lẻ trong giờ, 0–3599 |
| `Minutes` | Output INT | D15 | Phút lẻ, `Seconds DIV 60` |
| `ServiceDue` | Output BOOL | Y000 | Đã tới ngưỡng bảo trì |
| `ConfigFault` | Output BOOL | Y001 | `ServiceInterval <= 0` |
| `RestoreFault` | Output BOOL | Y002 | Dữ liệu restore sai dải tại scan đầu, chốt tới cold start |
| `Initialized`, `RestoreActive` | Internal BOOL | M0, M1 | Khóa scan đầu |
| `Tick`, `Rollover`, `AckPulse` | Internal BOOL | M2–M4 | Xung một scan phục vụ tính toán |
| `PrevServiceAck` | Internal BOOL | M5 | Ảnh nút xác nhận scan trước |
| `SecondTimer` | TON | T0 | Timer không lưu, đặt 1000 ms |

## Trình tự và ưu tiên

Trong scan đầu của một lần cold start, `RestoreReq=TRUE` nạp `RestoreHours`, `RestoreSinceService` và `RestoreSeconds`. Dữ liệu âm hoặc giây ngoài 0–3599 được kẹp về dải hợp lệ, đồng thời chốt `RestoreFault`. Nếu không restore, bộ đếm bắt đầu từ 0. Mọi yêu cầu `RestoreReq` xuất hiện sau scan đầu đều bị bỏ qua. `Initialized` chốt ở rung cuối, nên timer và `ServiceAck` không gây đếm hoặc xác nhận trong scan khởi tạo.

`SecondTimer` chạy khi `MotorRunning AND Initialized AND NOT Tick`. Khi Q lên, `Tick` đúng một scan, timer được hạ ở scan kế tiếp. `Seconds` tăng 1 trên tick, hoặc trở về 0 ở mốc 3599 rồi cộng 1 cho hai bộ đếm giờ nếu chưa đạt `DINT_MAX`. `HoursSinceService` được xóa ở cạnh lên `ServiceAck` khi `AckAuthorized=TRUE` và đã khởi tạo. **Ack thắng lần chuyển giờ trong cùng scan**. Giữ nút không xác nhận thêm lần nữa. `ServiceDue` so sánh ngưỡng sau khi đã xử lý Ack. `ConfigFault` buộc ngưỡng sai được báo ngay, và với giờ không âm, `ServiceDue` sẽ TRUE khi ngưỡng không dương.

## Giả định, an toàn và giới hạn

- Tham số mô phỏng thông thường dùng `ServiceInterval=100` giờ. Đầu vào số là số nguyên có dấu, `Hours` và `HoursSinceService` trong 0–2147483647; số giây lẻ 0–3599. `DIV` chỉ chia cho hằng INT 60 khác 0 và được EN chặn tới khi khởi tạo.
- Test dùng scan lý tưởng 100 ms. Timer 1000 ms cần 11 lần gọi liên tiếp sau khi bắt đầu, tiếp đó một scan hạ Q, do đó chu kỳ `Tick` **xấp xỉ 1,2 giây** trong mô hình. Đây là ví dụ học cấu trúc TON tự reset, không phải đồng hồ thời gian thực chính xác. Tích lũy dài hạn có sai số scan và sai số clock PLC. Muốn đo giờ chính xác phải dùng timebase/RTC của đích và thiết kế riêng.
- Không có biến retentive trong profile. Adapter phải lưu riêng một snapshot nhất quán của `Hours`, `HoursSinceService`, `Seconds` ở nơi có giữ dữ liệu, kèm dấu kiểm hợp lệ, rồi cấp lại qua cổng restore **đúng scan đầu**. Việc lưu từng tick, thời điểm checkpoint, kiểm tra toàn vẹn và quản lý mất điện là trách nhiệm adapter. Phần giờ chạy giữa checkpoint cuối và mất điện có thể mất.
- `ServiceDue` tính theo ngưỡng hiện tại. Khi thay `ServiceInterval`, kết quả sẽ cập nhật ngay. Xác nhận bảo trì chỉ xóa giờ từ lần bảo trì, không xóa giờ tổng. `RestoreFault` chỉ được xóa bằng một cold start hợp lệ. Tại giới hạn DINT, bộ đếm giờ bão hòa, giây/phút vẫn cập nhật.
- Đây là logic giám sát. `MotorRunning` là phản hồi thực tế, kể cả khi mạch StopOK/OverloadOK bị hạ. Dừng ưu tiên và chống tự chạy lại thuộc bộ điều khiển tải. E-Stop và mạch an toàn phần cứng độc lập, ngoài phạm vi mẫu.

## Sinh mã và kiểm tra

`program.ladder.json` là nguồn duy nhất. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` là file sinh. `vendor_system.md` ghi hướng dẫn adapter có nguồn tài liệu và được viết tay.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/runtime_hour_meter/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/runtime_hour_meter/program.ladder.json --out 30_templates/G08_system/runtime_hour_meter
python tools/evaluate_templates.py --group G08_system --only runtime_hour_meter --no-report
python tools/mutate_templates.py --group G08_system --only runtime_hour_meter --targets '^(RestoreActive|Tick|Rollover|AckPulse|ServiceDue|ConfigFault|RestoreFault)$'
```

Mức kiểm chứng **software_checked** bằng schema, xuất mã xác định và mô hình ST/FX3U IL. Chưa biên dịch trong GX Works, TIA Portal, CODESYS hoặc kiểm chứng trên PLC thật.

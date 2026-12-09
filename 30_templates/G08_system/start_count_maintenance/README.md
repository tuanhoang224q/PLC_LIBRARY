# start_count_maintenance – Đếm lần khởi động và bảo trì

Mẫu Ladder-IR 1.1, profile `analog_v1`, giám sát các **cạnh lên** của phản hồi `MotorRunning`. Mỗi cạnh tăng `TotalStarts`, `StartsSinceService` kiểu DINT và `WindowStarts` kiểu INT. Khi đủ `MaxStartsPerHour` trong cửa sổ cố định, `StartInhibit` bật để chặn **yêu cầu khởi động tiếp theo** qua `StartPermit`. `ServiceDue` bật từ ngưỡng `ServiceStartInterval`. Không sử dụng CTU/CV, biến retentive hoặc lệnh phát hiện cạnh của hãng.

## I/O và địa chỉ Mitsubishi FX3U

DINT chiếm hai word D liên tiếp, word thấp trước. Các địa chỉ dành cho sa bàn; adapter phải kiểm tra phần cứng và cách ghép word trước khi dùng.

| Biến | Kiểu, vai trò | FX3U | Diễn giải |
| --- | --- | --- | --- |
| `MotorRunning` | BOOL input | X000 | Phản hồi động cơ đang chạy |
| `StopOK` | BOOL input | X001 | TRUE khi chuỗi dừng cho phép |
| `OverloadOK` | BOOL input | X002 | TRUE khi không quá tải |
| `ServiceAck` | BOOL input | X003 | Nút xác nhận bảo trì |
| `FaultAck` | BOOL input | X004 | Nút xác nhận cảnh báo chạy sai điều kiện |
| `AckAuthorized` | BOOL input | X005 | Quyền xác nhận từ adapter |
| `RestoreReq` | BOOL input | X006 | Nạp snapshot ở scan đầu |
| `RestoreTotal` | DINT input | D0–D1 | Tổng lần khởi động lưu |
| `RestoreSinceService` | DINT input | D2–D3 | Lần khởi động từ bảo trì |
| `RestoreWindowStarts` | INT input | D4 | Lần khởi động trong cửa sổ cũ |
| `MaxStartsPerHour` | INT input | D5 | Số lần khởi động cho phép mỗi cửa sổ |
| `ServiceStartInterval` | DINT input | D6–D7 | Ngưỡng cảnh báo bảo trì |
| `TotalStarts` | DINT output | D10–D11 | Tổng lần khởi động, bão hòa ở DINT_MAX |
| `StartsSinceService` | DINT output | D12–D13 | Số lần từ bảo trì cuối |
| `WindowStarts` | INT output | D14 | Số lần trong cửa sổ, bão hòa ở INT_MAX |
| `StartInhibit` | BOOL output | Y000 | Đã dùng hết suất khởi động trong cửa sổ |
| `StartPermit` | BOOL output | Y001 | Quyền tiếp nhận một **yêu cầu khởi động mới** |
| `ServiceDue` | BOOL output | Y002 | Đến ngưỡng bảo trì |
| `Alarm` | BOOL output | Y003 | Có cạnh chạy khi Stop/Overload sai, cấu hình lỗi hoặc đã bị khóa |
| `ConfigFault` | BOOL output | Y004 | Một trong hai ngưỡng không dương |
| `RestoreFault` | BOOL output | Y005 | Restore có giá trị âm, chốt tới cold start |
| `Initialized`, `RestoreActive` | BOOL internal | M0–M1 | Cờ scan đầu |
| `WindowOpen`, `WindowDone`, `StartEdge` | BOOL internal | M2–M4 | Trạng thái cửa sổ và xung cạnh |
| `ServiceAckPulse`, `FaultAckPulse` | BOOL internal | M5–M6 | Xung xác nhận có quyền |
| `PrevMotorRunning`, `PrevServiceAck`, `PrevFaultAck` | BOOL internal | M7–M9 | Ảnh tín hiệu ở scan trước |
| `WindowHalf1`, `WindowHalf2` | TON instance | T0–T1 | Hai nửa cửa sổ, mỗi nửa 1800000 ms |

## Trình tự, ưu tiên và khôi phục

Scan đầu đặt `Initialized` ở rung cuối. Nếu `RestoreReq=TRUE`, nạp ba số đếm được kẹp trong dải không âm. Giá trị âm bật `RestoreFault`, khiến `StartPermit=FALSE`. `MotorRunning` ở mức cao tại cold start **không được coi là cạnh mới**. Các yêu cầu restore sau scan đầu bị bỏ qua. Khi `RestoreWindowStarts > 0`, cửa sổ được mở lại đủ một giờ từ đầu, giữ nguyên số lần đã dùng, nhằm bảo thủ khi không thể restore pha của TON. Độ dài cửa sổ ban đầu vì vậy có thể dài hơn một giờ lịch.

Trong vận hành, cạnh lên `MotorRunning AND NOT PrevMotorRunning` tăng cả ba số đếm, mỗi số bão hòa tại giới hạn kiểu. Cửa sổ mở từ cạnh đầu tiên; `WindowHalf1.Q` kích `WindowHalf2`. Khi đủ hai nửa, `WindowDone` xóa `WindowStarts`, đóng cửa sổ và hạ `StartInhibit`. Cạnh mới sau đó mở cửa sổ khác. Đây là **cửa sổ cố định kể từ lần khởi động đầu tiên**, không phải cửa sổ trượt.

Sau lần khởi động thứ `MaxStartsPerHour`, `StartInhibit=TRUE` và `StartPermit=FALSE` đối với **yêu cầu mới**. Vì `MotorRunning` là phản hồi trạng thái, nếu máy vẫn xuất hiện cạnh chạy khi đã bị khóa, mẫu vẫn cộng số lần thực tế và chốt `Alarm`. Bộ điều khiển ngoài phải kiểm tra `StartPermit` **trước khi chấp nhận yêu cầu mới**, giữ trạng thái của lần khởi động đã được chấp nhận và thực hiện Stop/Overload ưu tiên trên đường điều khiển tải. `StartPermit` không phải lệnh giữ contactor đang chạy. Khi `StopOK` hoặc `OverloadOK` FALSE, `StartPermit` luôn FALSE. Mẫu không tự phát lệnh chạy lại.

`Alarm` chỉ được xóa bởi **cạnh** `FaultAck` có `AckAuthorized`, khi động cơ đã dừng, Stop/Overload khỏe, hết `StartInhibit` và hết các lỗi cấu hình/restore. `ServiceAck` có quyền xóa `StartsSinceService`, không xóa `TotalStarts`. Nếu Ack và cạnh MotorRunning đồng thời, Ack ưu tiên xóa bộ đếm bảo trì vì rung xóa nằm sau rung tăng.

## Giả định và giới hạn mô phỏng

- Ví dụ thông thường `MaxStartsPerHour=6`, `ServiceStartInterval=10000`. Dải tham số hợp lệ `MaxStartsPerHour=1..32767`, `ServiceStartInterval=1..2147483647`. DINT đếm tới 2147483647 và INT tới 32767. Ngưỡng không hợp lệ bật `ConfigFault` và khóa `StartPermit`.
- `scan_ms=60000` trong test để mô phỏng nhanh thời hạn dài; đây là bước mô phỏng 60 giây, không phải chu kỳ scan PLC thực tế. Một TON FX3U dùng preset 1800000 ms (18000 đơn vị 100 ms). Hai TON kế tiếp và reset cửa sổ chịu sai số theo bước quét và trễ một scan khi khởi tạo. Không dùng cửa sổ này để đo giờ chuẩn.
- Cổng restore chỉ cung cấp snapshot. Adapter phải lưu dữ liệu nhất quán có kiểm tra tính hợp lệ tại vùng ngoài profile, rồi cung cấp `RestoreReq` đúng scan đầu. Snapshot không giữ pha TON, và lần khởi động xảy ra giữa hai kỳ lưu có thể bị mất khi mất điện. Chọn tần suất checkpoint dựa trên yêu cầu ứng dụng và tuổi thọ phần cứng.
- Việc tạo yêu cầu chạy, chống tự chạy lại, chốt lệnh chạy sau khi được phép, cắt tải khi Stop/Overload và khóa liên động tải đối nghịch thuộc bộ điều khiển ngoài. E-Stop và mạch an toàn phần cứng độc lập, ngoài phạm vi thư viện.

## Kiểm tra và mức chứng nhận

Các file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh từ **duy nhất** `program.ladder.json`. Không sửa tay file sinh. `vendor_system.md` được biên soạn riêng và trích trang nguồn.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/start_count_maintenance/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/start_count_maintenance/program.ladder.json --out 30_templates/G08_system/start_count_maintenance
python tools/evaluate_templates.py --group G08_system --only start_count_maintenance --no-report
python tools/mutate_templates.py --group G08_system --only start_count_maintenance --targets '^(RestoreActive|WindowOpen|WindowDone|StartEdge|Alarm|ServiceAckPulse|FaultAckPulse|StartInhibit|StartPermit|ServiceDue|ConfigFault|RestoreFault)$'
```

Mức kiểm chứng **software_checked**. Chưa chạy GX Works, TIA Portal, CODESYS hoặc PLC vật lý; cần kiểm chứng thời gian, scan và thiết kế liên động tại hệ thống đích.

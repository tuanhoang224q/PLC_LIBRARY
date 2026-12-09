# Luân phiên bơm duty/standby – `pump_duty_standby`

Mẫu điều khiển hai bơm P1/P2 cho sa bàn cấp nước hoặc duy trì áp suất. `DemandRun` là yêu cầu chạy tổng hợp từ bộ điều khiển mức/áp ở bên ngoài. Trong chế độ thường, chỉ bơm duty được cấp lệnh; bơm kia dự phòng. `HighDemand` cho phép cả hai chạy, với khoảng cách **ít nhất 5 giây giữa hai cạnh lên lệnh khởi động**.

Nguồn chỉnh sửa duy nhất là `program.ladder.json` (IR 1.1, `analog_v1`, `cold_nonretentive`). Các tệp `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh từ nguồn này bằng exporter của kho.

## I/O và ánh xạ Mitsubishi FX3U

| Tín hiệu | Loại | FX3U | Ý nghĩa |
| --- | --- | --- | --- |
| `DemandRun` | BOOL vào | `X000` | Yêu cầu chạy từ mức/áp |
| `HighDemand` | BOOL vào | `X001` | Nhu cầu cao, cho phép chạy cả hai |
| `StopOK` | BOOL vào | `X002` | TRUE khi mạch cho phép chạy khỏe |
| `Fault1` | BOOL vào | `X003` | Lỗi ngoài của bơm P1, TRUE khi lỗi |
| `Fault2` | BOOL vào | `X004` | Lỗi ngoài của bơm P2, TRUE khi lỗi |
| `Running1` | BOOL vào | `X005` | Phản hồi thực chạy P1 từ khởi động từ/biến tần |
| `Running2` | BOOL vào | `X006` | Phản hồi thực chạy P2 |
| `Reset` | BOOL vào | `X007` | Cạnh lên xác nhận và xóa khóa lỗi đã hết nguyên nhân |
| `Pref1` | BOOL vào | `X010` | Buộc chọn P1 làm duty khi chỉ tín hiệu này TRUE |
| `Pref2` | BOOL vào | `X011` | Buộc chọn P2 làm duty khi chỉ tín hiệu này TRUE |
| `Pump1Cmd` | BOOL ra | `Y000` | Lệnh chạy P1 |
| `Pump2Cmd` | BOOL ra | `Y001` | Lệnh chạy P2 |
| `Alarm1` | BOOL ra | `Y002` | Báo động tự giữ của P1 |
| `Alarm2` | BOOL ra | `Y003` | Báo động tự giữ của P2 |
| `AllPumpsFailed` | BOOL ra | `Y004` | Hai bơm đều bị khóa lỗi |
| `PrefConflict` | BOOL ra | `Y005` | Cả `Pref1` và `Pref2` cùng TRUE |

Các bit nội bộ `M0`–`M19` được cấp phát đầy đủ trong `bindings.mitsubishi_fx3u`. Đặc biệt, `Lock1=M4`, `Lock2=M5`, `RequestActive=M9`, `ActiveDuty2=M10`, `NextDuty2=M11`, `Pump1NewStart=M14`, `Pump2NewStart=M15`. Timer `Feedback1Timer=T0`, `Feedback2Timer=T1`, `StaggerTimer=T2`. Địa chỉ X/Y viết theo cơ số tám, bit M theo cơ số mười. Không sử dụng vùng exporter dành riêng từ `M7000`/`D7000` trở lên.

## Diễn biến theo scan

1. Ở cold start, mọi latch và timer bằng FALSE hoặc 0. Nếu `Pref1=Pref2=FALSE`, cạnh lên `DemandRun` hợp lệ đầu tiên chọn P1. Cạnh hợp lệ kế tiếp chọn P2, sau đó P1, v.v. Hai chế độ Pref chỉ chọn bơm đầu chu kỳ và không làm tăng lượt luân phiên Auto.
2. Một chu kỳ chỉ được chấp nhận khi `StopOK=TRUE` và không xung đột Pref. `DemandRun=FALSE`, `StopOK=FALSE` hoặc đồng thời `Pref1=Pref2=TRUE` sẽ hủy phiên. Sau khi hết điều kiện chặn, cần hạ rồi nâng `DemandRun` để xin phiên mới. Việc nhả Stop không tự khởi động.
3. `Fault1/Fault2` hoặc hết 3 giây cấp lệnh mà chưa nhận `Running1/Running2` sẽ chốt `Lock1/Lock2` và `Alarm1/Alarm2` ngay scan phát hiện. Bơm bị khóa mất lệnh ngay. Nếu còn bơm khỏe, `ActiveDuty2` chuyển sang bơm đó trong chính scan này và giữ lựa chọn dự phòng cho hết chu kỳ. `AllPumpsFailed` lên TRUE khi cả hai bị khóa.
4. Chỉ **cạnh lên mới** của `Reset` mới xóa khóa lỗi tương ứng, và chỉ khi `FaultN=FALSE` cùng timer giám sát đã hết báo lỗi. Giữ Reset liên tục trong lúc Fault xuất hiện rồi mất sẽ không xóa lỗi. Sau Reset, bơm được phép tham gia lại theo nhu cầu hiện tại. Trong `HighDemand`, bơm vừa được mở khóa có thể được gọi sau khi hết khóa thời gian 5 giây.
5. Khi `HighDemand=TRUE`, bơm duty khỏe được đề nghị khởi động trước. Bơm thứ hai chỉ được khởi động khi bộ khóa khởi động chung đã đủ 5 giây kể từ cạnh lệnh trước. Giảm `HighDemand` sẽ tắt ngay bơm bổ sung. Nếu bơm duty lỗi trong cửa sổ này, quyền duty chuyển ngay nhưng **lệnh khởi động bơm standby đợi hết cửa sổ 5 giây** để tránh hai đợt dòng khởi động gần nhau.

### Thời gian và giả định mô phỏng

| Tham số | Giá trị | Ghi chú |
| --- | --- | --- |
| Chu kỳ mô phỏng | 100 ms | Một ảnh input mỗi scan; rung thực thi từ trên xuống |
| `FeedbackTimeout` P1/P2 | 3.000 ms | Hai TON độc lập, bắt đầu khi lệnh ON mà Running tương ứng FALSE |
| `StartStagger` | 5.000 ms | TON chung giữ sau **mỗi** cạnh lên lệnh P1/P2 |
| Scan xóa TON | 1 scan sau `Q=TRUE` | Đưa `IN` về FALSE để bộ đếm chắc chắn được reset trước lần chốt kế; vì vậy thời gian thực tế có thể dài hơn 5 giây một vài scan |
| Miền giá trị | BOOL `FALSE`/`TRUE` | Mẫu không có tín hiệu analog hoặc tham số số học từ cảm biến |

Phản hồi `RunningN` là tín hiệu do phần cứng/sa bàn đưa vào; mô phỏng có thể cấp trước để đại diện cho adapter phản hồi ổn định. Thời gian thực trên PLC phụ thuộc chu kỳ scan và độ trễ I/O. Ví dụ này không tự suy ra tình trạng cơ khí từ phản hồi ngoài.

## Bất biến an toàn

- `Lock1` loại trừ `Pump1Cmd`, `Lock2` loại trừ `Pump2Cmd`, kể cả khi `HighDemand=TRUE`.
- `StopOK=FALSE` luôn cho `Pump1Cmd=Pump2Cmd=FALSE`; việc đổi ưu tiên và lỗi không vượt quyền dừng.
- `HighDemand=FALSE` thì không bao giờ có hai lệnh chạy đồng thời.
- Hai cạnh lệnh mới không xuất hiện trong cùng scan. Mọi cạnh mới đi qua `StartReady`; `StaggerHold` được chốt sau cạnh mới và timer 5 giây giữ các cạnh tiếp theo. Bit `StaggerGap` dành một scan để reset timer.
- `Alarm1/Alarm2` bám vào khóa lỗi, và `AllPumpsFailed=Lock1 AND Lock2`.
- Khi hai Pref cùng TRUE, cả hai lệnh chạy bị chặn.

## Giới hạn triển khai

Mẫu có một task tuần hoàn, trạng thái cold start không lưu, không hỗ trợ phục hồi phiên chạy sau mất điện. Chưa hiện thực điều khiển PID mức/áp, xác nhận tiếp điểm contactor dính, đo dòng khởi động hoặc cơ cấu dự phòng khi cả hai bơm lỗi. Các chức năng E-Stop, bảo vệ quá tải, chống chạy khô và khóa liên động công suất phải bố trí bằng mạch an toàn/phần cứng độc lập và truyền lỗi phù hợp vào `FaultN`/`StopOK`. Ánh xạ tới đầu I/O vật lý phải kiểm tra lại theo CPU/module thực tế.

**Mức kiểm chứng:** `software_checked`, đã thực hiện mô phỏng và đối chiếu các định dạng xuất qua công cụ kho. Chưa import/build trên IDE Mitsubishi, Siemens hay CODESYS và chưa chạy PLC thật.

## Lệnh tạo và kiểm chứng

Chạy từ gốc repo bằng PowerShell, thiết lập UTF-8 và tránh phát sinh bytecode bên ngoài thư mục được phép:

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py validate 30_templates/G08_system/pump_duty_standby/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/pump_duty_standby/program.ladder.json --out 30_templates/G08_system/pump_duty_standby
python tools/evaluate_templates.py --group G08_system --only pump_duty_standby --no-report
python tools/mutate_templates.py --group G08_system --only pump_duty_standby --targets '^(Pump1Cmd|Pump2Cmd|Alarm1|Alarm2|AllPumpsFailed|Desired1|Desired2|StartReady|Pump1NewStart|Pump2NewStart|PrefConflict|DemandRise|NewCycle|AutoNewCycle|NextDuty2)$'
```

Đối chiếu hiện thực từng hãng và tài liệu có số trang tại `vendor_system.md`.

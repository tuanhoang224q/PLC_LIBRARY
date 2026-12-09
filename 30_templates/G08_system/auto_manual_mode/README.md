# auto_manual_mode – G08_system – S41 – lane B

## Mục đích và nguyên tắc

Mẫu chọn **Off / Manual / Auto** bằng **ba nút nhấn xung** `ModeOffBtn`, `ModeManBtn`, `ModeAutoBtn` (mức TRUE khi giữ). Các bit `PrevOff`, `PrevMan`, `PrevAuto` lưu trạng thái scan trước để nhận cạnh lên. Khi nhiều nút cùng phát xung, ưu tiên **Off > Manual > Auto**. `ModeOff`, `ModeManual`, `ModeAuto` luôn one-hot, gồm cả scan khởi động lạnh.

Chọn Auto cần `StopOK=TRUE`, `Alarm=FALSE`, `StopFault=FALSE`, `AllHome=TRUE`. `AutoStart` cũng là nút xung, tạo `AutoCycleActive` khi ở Auto, đã home và `CycleDone=FALSE`. Trong chu kỳ, `Motor1AutoReq`/`Motor2AutoReq` là yêu cầu mức từ bộ điều khiển chu kỳ giả lập. Cả hai cùng TRUE thì cả hai motor đều bị chặn. Trong Manual, các nút giữ `Motor1Man`/`Motor2Man` cho phép jog từng motor, hai nút đồng thời cũng bị chặn.

Khi yêu cầu Off/Manual lúc chu kỳ Auto còn chạy, `CycleStop` được giữ TRUE để tầng điều khiển chu kỳ hoàn tất sản phẩm hiện tại. `CycleDone=TRUE` xác nhận hoàn thành và cho phép đổi chế độ. Nếu mất `StopOK`, có `Alarm` hoặc watchdog lỗi, chuyển ngay về Off, hạ `AutoCycleActive`, `CycleStop`, `Motor1`, `Motor2`. Trạng thái `StopFault` là đèn trạng thái lỗi tự giữ và chỉ xóa bằng `StopFaultAck` ở Off, khi an toàn. `ModeOff` là chỉ thị trạng thái, vẫn TRUE khi dừng khẩn theo liên động.

## I/O và địa chỉ Mitsubishi FX3U

| Biến | Kiểu / hướng | FX3U | Ý nghĩa |
|---|---|---|---|
| `StopOK` | BOOL input | X000 | TRUE khi mạch stop ứng dụng khỏe |
| `Alarm` | BOOL input | X001 | TRUE khi tầng ngoài báo lỗi |
| `AllHome` | BOOL input | X002 | TRUE khi tất cả cơ cấu ở gốc |
| `ModeOffBtn` | BOOL input | X003 | Nút xung chọn Off |
| `ModeManBtn` | BOOL input | X004 | Nút xung chọn Manual |
| `ModeAutoBtn` | BOOL input | X005 | Nút xung chọn Auto |
| `AutoStart` | BOOL input | X006 | Nút xung khởi động chu kỳ Auto |
| `CycleDone` | BOOL input | X007 | Mức báo chu kỳ hiện tại đã hoàn tất |
| `Motor1Man` | BOOL input | X010 | Giữ để jog motor 1 |
| `Motor2Man` | BOOL input | X011 | Giữ để jog motor 2 |
| `Motor1AutoReq` | BOOL input | X012 | Yêu cầu motor 1 từ chu kỳ Auto |
| `Motor2AutoReq` | BOOL input | X013 | Yêu cầu motor 2 từ chu kỳ Auto |
| `StopFaultAck` | BOOL input | X014 | Xác nhận xóa lỗi timeout sau khi đã Off |
| `ModeOff` | BOOL output | Y000 | Trạng thái Off |
| `ModeManual` | BOOL output | Y001 | Trạng thái Manual |
| `ModeAuto` | BOOL output | Y002 | Trạng thái Auto |
| `CycleStop` | BOOL output | Y003 | Yêu cầu kết thúc có kiểm soát |
| `AutoCycleActive` | BOOL output | Y004 | Chu kỳ Auto đang chạy |
| `StopFault` | BOOL output | Y005 | Cờ lỗi chờ dừng vượt thời gian |
| `Motor1` | BOOL output | Y006 | Lệnh chạy cuối motor 1 |
| `Motor2` | BOOL output | Y007 | Lệnh chạy cuối motor 2 |

Nội bộ `PrevOff`–`PrevStart` dùng M0–M3, `OffRise`–`StartRise` dùng M4–M7, `SafeOK`–`AutoReady` dùng M8–M9, `StopRequest`–`Motor2Run` dùng M10–M20, `StopWatch` dùng T0. Các bit trung gian `Motor1Jog`, `Motor2Jog`, `Motor1Run`, `Motor2Run` minh họa sự độc quyền giữa nguồn Manual và Auto. Binding đầy đủ cho mọi biến nằm trong `program.ladder.json`; X/Y là địa chỉ ví dụ cần nối lại theo sơ đồ tủ.

## Tham số mô phỏng, bất biến và giới hạn

- `scan_ms=100`; `StopWatch` là TON 5000 ms. Timeout được kiểm trên mỗi scan, dung sai thực tế phụ thuộc chu kỳ quét và timer của CPU; phải chọn lại theo thời gian chu kỳ cơ khí.
- Mọi biến BOOL khởi tạo FALSE, `ModeOff` được tính TRUE cuối scan đầu. Không lưu chế độ, chu kỳ hay latch qua cold start. Không dùng phép toán số, chia, chuyển đổi hoặc biến REAL trong mẫu này.
- Bất biến one-hot; không bao giờ đồng thời `Motor1` và `Motor2`; không lấy lệnh motor từ Manual và Auto cùng lúc; motor chỉ chạy khi `StopOK` khỏe và không `Alarm`/`StopFault`.
- `StopOK=FALSE` buộc chế độ Off và các đầu ra điều khiển tải về FALSE cùng scan. Sau phục hồi liên động hoặc lỗi, cần chọn chế độ và tạo xung `AutoStart` mới, không tự phục hồi chu kỳ.
- `CycleDone` phải do tầng chu kỳ ngoài bảo đảm theo quy trình dừng có kiểm soát. Nếu không nhận trong 5000 ms, latch `StopFault`, chuyển Off ngay. Mất an toàn luôn ưu tiên dừng ngay, kể cả đang chờ kết thúc chu kỳ.
- `AllHome` chỉ được kiểm lúc vào Auto và lúc `AutoStart`. Việc giám sát vị trí trong chu kỳ, trình tự từng motor và xác nhận cơ cấu đã dừng thuộc tầng điều khiển khác; `Motor1AutoReq`/`Motor2AutoReq` có thể thay đổi trong chu kỳ.
- Mẫu phục vụ học tập/sa bàn. E-Stop, khóa cửa bảo vệ, bảo vệ quá tải, STO và contactor an toàn phải dùng phần cứng độc lập. Các lệnh `Motor1`/`Motor2` chưa bao gồm trình tự ramp, phản hồi thực của biến tần hay cơ cấu.

## Các file và mức kiểm chứng

`program.ladder.json` là **nguồn duy nhất** cho logic. Các file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh bằng công cụ, không chỉnh tay. `vendor_system.md` ghi hướng tích hợp theo hãng cùng nguồn số trang PDF. `testcases.json` kiểm quét lạnh, cạnh nút, ưu tiên, chặn Auto, jog, yêu cầu chu kỳ, hoàn tất dừng, mất StopOK/Alarm, watchdog 5 s và xác nhận lỗi.

Mức **software_checked** nghĩa là đã kiểm bằng công cụ repo, **chưa kiểm chứng trong IDE hãng hoặc trên PLC thực**.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/auto_manual_mode/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/auto_manual_mode/program.ladder.json --out 30_templates/G08_system/auto_manual_mode
python tools/evaluate_templates.py --group G08_system --only auto_manual_mode --no-report
python tools/mutate_templates.py --group G08_system --only auto_manual_mode --targets '^(ModeOff|ModeManual|ModeAuto|CycleStop|AutoCycleActive|StopFault|Motor1|Motor2|Motor1Jog|Motor2Jog|Motor1Run|Motor2Run|SafeOK|AutoReady|StopRequest|StopComplete|ToOff|ToMan|ToAuto|StartPermit|OffRise|ManRise|AutoRise|StartRise)$'
```

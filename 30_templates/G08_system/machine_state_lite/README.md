# machine_state_lite – G08_system – S41 – lane B

## Chức năng

Mẫu trạng thái vận hành rút gọn, lấy cảm hứng khái niệm PackML, phục vụ học tập/sa bàn. Có bảy trạng thái loại trừ nhau và mã `StateCode` INT cho HMI. Sử dụng nút xung `Start`, `Stop`, `Reset`, `Hold`, `Unhold`, `Abort`, `Clear`; bit `Prev*` nhớ ảnh scan trước để nhận cạnh lên. Các lệnh không hợp lệ tại trạng thái hiện hành bị bỏ qua. Trạng thái khởi động lạnh là `Stopped` khi `StopOK=TRUE`; nếu `StopOK=FALSE` máy chuyển `Aborted` ngay trong scan đầu.

| Trạng thái | Mã HMI | Chuyển hợp lệ |
|---|---:|---|
| `Stopped` | 0 | `Reset` → `Idle` |
| `Idle` | 1 | `Start` → `Starting` |
| `Starting` | 2 | `StartReady` → `Execute`, `Stop` → `Stopping`, timeout → `Aborted` |
| `Execute` | 3 | `Hold` → `Held`, `Stop` → `Stopping` |
| `Stopping` | 4 | `StopDone` → `Stopped`, timeout → `Aborted` |
| `Aborted` | 5 | `Clear` khi `StopOK=TRUE` và `Abort=FALSE` → `Stopped` |
| `Held` | 6 | `Unhold` → `Execute`, `Stop` → `Stopping` |

`Abort` hoặc `StopOK=FALSE` ưu tiên cao nhất từ mọi trạng thái. Tiếp theo là timeout, rồi `Stop`, rồi `Hold`/phản hồi bình thường. Nếu có `StopDone` hoặc `StartReady` đúng scan timer timeout, timeout vẫn ưu tiên. `Alarm` tự giữ khi hết thời gian `Starting` hoặc `Stopping`, chỉ xóa khi `Clear` hợp lệ từ `Aborted`. `RunEnable` chỉ TRUE tại `Execute` khi `StopOK` khỏe và không `Alarm`.

## I/O, trạng thái và ánh xạ FX3U

| Tag | Hướng / kiểu | Địa chỉ | Vai trò |
|---|---|---|---|
| `StopOK` | input BOOL | X000 | TRUE khi dừng ứng dụng khỏe |
| `Start` | input BOOL | X001 | Nút khởi động |
| `Stop` | input BOOL | X002 | Nút dừng có kiểm soát |
| `Reset` | input BOOL | X003 | Nút reset từ Stopped |
| `Hold` | input BOOL | X004 | Nút giữ chu kỳ |
| `Unhold` | input BOOL | X005 | Nút tiếp tục từ Held |
| `Abort` | input BOOL | X006 | Nút hủy ngay |
| `Clear` | input BOOL | X007 | Nút xóa trạng thái Aborted |
| `StartReady` | input BOOL | X010 | Phản hồi cơ cấu sẵn sàng chạy |
| `StopDone` | input BOOL | X011 | Phản hồi cơ cấu đã dừng |
| `Stopped` | output BOOL | Y000 | Đã dừng |
| `Idle` | output BOOL | Y001 | Đã Reset, chờ Start |
| `Starting` | output BOOL | Y002 | Đang khởi động |
| `Execute` | output BOOL | Y003 | Đang chạy chu kỳ |
| `Stopping` | output BOOL | Y004 | Đang dừng có kiểm soát |
| `Aborted` | output BOOL | Y005 | Bị hủy/lỗi |
| `Held` | output BOOL | Y006 | Đang giữ |
| `Alarm` | output BOOL | Y007 | Latch timeout |
| `RunEnable` | output BOOL | Y010 | Cho phép chạy trong Execute |
| `StateCode` | output INT | D0 | Mã HMI 0–6 |

Các bit `PrevStart`–`PrevClear` sử dụng M0–M6; `StartRise`–`ClearRise` dùng M7–M13. `WasStopped`, `StartTimeout`, `StopTimeout` và các bit chuyển `To*` dùng M14–M23. `StartingWatch=T0` và `StoppingWatch=T1`. Mọi binding đầy đủ ở `program.ladder.json`; địa chỉ X/Y là minh họa, cần nối theo module phần cứng thật.

## Thời gian, bất biến và ranh giới

- Chu kỳ quét mô phỏng **100 ms**; thời gian tối đa `Starting` **3000 ms**, `Stopping` **4000 ms**, là tham số sa bàn. TON tính từ scan kế tiếp sau khi vừa vào trạng thái, ngưỡng phụ thuộc cách thực thi timer và chu kỳ quét thực.
- `StartReady` và `StopDone` là tín hiệu mức do logic cơ khí bên ngoài cấp. `Starting` chỉ chuyển `Execute` nếu thấy `StartReady`; `Stopping` chỉ chuyển `Stopped` nếu thấy `StopDone` trước ngưỡng timeout.
- Luôn đúng một trong bảy bit trạng thái TRUE; `StateCode` nằm trong 0–6 và khớp bit đang TRUE; `RunEnable` chỉ có trong `Execute`. Mất `StopOK` hạ RunEnable và vào Aborted cùng scan.
- Sau `Abort`, mất `StopOK` hoặc timeout, máy không tự chạy lại. Phải phục hồi điều kiện, phát xung `Clear`, `Reset`, `Start` mới rồi có `StartReady` để vào Execute.
- Không lưu trạng thái hay Alarm khi cold start. Các nút giữ mức không phát lại cạnh sau khi đổi trạng thái; cần nhả rồi nhấn lại. Mọi lệnh không hợp lệ bị bỏ qua.
- Mẫu không điều khiển ramp, tốc độ, van hay trục thực; `RunEnable` là mức cho phép tầng trình tự bên ngoài. E-Stop, bảo vệ cửa, contactor, STO và mạch an toàn độc lập ngoài phạm vi.
- PackML chỉ được dùng làm tham khảo khái niệm trạng thái. **Chưa có nguồn trong kho** để viện dẫn tiêu chuẩn PackML hoặc khẳng định tính tuân thủ PackML.

## Nguồn chuẩn, sinh file và kiểm chứng

`program.ladder.json` là nguồn duy nhất, schema 1.1, profile `analog_v1`, startup `cold_nonretentive`. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` là kết quả exporter, không chỉnh tay. `testcases.json` kiểm cold start, các chuyển hợp lệ, cạnh và lệnh sai, ưu tiên dừng, Abort, Hold, hết giờ và biên thời gian. Xem `vendor_system.md` để port sang từng hãng có nguồn.

Mức **software_checked** chỉ phản ánh kiểm thử software trong repo; chưa build/import ở IDE hãng hoặc chạy PLC thật.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/machine_state_lite/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/machine_state_lite/program.ladder.json --out 30_templates/G08_system/machine_state_lite
python tools/evaluate_templates.py --group G08_system --only machine_state_lite --no-report
python tools/mutate_templates.py --group G08_system --only machine_state_lite --targets '^(Stopped|RunEnable|WasStopped|ToIdle|ToStarting|ToExecute|ToStopping|ToHeld|ToStopped|ToAborted)$'
```

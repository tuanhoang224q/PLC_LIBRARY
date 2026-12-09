# axis_soft_limits_guard - GĐ 6.7 - S40 luồng C - analog_v1 - software_checked

## Dùng cho

Lớp bảo vệ giới hạn mềm. Chặn mục tiêu ngoài dải, tính hướng cho phép, theo dõi vị trí đang chạy, cảnh báo khi chưa home và chỉ cho jog chậm để dò gốc. Mẫu cho sa bàn kỹ sư PLC, không vận hành máy thật.

## Biến + ánh xạ FX3U

| Biến | Kiểu/vai trò | FX3U |
|---|---|---|
| `Enable` | BOOL / input | `X000` |
| `StopOK` | BOOL / input | `X001` |
| `AxPowered` | BOOL / input | `X002` |
| `AxHomed` | BOOL / input | `X003` |
| `AxStandstill` | BOOL / input | `X004` |
| `AxBusy` | BOOL / input | `X005` |
| `AxDone` | BOOL / input | `X006` |
| `AxError` | BOOL / input | `X007` |
| `AxAborted` | BOOL / input | `X010` |
| `LimitPosOK` | BOOL / input | `X011` |
| `LimitNegOK` | BOOL / input | `X012` |
| `AxActPos` | DINT / input | `D0` |
| `AxErrorId` | INT / input | `D2` |
| `AxEnable` | BOOL / output | `Y000` |
| `AxResetExec` | BOOL / output | `Y001` |
| `AxHomeExec` | BOOL / output | `Y002` |
| `AxMoveAbsExec` | BOOL / output | `Y003` |
| `AxMoveRelExec` | BOOL / output | `Y004` |
| `AxVelExec` | BOOL / output | `Y005` |
| `AxStopExec` | BOOL / output | `Y006` |
| `AxHaltExec` | BOOL / output | `Y007` |
| `AxJogFwd` | BOOL / output | `Y010` |
| `AxJogRev` | BOOL / output | `Y011` |
| `AxTargetPos` | DINT / output | `D3` |
| `AxDistance` | DINT / output | `D5` |
| `AxVelocity` | DINT / output | `D7` |
| `StartAbs` | BOOL / input | `X013` |
| `JogFwdPB` | BOOL / input | `X014` |
| `JogRevPB` | BOOL / input | `X015` |
| `AlarmAck` | BOOL / input | `X016` |
| `SoftMin` | DINT / input | `D9` |
| `SoftMax` | DINT / input | `D11` |
| `RequestedPos` | DINT / input | `D13` |
| `MoveAllowedFwd` | BOOL / output | `Y012` |
| `MoveAllowedRev` | BOOL / output | `Y013` |
| `WarningUnhomed` | BOOL / output | `Y014` |
| `Alarm` | BOOL / output | `Y015` |
| `ConfigOK` | BOOL / internal | `M0` |
| `TargetOK` | BOOL / internal | `M1` |
| `StartRise` | BOOL / internal | `M2` |
| `PrevStart` | BOOL / internal | `M3` |
| `MovePending` | BOOL / internal | `M4` |
| `StopPending` | BOOL / internal | `M5` |
| `JogPermit` | BOOL / internal | `M6` |
| `UnsafeMotion` | BOOL / internal | `M7` |
| `StopTimeout` | BOOL / internal | `M8` |
| `MoveTimer` | TON / instance | `T0` |
| `StopTimer` | TON / instance | `T1` |

Các X/Y/M/D là ảnh logic mô phỏng, được sinh theo `bindings.mitsubishi_fx3u`. BOOL input X, BOOL output Y, nội bộ M, INT một D và DINT hai D liên tiếp trong D0–D6999. Tên symbolic dùng ở tầng ứng dụng, không ngầm định chân PTO. DINT vị trí/khoảng cách = 0,01 mm; vận tốc = 0,01 mm/s và phải dương. Mốc min/max mô phỏng phụ thuộc hành trình sa bàn. Giá trị ở đầu scan đến từ adapter.

## Giao diện trục trừu tượng & hợp đồng handshake

Output adapter: `AxEnable` (mức tương tự `MC_Power.Enable`), `AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`, `AxTargetPos`, `AxDistance`, `AxVelocity`. Input adapter: `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK`. LimitPosOK/NegOK TRUE nghĩa là **chưa chạm hành trình**.

Lệnh `*Exec` được giữ TRUE từ cạnh khởi phát đến khi `Done/Error/Aborted`, sau đó hạ tối thiểu **một scan** trước cạnh kế tiếp. Adapter phải giữ phản hồi `Done/Error/Aborted` TRUE khi Execute còn TRUE (PLCopen `adac5d8d5f77` tr.19–25) và MUX phản hồi đúng lệnh sở hữu, không trộn phản hồi của các FB. Adapter phát xung native hoặc giữ EN native đúng loại lệnh hãng. `AxJogFwd/Rev` là yêu cầu mức. Trong mẫu này chỉ một lệnh motion được sở hữu tại một thời điểm; các output Exec không dùng giữ FALSE.

## Logic theo rung

1. `ConfigOK` đòi `SoftMin < SoftMax`, `TargetOK` buộc mục tiêu nằm trong dải, kể cả hai biên. `MoveAllowedFwd/Rev` kiểm tra chiều, home, limit, Enable và lỗi.
2. `StartRise` lấy cạnh từ `PrevStart`. `MovePending` chốt yêu cầu hợp lệ, target được lấy tại thời điểm chốt. `MoveTimer` 5 s giám sát hoàn tất, lỗi hoặc Aborted.
3. `UnsafeMotion` bắt vượt dải khi Busy, cấu hình sai hoặc hành trình tác động. Alarm chốt, `StopPending` ưu tiên phát `AxStopExec`, `StopTimer` 3 s theo dõi Standstill.
4. `AxJogFwd/Rev` chỉ cho một chiều và giữ mức. Khi chưa home chỉ jog với vận tốc mô phỏng 100 = 1 mm/s, kèm `WarningUnhomed`. Jog đã home cũng dùng tốc độ này. Hết lỗi cần Ack và cạnh Start mới.

Các rung trong JSON được xử lý trên xuống, action sau thấy kết quả trước trong cùng scan. TON chạy liên tục từng scan, không gọi điều kiện. Lỗi Alarm chốt đến khi có `AlarmAck` trong trạng thái dừng an toàn; Start mới là cạnh `FALSE → TRUE`, nên giữ Start TRUE qua lỗi không gây tự chạy.

## An toàn/giả định/giới hạn

`SoftMin/SoftMax` cần cấu hình trước khi khởi động. Trong trạng thái chưa home soft limit chưa có hiệu lực, chỉ jog chậm và điều kiện hardware limit vẫn được kiểm soát. Không phát absolute khi chưa home. Cảnh báo limit tác động chốt lỗi, kể cả khi không Busy. Stop giữ yêu cầu trong quá trình dừng, timeout Stop hạ Enable. Trường hợp lệnh jog mức dùng adapter jog có watchdog riêng theo cấu hình hãng.

Stop ưu tiên mọi chuyển động, `AxError` / `StopOK=FALSE` / `Enable=FALSE` hủy Exec chuyển động. Không chạy tuyệt đối khi chưa homed; không chạy vào chiều chạm hành trình. Watchdog giả định chu kỳ scan 100 ms. Cờ Done/Aborted/Error là kết quả lệnh đang giữ Execute, adapter phải bảo đảm thứ tự này. Không tự khởi động sau lỗi. Mạch dừng khẩn/STO/hành trình cứng nằm ngoài phạm vi mẫu, hoạt động độc lập. Test chỉ khẳng định software_checked; chưa import/build IDE, chưa chạy CPU/drive thực.

## Ánh xạ sang hãng thật

Xem [`vendor_motion.md`](vendor_motion.md), gồm PLCopen/CODESYS, FX3U/FX5, Siemens S7-1200 PTO, Veichi VC/VC5 và tình trạng Inovance. Đổi đơn vị DINT ứng dụng sang kỹ thuật/step native và chọn giới hạn tăng tốc, giảm tốc, home theo project, không suy ra từ ví dụ.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `testcases.json` là ca mô phỏng. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ do lệnh `python tools/ladder_ir.py export 30_templates/G07_motion/axis_soft_limits_guard/program.ladder.json --out 30_templates/G07_motion/axis_soft_limits_guard` tạo. Không sửa tay file sinh.

## Kiểm thử

`python tools/ladder_ir.py validate 30_templates/G07_motion/axis_soft_limits_guard/program.ladder.json` → VALID. `python tools/evaluate_templates.py --group G07_motion --only axis_soft_limits_guard --no-report` → PASS. XSD → PASS 1/1. Bộ kiểm thử gồm **13 ca, 21 invariant** trên ST + FX3U IL. Automut bỏ từng contact lệnh: **16/25 bị bắt**, **9 tương đương** do các rung chặn phía trước. Bổ sung kiểm tra từng scan cho `AxEnable`, lệnh Stop, jog đơn hướng và đích thay đổi trong khi chạy. Cần kiểm tra lại hợp đồng adapter, tham số motion và trạng thái lệnh bằng IDE trước khi tích hợp.

# axis_stop_halt - GĐ 6.7 - S40 luồng C - analog_v1 - software_checked

## Dùng cho

Phân biệt Halt dừng vận hành có thể bị ghi đè và Stop ưu tiên mọi lệnh, khóa cấp lệnh mới cho tới khi kết thúc và nút nhả, đồng thời giám sát thời gian dừng. Mẫu cho sa bàn kỹ sư PLC, không vận hành máy thật.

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
| `StartPB` | BOOL / input | `X013` |
| `HaltPB` | BOOL / input | `X014` |
| `StopPB` | BOOL / input | `X015` |
| `AlarmAck` | BOOL / input | `X016` |
| `Alarm` | BOOL / output | `Y012` |
| `StopLocked` | BOOL / output | `Y013` |
| `RunPending` | BOOL / internal | `M0` |
| `HaltPending` | BOOL / internal | `M1` |
| `StopPending` | BOOL / internal | `M2` |
| `PrevStart` | BOOL / internal | `M3` |
| `StartRise` | BOOL / internal | `M4` |
| `StopTimeout` | BOOL / internal | `M5` |
| `RunTimer` | TON / instance | `T0` |
| `StopTimer` | TON / instance | `T1` |
| `HaltTimer` | TON / instance | `T2` |

Các X/Y/M/D là ảnh logic mô phỏng, được sinh theo `bindings.mitsubishi_fx3u`. BOOL input X, BOOL output Y, nội bộ M, INT một D và DINT hai D liên tiếp trong D0–D6999. Tên symbolic dùng ở tầng ứng dụng, không ngầm định chân PTO. DINT vị trí/khoảng cách = 0,01 mm; vận tốc = 0,01 mm/s và phải dương. Mốc min/max mô phỏng phụ thuộc hành trình sa bàn. Giá trị ở đầu scan đến từ adapter.

## Giao diện trục trừu tượng & hợp đồng handshake

Output adapter: `AxEnable` (mức tương tự `MC_Power.Enable`), `AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`, `AxTargetPos`, `AxDistance`, `AxVelocity`. Input adapter: `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK`. LimitPosOK/NegOK TRUE nghĩa là **chưa chạm hành trình**.

Lệnh `*Exec` được giữ TRUE từ cạnh khởi phát đến khi `Done/Error/Aborted`, sau đó hạ tối thiểu **một scan** trước cạnh kế tiếp. Adapter phải giữ phản hồi `Done/Error/Aborted` TRUE khi Execute còn TRUE (PLCopen `adac5d8d5f77` tr.19–25) và MUX phản hồi đúng lệnh sở hữu, không trộn phản hồi của các FB. Adapter phát xung native hoặc giữ EN native đúng loại lệnh hãng. `AxJogFwd/Rev` là yêu cầu mức. Trong mẫu này chỉ một lệnh motion được sở hữu tại một thời điểm; các output Exec không dùng giữ FALSE.

## Logic theo rung

1. `StartRise` phát hiện Start mới. `RunPending` chốt lệnh `AxVelExec` tốc độ ví dụ 500 = 5 mm/s khi trục đã home và đứng yên, chiều dương hợp lệ. `RunTimer` 5 s giám sát phản hồi adapter.
2. `HaltPB` kết thúc Run và chốt `HaltPending`, phát `AxHaltExec`; `HaltTimer` 3 s bắt timeout. Sau Halt cần Start mới.
3. `StopPB`, `StopOK=FALSE`, `AxError` khóa `StopLocked` và chốt `StopPending`. `AxStopExec` giữ đến Done, Error hoặc Aborted. Chỉ nhả khóa khi đã về Standstill, nút Stop nhả và StopOK tốt.
4. `StopTimer` 3 s chờ Standstill, timeout chốt Alarm và hạ `AxEnable`. `AlarmAck` chỉ hợp lệ khi dừng, trục hết lỗi và Stop đã nhả. `PrevStart` buộc nhả Start trước lần chạy tiếp.

Các rung trong JSON được xử lý trên xuống, action sau thấy kết quả trước trong cùng scan. TON chạy liên tục từng scan, không gọi điều kiện. Lỗi Alarm chốt đến khi có `AlarmAck` trong trạng thái dừng an toàn; Start mới là cạnh `FALSE → TRUE`, nên giữ Start TRUE qua lỗi không gây tự chạy.

## An toàn/giả định/giới hạn

MC_Stop có ưu tiên tuyệt đối và giữ Stopping cho tới Done rồi Execute thấp (`adac5d8d5f77` tr.31). MC_Halt dừng êm và có thể bị một lệnh mới ghi đè ở runtime (`adac5d8d5f77` tr.33). Trong mẫu này Halt hoàn tất rồi cho Start mới theo ứng dụng. Lệnh Stop từ lỗi chỉ là yêu cầu điều khiển phần mềm; nếu drive đã vào ErrorStop, adapter phải xử lý và không dựa vào STOP FB để đảm bảo an toàn.

Stop ưu tiên mọi chuyển động, `AxError` / `StopOK=FALSE` / `Enable=FALSE` hủy Exec chuyển động. Không chạy tuyệt đối khi chưa homed; không chạy vào chiều chạm hành trình. Watchdog giả định chu kỳ scan 100 ms. Cờ Done/Aborted/Error là kết quả lệnh đang giữ Execute, adapter phải bảo đảm thứ tự này. Không tự khởi động sau lỗi. Mạch dừng khẩn/STO/hành trình cứng nằm ngoài phạm vi mẫu, hoạt động độc lập. Test chỉ khẳng định software_checked; chưa import/build IDE, chưa chạy CPU/drive thực.

## Ánh xạ sang hãng thật

Xem [`vendor_motion.md`](vendor_motion.md), gồm PLCopen/CODESYS, FX3U/FX5, Siemens S7-1200 PTO, Veichi VC/VC5 và tình trạng Inovance. Đổi đơn vị DINT ứng dụng sang kỹ thuật/step native và chọn giới hạn tăng tốc, giảm tốc, home theo project, không suy ra từ ví dụ.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `testcases.json` là ca mô phỏng. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ do lệnh `python tools/ladder_ir.py export 30_templates/G07_motion/axis_stop_halt/program.ladder.json --out 30_templates/G07_motion/axis_stop_halt` tạo. Không sửa tay file sinh.

## Kiểm thử

`python tools/ladder_ir.py validate 30_templates/G07_motion/axis_stop_halt/program.ladder.json` → VALID. `python tools/evaluate_templates.py --group G07_motion --only axis_stop_halt --no-report` → PASS. XSD → PASS 1/1. Bộ kiểm thử gồm **9 ca, 14 invariant** trên ST + FX3U IL. Automut bỏ từng contact lệnh: **8/23 bị bắt**, **15 tương đương** do các rung chặn phía trước. Kiểm tra thêm mất Home/Powered/limit khi chạy, yêu cầu Start mới, chặn lệnh sau Done/Aborted và ưu tiên dừng. Cần kiểm tra lại hợp đồng adapter, tham số motion và trạng thái lệnh bằng IDE trước khi tích hợp.

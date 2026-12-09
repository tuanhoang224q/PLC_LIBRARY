# Băng tải một vùng Auto/Manual và giám sát kẹt

`conveyor_jam_auto_manual` · GĐ 6.9 · `core_scan_v1` · `software_checked`

## Dùng cho

Học lập trình băng tải một vùng trên sa bàn. Dựa trên mô tả và bảng I/O Project_01_Conveyor (MIT), mẫu G08 `pump_duty_standby` (giám sát, khóa lỗi) và G03 `step_sequence` (thứ tự xử lý).

## Biến và ánh xạ

| Biến | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| StartPB | X000 | I0.0 | Start NO, giữ chạy Manual |
| StopOK | X001 | I0.1 | Stop NC, TRUE khi khỏe |
| EStopOK | X002 | I0.2 | Dừng khẩn NC, TRUE khi khỏe |
| ResetPB | X003 | I0.3 | Nút xóa lỗi NO |
| ModeAuto | X004 | I0.4 | TRUE chọn Auto |
| EntrySensor | X005 | I0.5 | Có hàng vào |
| ExitSensor | X006 | I0.6 | Xác nhận hàng ra |
| JamOK | X007 | I0.7 | NC, TRUE khi khỏe |
| MotorCmd | Y000 | Q0.0 | Lệnh chạy động cơ |
| RunLamp | Y001 | Q0.1 | Đèn lệnh chạy |
| AlarmLamp | Y002 | Q0.2 | Đèn lỗi/dừng khẩn |
| AutoLamp | Y003 | Q0.3 | Đèn chọn Auto |
| MasterEnable | M0 | M0.0 | Cho phép điều khiển |
| RunLatch | M1 | M0.1 | Tự giữ phiên |
| Fault | M2 | M0.2 | Lỗi tổng tự giữ |
| AutoRunCmd | M3 | M0.5 | Trạng thái giao hàng |
| ModeChanged | M4 | M2.0 | Đổi chế độ |
| PrevModeAuto | M5 | M2.1 | Chế độ scan trước |
| StartReleased | M6 | M2.2 | Start đã nhả |
| ResetReleased | M7 | M2.3 | Reset đã nhả |
| StartPulse | M8 | M2.4 | Cạnh Start |
| ResetPulse | M9 | M2.5 | Cạnh Reset |
| ResetAllowed | M10 | M2.6 | Điều kiện xóa lỗi |
| RunRequest | M11 | M2.7 | Yêu cầu phiên |
| AutoDemand | M12 | M3.0 | Yêu cầu giao hàng |
| TimeoutFault | M13 | M3.1 | Lỗi timeout tự giữ |
| EntryConsumed | M14 | M3.2 | Đã nhận hàng ở đầu vào |
| JamTimer | T0 | DB1 | TON 3 s |
| AutoTimeout | T1 | DB2 | TON 15 s |

## Hoạt động

- MCR logic MasterEnable = StopOK AND EStopOK. Nhấn Start mới để tự giữ phiên; Stop, EStop, lỗi, đổi chế độ hoặc giữ Reset hủy phiên.
- Manual: giữ Start chạy, nhả Start dừng; phiên vẫn được cho phép. Nhấn lại để chạy.
- Auto: sau Start, hàng ở EntrySensor khởi động giao hàng nếu ExitSensor trống. Hàng rời EntrySensor vẫn tiếp tục chạy. ExitSensor xác nhận thì dừng. Nếu EntrySensor còn giữ, chờ nhả trước khi nhận hàng mới.
- JamOK mất liên tục 3 s tạo Fault kể cả khi dừng. AutoDemand kéo dài 15 s tạo TimeoutFault và Fault. ExitSensor ở scan biên ưu tiên kết thúc giao hàng.
- Xóa lỗi bằng cạnh Reset mới khi MCR khỏe, JamOK khỏe; nếu có timeout còn cần ExitSensor xác nhận. Sau đó nhấn Start mới. Alarm sáng liên tục khi Fault hoặc EStop mất; RunLamp theo MotorCmd, AutoLamp theo ModeAuto.

## Trình tự/trạng thái

| Rung | Xử lý |
|---|---|
| r01-r05 | MCR, đổi chế độ, cạnh Start/Reset, điều kiện Reset |
| r06-r09 | Giám sát kẹt, yêu cầu phiên và giao hàng, TON giao hàng |
| r10-r14 | Chốt lỗi, hủy phiên khi lỗi, giữ giao hàng, ghi nhận đầu vào |
| r15-r18 | Lệnh động cơ và đèn |
| r19-r21 | Lưu trạng thái cho scan sau |

## An toàn

Mẫu học tập, không phải chương trình PLC an toàn. Dừng khẩn và bảo vệ quá tải phải có mạch cứng độc lập. MasterEnable chỉ là cho phép logic. Đổi chế độ cắt MotorCmd trong scan phát hiện và yêu cầu nhả/nhấn lại Start; quá trình giảm tốc thực tế do phần cứng phù hợp đảm nhiệm. Cold start không retentive, Start/Reset đang giữ không tạo cạnh.

## Khác bản gốc

- Giải quyết mô tả Manual giữ nút và SET/RST trong PDF bằng lệnh chạy theo nút giữ.
- MCR xét cả StopOK; không giữ lệnh cũ khi đổi chế độ, dừng khẩn hoặc lỗi.
- JamOK mất được giám sát liên tục, không chỉ khi động cơ chạy. Timeout tạo lỗi tự giữ thay vì chỉ dừng giao hàng.
- Reset yêu cầu điều kiện khỏe và cạnh mới; bổ sung chống nhận lặp khi EntrySensor giữ.
- Bỏ bit mode phụ và EStopAck của bản gốc; dùng đèn Alarm sáng liên tục do không có nút xác nhận độc lập.

## Giả định

Sa bàn một vùng, một kiện tại một thời điểm; không xếp hàng. Cảm biến ra TRUE khi xác nhận. Khi timeout, người vận hành kiểm tra và đưa hệ thống về điều kiện xác nhận ra trước khi Reset. Các timer không retentive. Scan mô phỏng 100 ms.

## Kiểm thử

Chạy từ thư mục gốc repo:

| Lệnh | Kết quả |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json --out 30_templates/G09_projects/conveyor_jam_auto_manual` | EXPORTED |
| `python tools/evaluate_templates.py --group G09_projects --only conveyor_jam_auto_manual --no-report` | 32 kiểm tra đạt |
| `python tools/plc_validate.py --template conveyor_jam_auto_manual` | ok true, 15/15 ca đạt |
| `python tools/plc_lint.py 30_templates/G09_projects/conveyor_jam_auto_manual/program.ladder.json` | 0 error, 0 warning, 8 info L011 có chủ đích |
| `python tools/mutate_templates.py --group G09_projects --only conveyor_jam_auto_manual --all --targets ".*"` | 14/14 đột biến bị phát hiện |

17 invariant; mô phỏng scan 100 ms, bao phủ Manual, Auto, Stop, EStop, Reset, đổi chế độ, cold start, timeout và các biên thời gian. Hai lần xuất bằng cùng exporter với chính sách ghi LF cho kết quả byte giống nhau ở cả 4 file. Trên Windows, CLI mặc định ghi CRLF; đã gọi lại exporter với newline LF, không sửa nội dung các file xuất bằng tay.

## Nguồn

- Project_01_Conveyor: `316d537c3afb`, trang 1 (PDF), README cùng thư mục nguồn, MIT.
- FX3U: `42ccf0ec3a21`, trang 90-103, 185-203.
- FX5: `31932c6bc71b`, trang 138-140.
- S7-1200: `2858fe1bb0a9`, trang 82-89, 201-206.
- IEC: `63b123cc9026`, trang 40-41.

## Giới hạn

Chỉ kiểm chứng mô hình phần mềm, chưa nạp PLC, chưa xác nhận thời gian dừng cơ khí, phản hồi contactor, mất điện thực tế hoặc biên dịch trong GX Works, TIA Portal, CODESYS.

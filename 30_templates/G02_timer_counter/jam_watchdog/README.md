# Giám sát kẹt băng tải bằng watchdog 8 s

`jam_watchdog` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Băng tải có sản phẩm đi qua cảm biến với thời gian giữa các cạnh dưới 8 s.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Nút chạy |
| StopOK | BOOL | Input | X001 | TRUE khi khoẻ |
| PartSensor | BOOL | Input | X002 | Cảm biến sản phẩm |
| AckPB | BOOL | Input | X003 | Nút xác nhận lỗi |
| ConveyorRun | BOOL | Output | Y000 | Lệnh chạy |
| JamAlarm | BOOL | Output | Y001 | Báo lỗi tự giữ |
| StartPulse | BOOL | Nội bộ | M0 | Cạnh lên Start |
| StartPrev | BOOL | Nội bộ | M1 | Start scan trước |
| AckPulse | BOOL | Nội bộ | M2 | Cạnh lên Ack |
| AckPrev | BOOL | Nội bộ | M3 | Ack scan trước |
| SensorChanged | BOOL | Nội bộ | M4 | Cạnh lên hoặc xuống |
| SensorPrev | BOOL | Nội bộ | M5 | Cảm biến scan trước |
| RunRequest | BOOL | Nội bộ | M6 | Lệnh trước watchdog |
| Watchdog | TON | Timer | T0 | 8 s |

## Hoạt động
- Start cạnh lên khởi động và tự giữ lệnh chạy; mất StopOK ngắt chạy. Start đồng thời Ack bị chặn; Ack không ngắt máy đang chạy khoẻ.
- Cạnh lên hoặc xuống PartSensor reset watchdog. Hết 8 s thì SET JamAlarm, ngắt ConveyorRun cùng scan.
- Ack cạnh lên chỉ xoá lỗi khi đã dừng, Start nhả và StopOK khoẻ.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Cạnh lên Start. |
| r2 | OUT StartPrev | `StartPB` | Lưu Start. |
| r3 | OUT AckPulse | `(AckPB AND NOT AckPrev)` | Cạnh lên Ack. |
| r4 | OUT AckPrev | `AckPB` | Lưu Ack. |
| r5 | OUT SensorChanged | `((PartSensor AND NOT SensorPrev) OR (NOT PartSensor AND SensorPrev))` | Phát hiện thay đổi hai chiều. |
| r6 | OUT SensorPrev | `PartSensor` | Lưu cảm biến sau phát hiện cạnh. |
| r7 | RST JamAlarm | `(AckPulse AND NOT ConveyorRun AND StopOK AND NOT StartPB)` | Xoá lỗi khi đã dừng, Start nhả và StopOK khoẻ. |
| r8 | OUT RunRequest | `(StopOK AND NOT JamAlarm AND ((StartPulse AND NOT AckPB) OR ConveyorRun))` | Tự giữ lệnh, chặn Start đồng thời Ack. |
| r9 | TON Watchdog 8000 ms | `(RunRequest AND NOT SensorChanged)` | Không có cạnh liên tục trong 8 s. |
| r10 | SET JamAlarm | `Watchdog.Q` | Giữ báo lỗi, SET sau RST. |
| r11 | OUT ConveyorRun | `(RunRequest AND NOT JamAlarm)` | Dừng cùng scan phát hiện lỗi. |

## Đấu nối và an toàn
- Stop NC đưa vào StopOK; bảo vệ quá tải và relay an toàn ngắt contactor cứng. E-Stop ngoài PLC.
- Cảm biến phải giữ trạng thái đủ lâu để PLC lấy mẫu; xác nhận khoảng cách sản phẩm và thời gian dừng cơ khí.

## Giả định
- Thiết kế nội bộ; giám sát lệnh chạy, không có phản hồi tốc độ hoặc contactor.
- StopOK TRUE khi khoẻ. Ack chặn Start mới nhưng không ngắt băng tải đang chạy khoẻ; chỉ cạnh lên Ack khi đã dừng, StopOK khoẻ và Start nhả mới xoá lỗi. Phải nhả rồi nhấn Start lại. Start đã TRUE lúc cold start được xem là cạnh lên.
- SensorPrev cập nhật cả khi dừng; cảm biến TRUE lúc cold start được xem là thay đổi. Chỉ phát hiện cạnh lấy mẫu được.
- Preset cố định 8000 ms; với scan 100 ms, scan TRUE đầu tiên là t=0, Q TRUE tại quan sát thứ 81 (t=8 s). Alarm không lưu qua mất điện.
- E-Stop và bảo vệ quá tải dùng mạch cứng độc lập.
- X/Y bát phân, M/T thập phân; kiểm tra cấu hình I/O và vùng nhớ CPU. Profile chỉ hỗ trợ preset cố định, không đọc ET/CV; sai số scan và tick timer thực tế.
- FX3U có LDP/LDF (42ccf0ec3a21 trang PDF 201). FX5 có R_TRIG/F_TRIG và TON (31932c6bc71b trang PDF 1378–1380, 1393–1394); Siemens có R_TRIG/F_TRIG và IEC TON (2858fe1bb0a9 trang PDF 200–204). Xác nhận trạng thái cạnh lúc khởi động.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn; sửa rồi export lại. |
| program.st | ST CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U cho GX Works |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | Network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/jam_watchdog/program.ladder.json --out 30_templates/G02_timer_counter/jam_watchdog`

## Kiểm thử

5 kịch bản, 641 scan mỗi mô hình; bất biến mỗi scan: `NOT (ConveyorRun AND NOT StopOK)`, `NOT (ConveyorRun AND JamAlarm)`.
- kẹt đúng biên và xác nhận lỗi
- cạnh lên và xuống reset watchdog tại biên
- dừng giữa chừng và Start giữ
- Ack bị chặn khi Start giữ hoặc StopOK lỗi
- Start đồng thời Ack bị chặn; giữ Ack qua lúc kẹt không tự xoá lỗi

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only jam_watchdog --no-report`.
Chưa nhập/biên dịch GX Works, CODESYS, TIA Portal và chưa chạy PLC thật.

## Nguồn
- Logic ứng dụng là thiết kế nội bộ; chưa tìm thấy ví dụ tương ứng trong kho.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 100–100 – Timer thường FX3U 100 ms, reset khi mất điều kiện.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 102–102 – Preset K và độ chính xác timer.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 185–193 – LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 202–203 – ORB và ANB.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 216–217 – SET/RST giữ bit và thứ tự rung.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 201–201 – LDP/LDF phát hiện cạnh.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), trang PDF 1378–1380 – FX5 R_TRIG/F_TRIG.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, trang PDF 200–200 – Siemens bộ nhớ cạnh và R_TRIG/F_TRIG.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), trang PDF 1393–1394 – FX5 TON và TON_10.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, trang PDF 201–204 – Siemens IEC TON và TP.

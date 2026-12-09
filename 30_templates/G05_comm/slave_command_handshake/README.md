# slave_command_handshake - GĐ 6.5 - S38 luồng C - analog_v1 - software_checked

## Dùng cho
Handshake lệnh SCADA, chống lặp CmdSeq và giám sát heartbeat. Sa bàn và bài học Modbus slave/server, SCADA/HMI là master. CmdSeq mới tạo một lệnh; Stop luôn được nhận; Start chỉ khi không Fault và LocalStopOK. Mất master sau 3 s, tùy StopOnLoss.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U minh họa |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| LocalStopOK | BOOL | input | X001 |
| Fault | BOOL | input | X002 |
| StopOnLoss | BOOL | input | X003 |
| CmdCode | INT | input | D0 |
| CmdSeq | INT | input | D1 |
| Heartbeat | INT | input | D2 |
| Running | BOOL | output | Y000 |
| MasterLost | BOOL | output | Y001 |
| ResetFaultPulse | BOOL | output | Y002 |
| AckSeq | INT | output | D3 |
| CmdResult | INT | output | D4 |
| PrevSeq | INT | internal | D5 |
| PrevHeartbeat | INT | internal | D6 |
| NewCommand | BOOL | internal | M0 |
| NewHeartbeat | BOOL | internal | M1 |
| Activity | BOOL | internal | M2 |
| IsStart | BOOL | internal | M3 |
| IsStop | BOOL | internal | M4 |
| IsReset | BOOL | internal | M5 |
| ValidCode | BOOL | internal | M6 |
| StartAllowed | BOOL | internal | M7 |
| Blocked | BOOL | internal | M8 |
| Invalid | BOOL | internal | M9 |
| Watchdog | TON | instance | T0 |

Địa chỉ FX3U trong bảng phục vụ exporter và thử logic ứng dụng, chưa là cấu hình slave thực tế. INT chiếm một D, chỉ dùng D0..D6999 và M0..M6999.

## Hợp đồng driver
CmdCode, CmdSeq, Heartbeat là word HR do master ghi. AckSeq, CmdResult là word HR để master đọc. ResetFaultPulse là xung đúng một scan; Running giữ trạng thái. CmdCode=1 Start, 2 Stop, 3 ResetFault; mã khác cho CmdResult=1. Start bị cấm cho CmdResult=2. Seq khởi tạo 0, vì vậy lần đầu phải gửi seq khác 0. Tăng seq được phép wrap INT, miễn khác trước. Heartbeat thay đổi cũng làm mới watchdog.

Driver server phản ánh word HR vào input trước mỗi scan, output được xuất về HR sau scan. Mỗi giao dịch master thực thi tuần tự, dữ liệu ảnh nhất quán. Không có `DrvReq` từ PLC vì PLC làm slave. Về thời gian, cập nhật word được giữ mức cho tới lần ghi tiếp theo, không dùng Done/Error trong ứng dụng. Khi có Done/Error của lớp truyền thông, driver cần giữ hoặc chụp kết quả trong một scan rồi cập nhật ảnh phù hợp. Mất kết nối không tự tăng CmdSeq hay Heartbeat. Cần dùng giao dịch ghi nguyên tử hoặc quy ước ghi CmdCode rồi CmdSeq; ngoài hợp đồng này có thể sinh cặp lệnh sai.

## Logic theo rung
- r1: NewCommand
- r2: NewHeartbeat
- r3: Activity
- r4: Watchdog
- r5: MasterLost
- r6: IsStart
- r7: IsStop
- r8: IsReset
- r9: ValidCode
- r10: StartAllowed
- r11: Blocked
- r12: Invalid
- r13: Running
- r14: Running
- r15: Running
- r16: ResetFaultPulse
- r17: AckSeq
- r18: CmdResult
- r19: CmdResult
- r20: CmdResult
- r21: PrevSeq
- r22: PrevHeartbeat

## An toàn, giả định và giới hạn
Enable FALSE chặn thay đổi nhận từ master. Cold start không lưu giá trị. Scan mô hình 100 ms, watchdog ứng dụng 3000 ms tính từ hoạt động cuối, sai lệch tối đa xấp xỉ một scan. Trạng thái an toàn thực tế cần xử lý ở tầng điều khiển độc lập. Không sử dụng trực tiếp bản minh họa cho máy thật. Mã kết quả ứng dụng tách biệt với exception Modbus 01/02/03 (`f80d0d7132fd`, tr.47-48). Các giới hạn vendor cần kiểm với CPU cụ thể.

## Ánh xạ sang hãng thật
Xem [vendor_comm.md](vendor_comm.md). S7-1200 MB_SERVER cho TCP hoặc MB_COMM_LOAD/MB_SLAVE cho RTU (`2858fe1bb0a9`, tr.997, 1061-1063, 1070-1083); S7-200 SMART MBUS_INIT/MBUS_SLAVE (`e01b21f7169d`, tr.494, 500, 503); FX5 thiết bị MODBUS RTU/TCP (`59d55abddfe3`, tr.540, 550, 920-921). FX3U ADPRW dùng ở master, cấu hình slave cần kiểm. CODESYS chưa có nguồn trong kho.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng exporter. `testcases.json` kiểm mô hình scan.

`python tools/ladder_ir.py export 30_templates/G05_comm/slave_command_handshake/program.ladder.json --out 30_templates/G05_comm/slave_command_handshake`

## Kiểm thử
Kiểm chạy bình thường, lỗi, phục hồi, biên, Enable tắt và bất biến qua ST/IL. Chỉ đạt `software_checked`, chưa import/build IDE hoặc chạy PLC thật.

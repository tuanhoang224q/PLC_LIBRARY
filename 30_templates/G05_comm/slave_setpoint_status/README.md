# slave_setpoint_status - GĐ 6.5 - S38 luồng C - analog_v1 - software_checked

## Dùng cho
Kiểm dải setpoint và mã hóa trạng thái cho SCADA. Sa bàn và bài học Modbus slave/server, SCADA/HMI là master. SP chỉ cập nhật khi Enable và Remote và 0 <= SpRequest <= 1000. Mọi request không chấp nhận bật SpReject, giữ SpApplied cũ.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U minh họa |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Remote | BOOL | input | X001 |
| Running | BOOL | input | X002 |
| Fault | BOOL | input | X003 |
| SpRequest | INT | input | D0 |
| SpApplied | INT | output | D1 |
| StatusWord | INT | output | D2 |
| SpReject | BOOL | output | Y000 |
| InRange | BOOL | internal | M0 |
| Accept | BOOL | internal | M1 |
| RejectRange | BOOL | internal | M2 |
| RejectLocal | BOOL | internal | M3 |

Địa chỉ FX3U trong bảng phục vụ exporter và thử logic ứng dụng, chưa là cấu hình slave thực tế. INT chiếm một D, chỉ dùng D0..D6999 và M0..M6999.

## Hợp đồng driver
Dải setpoint 0..1000 là đơn vị kỹ thuật minh họa, không phải dải mặc định module. StatusWord = Running*1 + Fault*2 + Remote*4 + SpReject*8 khi Enable; khi tắt bằng 0. SpReject hiển thị lý do không nhận giá trị ở scan hiện tại, tự tắt khi hợp lệ hoặc Enable tắt. Không có handshake chống lặp vì áp dụng SP là thao tác gán idempotent.

Driver server phản ánh word HR vào input trước mỗi scan, output được xuất về HR sau scan. Mỗi giao dịch master thực thi tuần tự, dữ liệu ảnh nhất quán. Không có `DrvReq` từ PLC vì PLC làm slave. Về thời gian, cập nhật word được giữ mức cho tới lần ghi tiếp theo, không dùng Done/Error trong ứng dụng. Khi có Done/Error của lớp truyền thông, driver cần giữ hoặc chụp kết quả trong một scan rồi cập nhật ảnh phù hợp. Mất kết nối không tự tăng CmdSeq hay Heartbeat. Cần dùng giao dịch ghi nguyên tử hoặc quy ước ghi CmdCode rồi CmdSeq; ngoài hợp đồng này có thể sinh cặp lệnh sai.

## Logic theo rung
- r1: InRange
- r2: Accept
- r3: RejectRange
- r4: RejectLocal
- r5: SpReject
- r6: SpApplied
- r7: StatusWord
- r8: Trạng thái Running trọng số 1
- r9: Trạng thái Fault trọng số 2
- r10: Trạng thái Remote trọng số 4
- r11: Trạng thái SpReject trọng số 8

## An toàn, giả định và giới hạn
Enable FALSE chặn thay đổi nhận từ master. Cold start không lưu giá trị. Scan mô hình 100 ms, watchdog ứng dụng 3000 ms tính từ hoạt động cuối, sai lệch tối đa xấp xỉ một scan. Trạng thái an toàn thực tế cần xử lý ở tầng điều khiển độc lập. Không sử dụng trực tiếp bản minh họa cho máy thật. Mã kết quả ứng dụng tách biệt với exception Modbus 01/02/03 (`f80d0d7132fd`, tr.47-48). Các giới hạn vendor cần kiểm với CPU cụ thể.

## Ánh xạ sang hãng thật
Xem [vendor_comm.md](vendor_comm.md). S7-1200 MB_SERVER cho TCP hoặc MB_COMM_LOAD/MB_SLAVE cho RTU (`2858fe1bb0a9`, tr.997, 1061-1063, 1070-1083); S7-200 SMART MBUS_INIT/MBUS_SLAVE (`e01b21f7169d`, tr.494, 500, 503); FX5 thiết bị MODBUS RTU/TCP (`59d55abddfe3`, tr.540, 550, 920-921). FX3U ADPRW dùng ở master, cấu hình slave cần kiểm. CODESYS chưa có nguồn trong kho.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng exporter. `testcases.json` kiểm mô hình scan.

`python tools/ladder_ir.py export 30_templates/G05_comm/slave_setpoint_status/program.ladder.json --out 30_templates/G05_comm/slave_setpoint_status`

## Kiểm thử
Kiểm chạy bình thường, lỗi, phục hồi, biên, Enable tắt và bất biến qua ST/IL. Chỉ đạt `software_checked`, chưa import/build IDE hoặc chạy PLC thật.

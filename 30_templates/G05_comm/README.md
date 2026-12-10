# GĐ 6.5 – Mẫu truyền thông Modbus (G05_comm)

Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, schema 1.1, profile `analog_v1`). Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. Mỗi mẫu có test case scan chạy trên mô hình ST và IL.

**Ladder-IR không có lệnh truyền thông.** Mỗi mẫu chỉ mô hình hoá **tầng ứng dụng** quanh một "driver Modbus" trừu tượng. Tầng này gồm lập lịch poll, watchdog, retry, handshake, ghép và kiểm dữ liệu, chẩn đoán lỗi. Tín hiệu từ driver (`DrvDone`, `DrvError`, `DrvBusy`, mã lỗi, dữ liệu đọc) là biến input. Tín hiệu gửi driver (`DrvReq`, chỉ số request, dữ liệu ghi) là output. File viết tay `vendor_comm.md` trong mỗi mẫu cho biết cách nối driver này với lệnh thật: FX3U/FX5 `ADPRW`, FB MODBUS/TCP của FX5, S7-1200 `MB_COMM_LOAD`/`MB_MASTER`/`MB_CLIENT`/`MB_SERVER`/`MB_SLAVE`, S7-200 SMART. File có trích doc_id + trang.

| Mẫu | Chức năng | Driver/hãng | Bất biến chính |
|---|---|---|---|
| [rtu_master_poll_cycle](rtu_master_poll_cycle/README.md) | Poll 3 slot RTU vòng tròn, TON nghỉ 200 ms, DataValid riêng từng slot | Một driver; FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Chỉ một request; Req tắt khi Disable; lỗi không đánh dấu valid |
| [rtu_timeout_retry](rtu_timeout_retry/README.md) | Watchdog 500 ms, tối đa 3 lần thử, chốt CommFault, Ack chỉ có hiệu lực sau một Done tốt | Một driver; FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Timeout ứng dụng và lỗi driver đếm riêng |
| [tcp_client_cyclic](tcp_client_cyclic/README.md) | Client TCP đọc holding register mỗi 500 ms, kết nối/ngắt theo Enable, LinkFault sau 3 lỗi liên tiếp | S7-1200 MB_CLIENT; FX5 ModbusTcp_ClientRead | Không đọc khi Busy/chưa Connected; dữ liệu chỉ chép khi Done |
| [comm_heartbeat](comm_heartbeat/README.md) | Ghi heartbeat INT (0..1000 quay vòng), LinkLost khi heartbeat đối tác không đổi 3 s | S7-1200 MB_CLIENT; FX5 FB ghi/đọc | LinkLost ⇒ SafeStateReq; mẫu không tự dừng máy |
| [slave_command_handshake](slave_command_handshake/README.md) | PLC làm slave: CmdCode/CmdSeq chống thực thi lặp, AckSeq/CmdResult, giám sát mất master | S7-1200 MB_SERVER/MB_SLAVE, FX5 slave, S7-200 SMART MBUS_SLAVE | Stop luôn nhận; Start chặn khi Fault hoặc NOT LocalStopOK |
| [slave_setpoint_status](slave_setpoint_status/README.md) | Kiểm dải setpoint 0..1000 khi Remote, giữ SP cũ khi sai, StatusWord tổng trọng số 1/2/4/8 | như trên | SpApplied chỉ đổi khi hợp lệ; SpReject khi từ chối |
| [meter_dint_word_order](meter_dint_word_order/README.md) | Ghép 2 holding register → DINT có WordSwap, sửa word thấp không dấu, scale kWh, Stale, chặn bộ đếm giảm | FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Chỉ cập nhật trên Done; rollback giữ giá trị cũ |
| [comm_error_diagnostics](comm_error_diagnostics/README.md) | Phân nhóm lỗi đã chuẩn hoá (exception 01–04, timeout, CRC, cấu hình), đếm bão hoà, lỗi liên tiếp, CommAlarm theo ngưỡng | Bảng quy đổi mã lỗi FX5, S7-1200, S7-200 SMART | Bộ đếm ≤ 32767; một cạnh lỗi chỉ đếm một lần |

## Lưu ý riêng của nhóm
- **Hợp đồng driver khác nhau giữa các mẫu**, đọc mục "Hợp đồng driver" trong README của từng mẫu. Hai mẫu RTU (`rtu_*`) giữ `DrvReq` ở mức TRUE suốt giao dịch. `tcp_client_cyclic`, `comm_heartbeat` và `meter_dint_word_order` phát `DrvReq` thành xung một scan. Done/Error giả định kéo dài một scan, giống DONE/ERROR của MB_CLIENT/MB_MASTER (2858fe1bb0a9 tr.1053–1058, 1070–1077). FX3U/FX5 ADPRW báo trạng thái bằng các bit riêng (FX5: 3 bit tại d2, 31932c6bc71b tr.1113–1115). Lớp adapter phải tạo xung Done/Error theo đúng hợp đồng mẫu.
- Mẫu slave không phát request. Holding register được driver phản ánh vào input trước scan và xuất output sau scan. Cặp CmdCode/CmdSeq phải được master ghi trong cùng một giao dịch.
- Watchdog/retry ở tầng ứng dụng phải tính chung với timeout/RETRIES của lệnh thật, tránh nhân số lần thử. Ví dụ MB_MASTER trả 16#80C8 sau RETRIES (2858fe1bb0a9 tr.1076). TON nghỉ giữa request không thay thế khoảng t3.5 của RTU (85a91e278b26 tr.13–14).
- STATUS kiểu WORD 16#8xxx khi đưa vào INT sẽ thành số âm. Phải chuẩn hoá ở lớp driver (xem `comm_error_diagnostics/vendor_comm.md`).
- FX3U ADPRW có từ FX3U/FX3UC Ver.2.40 và không dùng chung cổng với RS/RS2/IVRD… (2276624772d5 tr.726–727). Cách nối module FX3U-485ADP-MB chưa có trong nguồn đã đọc, đánh dấu **cần kiểm**. **CODESYS Modbus chưa có manual trong kho**, nên không nêu tên FB.
- LinkLost/CommFault/SafeStateReq là cờ phần mềm, mất khi cold start. Dừng an toàn khi mất liên lạc phải được xử lý ở logic máy và ở phần cứng. Các mẫu dùng cho học tập/sa bàn.

## Kiểm tra
```
python tools/evaluate_templates.py --group G05_comm
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G05_comm -Expected 8 -ReportPath tracking\template_xml_validation_g05.json
```
Mức kiểm chứng `software_checked` gồm: schema, ngữ nghĩa Ladder-IR, export ổn định, XSD PLCopen, test case trên mô hình ST và IL (168 kiểm tra), kiểm thử đột biến (35/35 bị bắt; bản sao tạm đã xoá). Chưa thử driver thật, chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC hoặc mạng thật. Review: `tracking/s38_review_sample.json`.

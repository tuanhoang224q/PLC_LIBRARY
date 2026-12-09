# Chẩn đoán lỗi truyền thông dùng chung

`comm_error_diagnostics` - GĐ 6.5 - S38 luồng E - `analog_v1` - `software_checked`

## Dùng cho

Thống kê và báo động các kết quả giao dịch Modbus đã được driver chuẩn hóa trên sa bàn học tập. Ladder-IR chỉ xử lý sự kiện ứng dụng, không có lệnh gửi/nhận Modbus. Mẫu không điều khiển thiết bị thật.

## Biến và ánh xạ FX3U

| Biến | Kiểu, vai trò | FX3U ví dụ | Ý nghĩa |
|---|---|---|---|
| Enable, DrvDone, DrvError, ResetPB | BOOL, input | X000, X001, X002, X003 | Cho phép, thành công, lỗi, reset |
| ErrClass, AlarmN | INT, input | D0, D1 | Lớp lỗi chuẩn hóa, số lỗi ngưỡng |
| TotalErrors, ExceptionCount, TimeoutCount | INT, output | D2, D3, D4 | Tổng lỗi, exception 01-04, timeout |
| FrameCount, ConfigCount, UnknownCount | INT, output | D5, D6, D7 | CRC/khung, cấu hình, khác |
| ConsecErr, LastErrClass | INT, output | D8, D9 | Lỗi liên tiếp, lớp lỗi cuối |
| ClampedN | INT, internal | D10 | Ngưỡng sau kẹp 1..10 |
| CommAlarm, ConfigAlarm | BOOL, output | Y004, Y005 | Ngưỡng lỗi liên tiếp, lỗi cấu hình chốt |
| ErrorPrev, DonePrev, ResetPrev | BOOL, internal | M6, M7, M8 | Ảnh scan trước |
| ErrorRise, DoneRise, ResetRise | BOOL, internal | M9, M10, M11 | Xung cạnh lên một scan |
| CountEvent, SuccessEvent | BOOL, internal | M12, M13 | Sự kiện lỗi, thành công được chấp nhận |
| IsException, IsTimeout, IsFrame, IsConfig, IsUnknown | BOOL, internal | M14..M18 | Phân nhóm độc quyền |

Địa chỉ chỉ là ví dụ vùng D0..D10, M6..M18, không trùng và thuộc vùng FX3U được phép. Driver riêng phải map I/O vào biến đầu vào, không dùng các X vật lý nếu tín hiệu xuất phát từ FB.

## Hợp đồng driver

- `DrvDone` và `DrvError` là **xung một scan** ở cuối mỗi giao dịch. Một request tại một thời điểm, không phát đồng thời Done/Error. Nếu đồng thời do lỗi tích hợp, Done ưu tiên, không ghi lỗi trong scan đó.
- `ErrClass` ổn định trong scan `DrvError`. Mã 0 = không lỗi, 1..4 = Modbus exception 01..04, 10 = timeout, 11 = CRC/parity/khung, 20 = cấu hình/tham số, mọi giá trị khác (kể cả 0 kèm DrvError) = không xác định. Đây là mã **ứng dụng chuẩn hóa**, không phải mã nguyên gốc của hãng. Exception tham khảo `f80d0d7132fd`, tr.47-48.
- `Enable=FALSE` bỏ qua mọi sự kiện Done/Error nhưng vẫn lấy mẫu bit nhớ cạnh, tránh replay khi Enable bật. Các số đếm, alarm và LastErrClass giữ nguyên. `ClampedN` vẫn cập nhật.
- ResetPB cạnh lên ưu tiên cuối scan: xóa toàn bộ bộ đếm, LastErrClass, CommAlarm và ConfigAlarm. Giữ ResetPB không xóa lặp lại. Thả ResetPB rồi nhấn mới tạo reset mới.
- Lớp driver phải **ngăn retry** sau lỗi cấu hình (ErrClass=20), chờ sửa cấu hình/xác nhận thích hợp. Mẫu chẩn đoán không cấp lệnh request hoặc tự retry.

## Logic theo rung

Rung 1..6 chụp cạnh ResetPB/DrvError/DrvDone trước khi cập nhật bit nhớ. Rung 7..8 tạo CountEvent/SuccessEvent có Enable và khóa ưu tiên reset; CountEvent cũng yêu cầu `NOT DrvDone`. Rung 9..11 kẹp AlarmN về 1..10. Rung 12..16 phân nhóm độc quyền theo ErrClass. Rung 17..22 tăng bão hòa sáu bộ đếm, chỉ khi giá trị < 32767. Rung 23 tăng bão hòa ConsecErr, rung 24 lưu lớp lỗi cuối, rung 25 xóa ConsecErr khi Done. Rung 26 bật CommAlarm ở ngưỡng, rung 27 xóa khi Done. Rung 28 chốt ConfigAlarm ngay ở lỗi cấu hình. Rung 29..38 reset số đếm và báo động khi có cạnh ResetPB.

`CommAlarm` chốt khi đạt N lỗi liên tiếp, nhả sau một Done hợp lệ hoặc ResetPB. `ConfigAlarm` chốt đến ResetPB, không nhả theo Done. Tất cả bộ đếm INT bão hòa ở 32767. `LastErrClass` giữ lớp lỗi gần nhất, kể cả khi Done, đến reset.

## An toàn, giả định và giới hạn

Chỉ thống kê lỗi được driver trình ra. Timeout do driver phát hiện, không tự tính thời gian, nên timeout/chạy lại được cấu hình ở tầng driver. Đầu vào Done/Error cần được chụp đúng scan. Bắt cạnh dựa vào trạng thái scan trước, vì vậy nếu driver giữ `DrvError=TRUE` nhiều scan thì vẫn chỉ đếm một lần. Cold start các biến internal/output là 0/FALSE. Không lưu qua mất nguồn; warm restart và nhiều task chưa kiểm.

Giới hạn INT bão hòa thay vì wrap. Các mã exception 05 trở lên được xếp Unknown nếu driver gửi nguyên giá trị, do hợp đồng này chỉ phân loại 01..04. Với ConfigAlarm, tầng phát request phải chặn gửi lại, kể cả sau Done cho request khác. Cần rà soát cách reset báo động theo quy trình hệ thống trước khi dùng ngoài sa bàn.

## Ánh xạ sang hãng thật

Xem [vendor_comm.md](vendor_comm.md) để nối FX3U ADPRW, FX5 RTU/ADPRW hoặc TCP FB, Siemens MB_MASTER/MB_CLIENT và các mã đã đọc. Không có manual CODESYS Modbus trong kho, cần kiểm tên FB/chân riêng khi triển khai. Việc export Ladder-IR không tạo chương trình driver truyền thông.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `testcases.json` kiểm thử scan. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh tự động bằng duy nhất lệnh

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/comm_error_diagnostics/program.ladder.json --out 30_templates/G05_comm/comm_error_diagnostics
```

## Kiểm thử

Kiểm ca thành công/Done, exception 01..04, timeout, CRC, lỗi cấu hình chốt, lỗi không xác định, ResetPB cạnh lên, ngưỡng N ở hai biên, Enable FALSE, sự kiện đồng thời và Error kéo dài nhiều scan. Các bất biến kiểm mỗi scan: bộ đếm không âm/không vượt 32767, đếm nhóm không vượt tổng, ConsecErr không vượt tổng và alarm chỉ khi ConsecErr ≥ ClampedN. Mức `software_checked` chỉ xác nhận phần mềm, chưa build bằng IDE hãng.

## Nguồn đã đọc (trang PDF 1-based)

`f80d0d7132fd` tr.47-48; `2276624772d5` tr.726-729; `59d55abddfe3` tr.865-866; `2858fe1bb0a9` tr.1053-1054, 1073-1078; `e01b21f7169d` tr.528; `42ccf0ec3a21` tr.251-253. Quy tắc phân nhóm, bão hòa, latch và ưu tiên là thiết kế ứng dụng nội bộ.

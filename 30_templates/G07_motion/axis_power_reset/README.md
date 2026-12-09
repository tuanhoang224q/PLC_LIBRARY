# axis_power_reset - GĐ 6.7 - S40 luồng A - analog_v1 - software_checked

## Dùng cho

Sa bàn minh họa bật/tắt tầng công suất trục, giám sát phản hồi `AxPowered`, reset lỗi có handshake và cảnh báo tự giữ. Mẫu tầng ứng dụng trên trục trừu tượng. `Ready = AxPowered AND NOT AxError` là trạng thái phản hồi, có thể vẫn TRUE trong scan mất lệnh power trước khi adapter cập nhật.

## Biến và ánh xạ FX3U

Ánh xạ tất cả biến nằm trong `program.ladder.json` tại `bindings.mitsubishi_fx3u`. `Enable`, `StopOK`, `PowerReq`, `ResetReq`, `Ack`, `AxStandstill`, `AxBusy`, `AxDone`, `AxAborted`, `AxError`, `AxPowered`, `AxHomed`, `LimitPosOK`, `LimitNegOK`, ba `Ax*ExecIn` là BOOL input X. `AxErrorId` là INT D, `AxActPos` là DINT gồm hai D. `AxEnable`, `AxResetExec`, `Ready`, `Alarm`, `PowerTimeout` là BOOL output Y; `ResetFailCount` là INT D. `PowerArmed`, `ResetActive`, `ResetGap`, cạnh yêu cầu và cờ nội bộ dùng M; hai TON dùng T. Những output chuyển động còn lại được khai báo để thống nhất tên adapter, luôn FALSE. Không gán X/Y minh họa cho chân công suất hoặc phát xung thực tế.

## Giao diện trục trừu tượng và hợp đồng handshake

Adapter cập nhật input đầu scan, ứng dụng cập nhật output cuối scan. `AxEnable` giữ mức, tương ứng ý nghĩa `MC_Power.Enable`. `AxResetExec` giữ TRUE sau cạnh `ResetReq` đến khi adapter trả `AxDone` hoặc `AxAborted`, hoặc watchdog 2 s. `AxError` báo lỗi trục, có thể vẫn TRUE trong lúc reset; khi `AxDone` đồng thời còn `AxError`, ứng dụng tính reset thất bại. Adapter phải giữ Done/Error/Aborted đến khi Execute hạ, sau đó xóa và chỉ nhận cạnh Execute mới khi đã qua ít nhất một scan FALSE. `AxDone` dùng chung trong mô phỏng này vì chỉ một lệnh reset được phát bởi mẫu. Adapter phải phân phối đúng phản hồi theo lệnh, không dùng Done tồn của FB khác. `AxErrorId` cần adapter quy đổi mã theo hãng.

## Logic theo rung

`PowerArmed` chỉ SET ở cạnh lên `PowerReq` khi `Enable`, `StopOK` khỏe và không lỗi. Mất điều kiện RST tức thời, vì vậy khi phục hồi phải nhả rồi yêu cầu lại. `PowerWatch` 3 s chạy khi đã yêu cầu nhưng chưa `AxPowered`; hết giờ chốt `PowerTimeout` và `Alarm`, ngắt `AxEnable`. `ResetStart` chỉ phát lúc trục đứng yên, không busy và không có ba lệnh chuyển động bên ngoài. `ResetActive` chốt trong giao dịch, hạ sau completion, reset failure tăng `ResetFailCount` (bão hòa 32767). `ResetGap` chắn lệnh tiếp theo. `Ack` xóa alarm chỉ khi trục hết lỗi, đứng yên và `PowerReq` đã nhả. Các rung output chuyển động buộc FALSE.

## An toàn, giả định và giới hạn

Stop ưu tiên, `Enable` hoặc `StopOK` FALSE lập tức hạ power/reset. `AxError` chặn power và chốt alarm. Reset chỉ khi đứng yên, không Busy, không chuyển động. Không có tự cấp công suất lại sau khi phục hồi StopOK hoặc fault. Watchdog giả định scan 100 ms; `AxPowered` và `AxError` phải phản ánh status mới. Mẫu chưa quản lý homing/di chuyển. Dừng khẩn cấp, STO và công tắc hành trình cứng nằm ở mạch độc lập ngoài phạm vi sa bàn.

## Ánh xạ sang hãng thật

Xem `vendor_motion.md` để đối chiếu PLCopen/CODESYS, FX3U/FX5, Siemens S7-1200, Veichi VC/VC5, và giới hạn nguồn Inovance. Việc chuyển sang FB thật cần thay adapter, đơn vị native và cấu hình từng trục.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn, `testcases.json` là kịch bản thử. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh bằng `python tools/ladder_ir.py export 30_templates/G07_motion/axis_power_reset/program.ladder.json --out 30_templates/G07_motion/axis_power_reset`.

## Kiểm thử

Đã VALID, `evaluate_templates` PASS (9 ca, 8 invariant, tổng 55 checks của hai mẫu), XSD PLCopen TC6 2.01 PASS 1/1. Automut vòng 2 bắt 3/10, còn 7 đột biến tương đương do rung chặn trước coil. Test bao gồm power bình thường, timeout, StopOK mất/khôi phục, lỗi trục, reset kết thúc, aborted, timeout và cấm reset khi trục chưa đứng yên hoặc có lệnh chạy. `software_checked` chỉ là kiểm chứng mô hình ST/IL và cấu trúc XML, chưa build IDE/PLC thật.

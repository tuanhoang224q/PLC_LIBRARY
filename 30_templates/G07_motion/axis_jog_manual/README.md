# axis_jog_manual - GĐ 6.7 - S40 luồng A - analog_v1 - software_checked

## Dùng cho

Điều khiển jog tay trục sa bàn theo nút giữ thuận/nghịch trong `Manual`, có khóa chéo, giới hạn hành trình và chọn tốc độ chậm/nhanh. Thả nút hạ jog ngay trong cùng scan.

## Biến và ánh xạ FX3U

Danh sách từng biến, type và địa chỉ minh họa được khai báo tại `bindings.mitsubishi_fx3u` của `program.ladder.json`. Input BOOL X gồm `Enable`, `StopOK`, `Manual`, `JogFwdBtn`, `JogRevBtn`, `FastSelect`, `Ack`, `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxAborted`, `LimitPosOK`, `LimitNegOK`. `AxActPos`, `JogSlow`, `JogFast`, `SoftMin`, `SoftMax` là DINT, mỗi biến chiếm hai D liên tiếp. `AxErrorId` là INT D. `AxJogFwd`, `AxJogRev`, `Alarm` là BOOL Y; `AxVelocity` là DINT D. `FwdArmed`, `RevArmed`, `PrevFwd`, `PrevRev`, `JogAllowed` dùng M. `FwdWatch`, `RevWatch` là TON T. Các output `Ax*Exec` và target/distance còn lại được khai báo thống nhất và không dùng để ra chuyển động.

## Giao diện trục trừu tượng và hợp đồng handshake

`AxJogFwd`/`AxJogRev` là **mức giữ nút**, adapter chuyển thành lệnh jog có kiểm soát gia/giảm tốc; không tự hiểu là cạnh `MC_MoveVelocity.Execute`. `AxVelocity` là DINT dương, đơn vị 0.01 mm/s; bằng 0 khi không jog. Adapter phản ánh `AxPowered`, `AxHomed`, `AxActPos`, `AxError`, trạng thái limit đầu scan. Các output Exec khác giữ FALSE. Nếu adapter hỗ trợ lệnh PLCopen Execute, phải giữ tới Done/Error/Aborted rồi hạ một scan, Done/Error/Aborted giữ trong khi Execute TRUE; mẫu này không khởi phát lệnh Execute đó. S7-1200 có `MC_MoveJog` với JogForward/JogBackward dạng mức.

## Logic theo rung

`JogAllowed` cần Manual, Enable, StopOK, powered, không fault/alarm và SoftMin ≤ SoftMax. `FwdArmed`/`RevArmed` chỉ SET ở cạnh lên nút được nhấn riêng lẻ, reset khi nhả, hai nút cùng giữ, mất liên động, chạm limit hoặc vị trí đã đạt biên mềm khi homed. Nếu chưa homed, soft limit vị trí không được xem là tọa độ tin cậy, vẫn chặn theo limit cứng trừu tượng. Hai TON 60 s giám sát jog liên tục, chốt `Alarm` và hạ cả hai output cùng scan. `FastSelect` chọn `JogFast` hoặc `JogSlow`, LIMIT kẹp [1, 2000] rồi đưa 0 khi ngừng jog.

## An toàn, giả định và giới hạn

StopOK/Enable/Manual/Powered mất hoặc AxError → hạ jog. Khi đã homed, chiều dương bị chặn tại `AxActPos >= SoftMax`, chiều âm tại `AxActPos <= SoftMin`; `LimitPosOK`/`LimitNegOK` TRUE nghĩa là **chưa chạm**. Không tự jog lại khi điều kiện phục hồi nếu nút vẫn giữ, phải nhả rồi nhấn. Cần `Ack` khi hết lỗi và đã nhả nút để xóa alarm. Tốc độ hợp lệ giới hạn 0.01–20 mm/s trong ví dụ, phải chỉnh theo sa bàn. Việc giảm tốc, dừng chuyển động và bảo đảm giới hạn giữa hai scan thuộc adapter và truyền động; không dùng sa bàn cho bảo vệ thiết bị thật. STO/E-Stop/hành trình cứng là phần cứng độc lập.

## Ánh xạ sang hãng thật

Xem `vendor_motion.md` về các FB/lệnh riêng hãng. PLCopen Part 1 không định nghĩa `MC_Jog` chung trong các trang đã trích; CODESYS và S7-1200 có cách tổ chức jog khác nhau. Cần chuyển mức giữ nút vào adapter theo đúng phiên bản thư viện.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `testcases.json` mô tả scan test. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh bằng `python tools/ladder_ir.py export 30_templates/G07_motion/axis_jog_manual/program.ladder.json --out 30_templates/G07_motion/axis_jog_manual`.

## Kiểm thử

Đã VALID, `evaluate_templates` PASS (10 ca, 10 invariant, tổng 55 checks của hai mẫu), XSD PLCopen TC6 2.01 PASS 1/1. Automut vòng 2 bắt 4/8, còn 4 đột biến tương đương do rung chặn trước coil. Các test thử jog, nút đồng thời, Stop, lỗi, timeout, limit cứng, biên mềm, biến đổi giới hạn giữa lúc jog và vận tốc kẹp. Mức `software_checked`, chưa build trong IDE hãng hoặc kiểm chứng trên phần cứng.

# tcp_client_cyclic - GĐ 6.5 - S38 luồng B - analog_v1 - software_checked

## Dùng cho
Mô phỏng client đọc chu kỳ 500 ms một khối holding register Modbus TCP. `DrvData` là một word đại diện trong khối đã đọc và `AppData` chỉ nhận giá trị khi `DrvDone` có cạnh lên. Số word thực và địa chỉ được cấu hình ở driver, không có lệnh TCP trong Ladder-IR.

## Biến và ánh xạ FX3U
`Enable`/`Connected`/`DrvBusy`/`DrvDone`/`DrvError` là BOOL input X. `ConnReq`, `DisconnectReq`, `DrvReq`, `LinkFault` là BOOL output Y. `DrvData`, `DrvErrCode` là INT input ở D, `AppData`, `LastError` INT output ở D, `ErrorStreak` INT internal ở D. `CycleTimer` ánh xạ T0, các bit cạnh và reset ánh xạ M. Địa chỉ chi tiết lấy từ `bindings.mitsubishi_fx3u` trong JSON, chỉ dùng D0–D6999 và M0–M6999. Chân X/Y/D chỉ biểu diễn ảnh dữ liệu driver, không phải dây vật lý.

## Hợp đồng driver
`ConnReq=TRUE` yêu cầu kết nối, `DisconnectReq=TRUE` yêu cầu ngắt; ưu tiên ngắt khi `Enable=FALSE`. Driver phản hồi `Connected` theo trạng thái thực. `DrvReq` là **xung một scan**, driver chụp lệnh chỉ khi chưa Busy, thực hiện một transaction tại một thời điểm. `DrvBusy` TRUE trong quá trình xử lý. `DrvDone` hoặc `DrvError` TRUE đúng **một scan** khi hoàn tất và loại trừ lẫn nhau. Mã lỗi `DrvErrCode` chỉ đáng tin ở scan `DrvError`. `DrvData` hợp lệ tại scan `DrvDone`; driver phải giữ snapshot nguyên vẹn trong scan đó. Hệ thống ngoài IR phải bảo đảm phản hồi không bị mất giữa chu kỳ task. Timeout của tầng truyền thông được driver quy thành `DrvError`.

## Logic theo rung
R1–R2 giữ yêu cầu kết nối hoặc ngắt theo Enable. R3–R5 tạo chu kỳ TON 500 ms, một scan nhả timer và xung đọc khi Connected và không Busy. R6–R9 bắt cạnh Done/Error bằng bộ nhớ scan trước. R10 chỉ chép dữ liệu khi Done. R11–R14 đếm lỗi liên tiếp tới 3, ghi mã lỗi, xóa bộ đếm khi Done hoặc Enable tắt. R15 xuất `LinkFault` khi đạt 3 lỗi.

## An toàn, giả định và giới hạn
`ErrorStreak` luôn từ 0 đến 3, không phát `DrvReq` cùng `DisconnectReq`. `LinkFault` chỉ là tín hiệu giám sát. Driver chịu trách nhiệm timeout kết nối, retry, dữ liệu khối nhiều word, mã lỗi và chống yêu cầu trùng; ứng dụng chỉ giữ một word minh họa. Nếu `DrvBusy` trùng đúng xung TON, chu kỳ đó bị bỏ và thử lại ở chu kỳ sau. Không điều khiển máy thật. Các biến INT nhận word 16-bit theo cách diễn giải signed trong bài tập. Scan mô hình 100 ms, cold start không lưu.

## Ánh xạ sang hãng thật
Xem [vendor_comm.md](vendor_comm.md). S7-1200 có `MB_CLIENT` với REQ, DISCONNECT, DONE, BUSY, ERROR, STATUS và buffer. FX5 có FB `M+FX5UCPU-EN_ModbusTcp_ClientRead`; cần adapter tái tạo hợp đồng xung. FX3U ADPRW là hướng RTU qua adapter nối tiếp, không tương đương client TCP. CODESYS Modbus chưa có nguồn trong kho.

## File và sinh lại
Nguồn chuẩn `program.ladder.json` và `testcases.json`. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh bằng `python tools/ladder_ir.py export 30_templates/G05_comm/tcp_client_cyclic/program.ladder.json --out 30_templates/G05_comm/tcp_client_cyclic`.

## Kiểm thử
`python tools/ladder_ir.py validate ...`; `python tools/evaluate_templates.py --group G05_comm --only tcp_client_cyclic --no-report`; XSD qua `tools/evaluate_ladder_xml.ps1`. Test phủ kết nối, dữ liệu trên Done, lỗi liên tiếp/bão hòa, phục hồi, Busy, Enable tắt, xung lỗi giữ mức và các bất biến. Mức xác minh software_checked, cần build IDE và kiểm tra driver trên thiết bị mục tiêu trước tích hợp.

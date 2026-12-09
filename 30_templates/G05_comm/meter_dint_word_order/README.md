# meter_dint_word_order - GĐ 6.5 - S38 luồng D - analog_v1 - software_checked

## Dùng cho

Mẫu sa bàn đọc hai holding register liên tiếp của đồng hồ điện bằng Modbus RTU FC03 qua driver giả lập, ghép thành bộ đếm DINT 32 bit có dấu, lựa chọn thứ tự word và quy đổi `EnergyKWh = EnergyCount * 0.01`. Hệ số 0.01 kWh/count chỉ là giả định ví dụ, phải kiểm tra tài liệu đúng model đồng hồ trước khi áp dụng. Thanh ghi và địa chỉ station cũng cần lấy từ manual thiết bị.

## Biến và ánh xạ FX3U

| Biến | Kiểu/vai trò | FX3U minh họa | Ý nghĩa |
|---|---|---|---|
| Enable, WordSwap | BOOL input | X000, X001 | Cho phép xử lý, đảo thứ tự word |
| DrvDone, DrvError, DrvBusy | BOOL input | X002–X004 | Kết quả và trạng thái driver |
| RegHi, RegLo, DrvErrCode | INT input | D0–D2 | Word thứ nhất/thứ hai và lỗi driver |
| DrvReq | BOOL output | Y000 | Xung yêu cầu đọc 2 holding register |
| Stale, CommFault, CounterRollback, Valid | BOOL output | Y001–Y004 | Cờ dữ liệu cũ, lỗi truyền thông, giảm bộ đếm, đã có mẫu hợp lệ |
| DonePulse, DonePrev, ReqPrev, Accept | BOOL internal | M1–M4 | Chụp cạnh, chặn phát liên tiếp, cho phép cập nhật |
| HiWord, LoWord | INT internal | D3, D4 | Word có trọng số cao/thấp sau WordSwap |
| Hi32, Lo32, UnsignedLo, HiShift, Candidate | DINT internal | D6, D8, D10, D12, D14 | Trung gian ghép word |
| EnergyCount | DINT output | D16–D17 | Bộ đếm được chấp nhận gần nhất |
| CountReal, EnergyKWh | REAL | D18–D19, D20–D21 | Bộ đếm chuyển REAL, kWh đầu ra |
| StaleTimer | TON instance | T0 | Bộ đo 2000 ms từ Done gần nhất |

Địa chỉ `Y` cho cờ và Req chỉ là ánh xạ thử nghiệm, không yêu cầu I/O phần cứng. Các cặp DINT/REAL chiếm hai thanh ghi, giữ trọn trong D0–D6999. Các biến được khởi tạo cold-start; không mô phỏng dữ liệu lưu qua mất điện.

## Hợp đồng driver

`DrvReq` phát xung **một scan** khi `Enable` TRUE và `DrvBusy/DrvDone/DrvError` FALSE. Driver chỉ khởi động giao dịch ở cạnh lên Req, nhận yêu cầu **FC03, số lượng 2, cùng một địa chỉ bắt đầu đã cấu hình bên ngoài**; chỉ một request đang chạy. Driver báo `DrvBusy` trong lúc truyền và trả một xung `DrvDone` hoặc `DrvError` **đúng một scan**, hai cờ không đồng thời. `RegHi` là word ở địa chỉ thấp hơn, `RegLo` là word tiếp theo. Driver chỉ cập nhật hai biến này đồng thời, giữ ổn định ở scan `DrvDone`. Nếu lỗi, giữ dữ liệu cũ; `DrvErrCode` là mã driver trừu tượng và được đọc ở tầng tích hợp. Driver chịu trách nhiệm timeout, retry, CRC, giải mã big-endian trong từng thanh ghi, địa chỉ và kết thúc giao dịch. Khi mất `Enable`, tầng ứng dụng không phát lệnh mới; driver quản lý giao dịch đang chạy.

Driver phải đưa `DrvDone` xuống FALSE ít nhất một scan giữa hai hoàn tất; tương tự với `DrvError`. `DrvReq` không phát khi `DrvBusy`/`DrvDone`/`DrvError` đang TRUE. Nếu driver để Busy FALSE trước khi bắt đầu xử lý Req, ứng dụng có thể phát lại sau một scan trống: driver phải nhận cạnh lên khi sẵn sàng, hoặc giữ Busy phù hợp. Để tránh dồn request, tầng tích hợp phải điều tiết chu kỳ poll hay giữ Busy cho tới khi muốn đọc tiếp. Không có cấu hình tốc độ poll trong IR.

## Logic theo rung

Rung đầu phát Req khi đường truyền rảnh rồi lưu `ReqPrev`, tạo `DonePulse = Enable AND DrvDone AND NOT DonePrev AND NOT DrvError` trước khi lưu `DonePrev`. `CommFault` được set khi `DrvError`, reset khi hoàn tất thành công. TON 2 s chạy khi `Enable AND NOT DonePulse`; `Stale` TRUE khi chưa có mẫu hợp lệ, Enable tắt hoặc timer đạt 2 s.

Trên mỗi `DonePulse`, lựa chọn `HiWord = RegHi`, `LoWord = RegLo` nếu `WordSwap=FALSE`; đảo lại nếu TRUE. Chuyển `INT_TO_DINT`, tính `HiShift = Hi32 * 65536`, `UnsignedLo = Lo32 + 65536` khi `LoWord < 0`, rồi `Candidate = HiShift + UnsignedLo`. Số nguyên DINT tuân theo phép wrap 32 bit hai's complement, vì vậy high word âm và cực trị DINT vẫn tạo đúng bit pattern. Không xử lý ở mức bit của word.

Ứng dụng chấp nhận giá trị đầu tiên, kể cả số âm để kiểm tra bit pattern; các lần sau chỉ chấp nhận `Candidate >= EnergyCount`. Khi giảm, bật cờ giữ `CounterRollback` và giữ `EnergyCount`/`EnergyKWh` cũ. Khi có lần đọc được chấp nhận tiếp theo, xóa cờ. `Valid` bật sau lần đọc đầu thành công được chấp nhận. Chỉ `Accept` mới cập nhật kWh bằng `DINT_TO_REAL` và `MUL 0.01`.

## An toàn, giả định và giới hạn

Ứng dụng giả định bộ đếm **DINT có dấu, tăng đơn điệu và không reset/wrap**; đầu vào âm là hợp lệ về mặt bit nhưng cần kiểm tra ý nghĩa trên đồng hồ thực. Một lần đọc thấp hơn có thể là reset, chuyển đổi thang đo hoặc rollover của bộ đếm. Ứng dụng cố ý giữ giá trị cũ và yêu cầu người vận hành/logic cấp trên xử lý, không tự động điều chỉnh offset. Khi đổi `WordSwap` giữa các lần đọc, có thể phát hiện rollback. Việc tính 32 bit của một mẫu tương ứng cùng giao dịch là trách nhiệm driver; không đọc hai register bằng hai yêu cầu độc lập. Khả năng snapshot nhất quán bên trong đồng hồ phải kiểm theo model. `Stale` phản ánh thời gian kể từ `Done`, kể cả khi Done chứa rollback; vì vậy cần xem thêm `CounterRollback` và `CommFault`. `Enable=FALSE` không làm mất giá trị cuối, `Stale=TRUE`.

REAL float32 có độ phân giải hữu hạn gần DINT cực trị; kWh lớn có sai số làm tròn. Không phát lệnh điều khiển thiết bị thực.

## Ánh xạ sang hãng thật

Chi tiết trong [vendor_comm.md](vendor_comm.md). FX3U qua FX3U-485ADP-MB/ADPRW cần đối chiếu CPU, module và chân trạng thái. FX5 có ADPRW. S7-1200 dùng `MB_COMM_LOAD` và `MB_MASTER`. CODESYS chưa có nguồn trong kho về FB Modbus, cần kiểm tên thư viện và API trên dự án cụ thể.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn, `testcases.json` là bộ thử scan. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh bằng:

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/meter_dint_word_order/program.ladder.json --out 30_templates/G05_comm/meter_dint_word_order
```

## Kiểm thử

Mô phỏng scan 100 ms. Kiểm tra word âm -1/0xFFFF, -32768/0x8000, high âm, DINT MIN/MAX, đảo WordSwap, không cập nhật khi thiếu Done, bỏ qua rollback, thông báo lỗi/timeout, phục hồi, Enable tắt và bắt cạnh Done. Các bất biến kiểm soát Req không phát khi Busy/Done/Error và cờ rollback chỉ khi có dữ liệu hợp lệ. Mức xác nhận `software_checked` dành cho mô phỏng IR và kiểm tra XML, chưa import/build IDE hoặc đo trên PLC.

## Nguồn đã đọc (trang PDF 1-based)

- `f80d0d7132fd`, tr.5–7, 11, 15–16: mô hình register 16 bit, big-endian theo byte, địa chỉ PDU, FC03. Thứ tự hai **word** của DINT không do giao thức quy định.
- `33e7897fdc8f`, tr.28–29: mẫu ladder FX5 đồng hồ điện dùng ADPRW, vùng đệm đọc và cờ hoàn tất, ví dụ phép ghép word; hình scan cần đối chiếu trực tiếp khi tích hợp.
- `31932c6bc71b`, tr.1113–1115: FX5 ADPRW sáu/tám toán hạng, các vùng d2 và giới hạn.
- `2858fe1bb0a9`, tr.1070–1077: cấu hình `MB_COMM_LOAD`, `MB_MASTER`, `DONE/ERROR` một scan, các tham số RTU.
- `42ccf0ec3a21`, tr.251–253, 273–279, 338–339: MOV/DMOV, DINT toán học, chuyển kiểu.


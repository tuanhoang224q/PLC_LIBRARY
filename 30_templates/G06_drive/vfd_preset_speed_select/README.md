# vfd_preset_speed_select - GĐ 6.6 - S39 luồng D - analog_v1 - software_checked

## Dùng cho

Mẫu ứng dụng sa bàn chọn một trong bốn tốc độ đặt trước cho biến tần băng tải/bơm/quạt. `Sel` là INT 1..4. Khi đổi `Sel` hợp lệ trong lúc chạy, `FreqRef` được cập nhật ngay nhưng luôn kẹp trong `[FreqMin, FreqMax]`. `Sel` ngoài dải đặt `SelFault` và giữ preset đã chọn trước đó. Không mô phỏng thời gian tăng/giảm tốc vật lý của VFD.

## Biến và ánh xạ FX3U

Tất cả địa chỉ chỉ là bộ nhớ ví dụ của ứng dụng, không phải chân biến tần thật.

| Biến | Kiểu, hướng | FX3U | Nghĩa |
|---|---|---|---|
| Enable | BOOL input | X000 | Cho phép logic |
| StopOK | BOOL input | X001 | TRUE khi mạch dừng thường khoẻ |
| OverloadOK | BOOL input | X002 | TRUE khi bảo vệ quá tải khoẻ |
| RunRequest | BOOL input | X003 | Yêu cầu chạy mức |
| ResetReq | BOOL input | X004 | Yêu cầu reset lỗi mức |
| DrvRunning | BOOL input | X005 | Phản hồi VFD đang chạy, chỉ giám sát |
| DrvFault | BOOL input | X006 | Phản hồi lỗi VFD |
| CommOK | BOOL input | X007 | Trạng thái truyền thông hợp lệ |
| DrvRun | BOOL output | Y000 | Lệnh chạy mức |
| DrvRev | BOOL output | Y001 | Lệnh nghịch, luôn FALSE ở mẫu một chiều |
| FaultReset | BOOL output | Y002 | Yêu cầu reset mức, driver tạo cạnh |
| SelFault | BOOL output | Y003 | `Sel` ngoài 1..4 |
| ConfigFault | BOOL output | Y004 | Giới hạn cấu hình vô hiệu |
| SelValid | BOOL internal | M0 | Chọn hợp lệ |
| BoundsOK | BOOL internal | M1 | Dải cấu hình hợp lệ |
| Safe | BOOL internal | M2 | Điều kiện chạy phần mềm |
| Armed | BOOL internal | M3 | Đã thấy RunRequest FALSE khi an toàn |
| Sel | INT input | D0 | 1..4 |
| FreqMin | REAL input | D2–D3 | Hz, biên dưới |
| FreqMax | REAL input | D4–D5 | Hz, biên trên |
| Preset1 | REAL input | D6–D7 | Hz |
| Preset2 | REAL input | D8–D9 | Hz |
| Preset3 | REAL input | D10–D11 | Hz |
| Preset4 | REAL input | D12–D13 | Hz |
| FreqOut | INT input | D14 | Phản hồi tần số 0.01 Hz, chỉ giám sát |
| FreqRef | INT output | D15 | Lệnh tần số 0.01 Hz |
| SelectedHz | REAL internal | D16–D17 | Preset chốt sau Sel hợp lệ |
| ClampedHz | REAL internal | D18–D19 | Preset kẹp trong dải |
| HundredHz | REAL internal | D20–D21 | Giá trị trung gian Hz × 100 |

`Preset1..4`, `FreqMin`, `FreqMax` là tham số REAL do HMI/recipe giả lập nạp **trước scan**. Không mặc định giá trị như tần số định mức động cơ. Miền cấu hình hợp lệ `0 ≤ FreqMin ≤ FreqMax ≤ 300 Hz`. `FreqRef` luôn 0..30000. Hợp đồng REAL→INT **cắt phần lẻ về 0**, ví dụ 20.125 Hz → 2012 đơn vị 0.01 Hz. Độ chính xác thực tế của REAL là float32. Không chấp nhận NaN/Inf theo profile. FX3U REAL chiếm hai thanh ghi D liên tiếp, còn INT chiếm một D.

## Giao diện biến tần trừu tượng

Driver nhận `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` mỗi scan sau khi ứng dụng xử lý, rồi cập nhật `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` thành ảnh nhất quán **đầu scan kế tiếp**. Đây là **giá trị mức**, không có Req/Done/Error cho lệnh giao tiếp ở Ladder-IR. Adapter hãng tự lập lịch ghi lệnh, chống lặp, kiểm phản hồi, báo timeout và giữ `CommOK` FALSE tới khi status hợp lệ trở lại. Có thể polling định kỳ, nhưng đầu vào ứng dụng được cập nhật ảnh mỗi scan (giữ giá trị gần nhất giữa hai chu kỳ poll). `FaultReset` là mức yêu cầu, adapter tạo **một cạnh/xung reset** mỗi lần ResetReq chuyển FALSE→TRUE, không gửi reset lặp vô hạn khi giữ nút. Không có xác nhận ghi setpoint ở tầng ứng dụng: `FreqRef` là giá trị yêu cầu, `FreqOut` mới là phản hồi.

## Logic theo rung

R1–R5 kiểm `Sel`, `FreqMin/FreqMax` và điều kiện an toàn. R6–R7 SET `Armed` khi `RunRequest=FALSE` và các điều kiện an toàn đang khoẻ, sau đó RESET `Armed` khi bất kỳ điều kiện nào không khoẻ; reset thắng. R8–R11 chốt `Preset1..4` vào `SelectedHz` theo `Sel` hợp lệ, một rung cho một lựa chọn. R12–R14 kẹp REAL đã chọn vào `[FreqMin, FreqMax]`. R15 nhân 100, R16 cắt REAL sang INT. R17 ép `FreqRef=0` khi cấu hình giới hạn vô hiệu. R18 cấp `DrvRun` khi Safe, Armed và RunRequest cùng TRUE. R19 giữ `DrvRev=FALSE`. R20 cấp `FaultReset` khi ResetReq, RunRequest FALSE, CommOK, Enable và StopOK đều TRUE. Thứ tự rung đảm bảo Stop luôn ưu tiên trong cùng scan.

## An toàn, giả định và giới hạn

`StopOK` và `OverloadOK` TRUE khi khoẻ. `DrvFault=TRUE`, `CommOK=FALSE`, `StopOK=FALSE`, `OverloadOK=FALSE`, `Enable=FALSE` hoặc giới hạn sai sẽ hạ `DrvRun` trong scan hiện tại. Muốn chạy lại sau một lần mất điều kiện, phải nhả `RunRequest` ít nhất một scan khi Safe TRUE rồi yêu cầu lại. Mất truyền thông không tự chạy lại khi phục hồi. `Sel` sai chỉ giữ preset đã chốt và báo lỗi lựa chọn, không tự dừng. Khi giới hạn thay đổi, preset lưu trước đó cũng phải bị kẹp lại. Với giới hạn sai, FreqRef về 0 và ngắt Run. Khi chuyển `Sel` mà `RunRequest` đang TRUE, tốc độ mới áp dụng trực tiếp qua adapter để VFD tự thực hiện ramp theo cấu hình của nó.

Mẫu chạy **một chiều thuận**, nên không có nhánh đảo chiều. Nếu mở rộng chạy nghịch, phải hạ DrvRun, xác minh FreqOut gần 0 hoặc chờ TON trước khi phát DrvRev, rồi bắt buộc arm lại. `DrvRunning` và `FreqOut` là dữ liệu giám sát, không dùng làm liên động vì mẫu không có đảo chiều. `FaultReset` chỉ có khi `RunRequest=FALSE`; khi DrvFault vẫn TRUE có thể gửi reset để xóa lỗi đã xử lý. E-Stop/STO là phần cứng độc lập, ngoài mô hình. Cold start nonretentive, một task quét 100 ms lý tưởng. Việc đảm bảo reset và ngừng chạy trên drive vật lý đòi hỏi kiểm tra adapter, cấu hình VFD và mạch điện.

## Ánh xạ sang hãng thật

Xem `vendor_drive.md` cho Mitsubishi FR (FX3U/FX5 IVDR, HED/HEE), Siemens S7-1200 `USS_Drive_Control` và S7-200 SMART `USS_CTRL`, Veichi VC `MODRW`, và Inovance Easy320/MD800. Địa chỉ thanh ghi và bit điều khiển VFD Veichi/Inovance, cũng như cấu hình G120 cụ thể, **cần manual biến tần – chưa có trong kho**. Chưa có bằng chứng xác nhận RH/RM/RL cho model FR cụ thể, nên chỉ nêu như phương án cần kiểm chứng.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn; `testcases.json`, `README.md`, `vendor_drive.md` viết tay. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh từ lệnh sau.

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_preset_speed_select/program.ladder.json --out 30_templates/G06_drive/vfd_preset_speed_select
```

## Kiểm thử

`testcases.json` gồm 4 chuỗi, bao phủ chọn 1..4, Sel=0/5, đổi tốc độ khi chạy, biên 0/300 Hz, dải min/max thay đổi và sai, dừng, lỗi VFD, truyền thông, Enable/Overload, reset và yêu cầu chạy lại sau phục hồi. Invariants kiểm `DrvRun` khi lỗi/dừng và giới hạn `FreqRef`, reset khi không có RunRequest. Mức `software_checked` là kiểm tra schema, mô hình ST/IL, XSD và đột biến; chưa chạy PLC thật/IDE.

Nguồn đã tự mở đọc (số trang PDF 1-based): `42ccf0ec3a21` tr.689–691; `59d55abddfe3` tr.343, 352–353; `2858fe1bb0a9` tr.923–924; `e01b21f7169d` tr.580–581; `8d9225e42bea` tr.200–201; `40ed6fcc29a3` tr.39. Quy tắc clamp, arm và chống tự khởi động là thiết kế ứng dụng.

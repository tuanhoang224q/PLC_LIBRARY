# recipe_edit_validate – Đọc, sửa và kiểm tra công thức

## Chức năng

Mẫu quản lý ba recipe cho sa bàn. HMI chọn `RecipeNo` (1–3), đọc công thức bằng cạnh lên `ReadReq`, sửa ba giá trị `Edit_Temp`, `Edit_MixTime`, `Edit_Speed` và yêu cầu lưu bằng cạnh lên `SaveReq`. Chương trình chỉ ghi đủ cả ba tham số khi `EditEnable = TRUE`, `MachineRunning = FALSE`, số công thức hợp lệ và tất cả giá trị nằm trong giới hạn. Lỗi trả về qua `SaveReject` và `ErrorCode`; lưu thành công phát `SaveDone` một scan và cập nhật `SavedNo`.

Ba tham số dùng kiểu `INT` nhiệt độ theo **0,1 °C**, `DINT` thời gian trộn theo **giây** và `INT` tốc độ theo **0,01 Hz**. `EditEnable` là quyền đã được HMI xác minh bằng khóa/mật khẩu; mẫu không tự quản lý mật khẩu.

## Bảng I/O và ánh xạ Mitsubishi FX3U

Địa chỉ ví dụ dùng cho mô hình học tập, cần nối HMI và các tín hiệu tầng máy vào các thiết bị hoặc tag phù hợp trước khi chạy thực tế. Danh sách đầy đủ nằm trong `bindings.mitsubishi_fx3u` của `program.ladder.json`.

| Biến | Kiểu, vai trò | FX3U | Ý nghĩa |
|---|---|---|---|
| `RecipeNo` | INT input | D0 | Chỉ số HMI, hợp lệ 1–3 |
| `SaveReq` | BOOL input | X000 | Yêu cầu ghi, xử lý cạnh lên |
| `ReadReq` | BOOL input | X001 | Yêu cầu đọc, xử lý cạnh lên |
| `EditEnable` | BOOL input | X002 | Quyền sửa do HMI cấp |
| `MachineRunning` | BOOL input | X003 | TRUE khi đang chạy, chặn ghi |
| `Edit_Temp` | INT input | D2 | Giá trị HMI đang chỉnh, 0–1500 |
| `Edit_MixTime` | DINT input | D4–D5 | Giá trị HMI đang chỉnh, 1–36000 giây |
| `Edit_Speed` | INT input | D6 | Giá trị HMI đang chỉnh, 0–5000 |
| `SaveDone` | BOOL output | Y000 | Xung một scan khi lưu thành công |
| `SaveReject` | BOOL output | Y001 | Xung một scan khi lưu bị từ chối |
| `ErrorCode` | INT output | D8 | Mã lỗi của lần nhấn lưu gần nhất |
| `ReadDone` | BOOL output | Y002 | Xung một scan khi đã đọc |
| `Buffer_Temp` | INT output | D10 | Nhiệt độ đã đọc để HMI hiển thị |
| `Buffer_MixTime` | DINT output | D12–D13 | Thời gian đã đọc để HMI hiển thị |
| `Buffer_Speed` | INT output | D14 | Tốc độ đã đọc để HMI hiển thị |
| `SavedNo` | INT output | D16 | Recipe vừa lưu thành công, 0 sau cold start |
| `PrevSaveReq`, `PrevReadReq` | BOOL internal | M0, M1 | Ảnh tín hiệu scan trước |
| `SavePulse`, `ReadPulse` | BOOL internal | M2, M3 | Cạnh lên tạo bằng bit nhớ |
| `RecipeValid` | BOOL internal | M4 | Chỉ số nằm trong 1–3 |
| `ReadAllowed`, `SaveAllowed` | BOOL internal | M5, M6 | Điều kiện cho phép đọc và ghi |

| Recipe | Temp (`INT`) | MixTime (`DINT`) | Speed (`INT`) | Biến internal và địa chỉ FX3U |
|---|---:|---:|---:|---|
| R1 | 250 | 60 | 700 | `R1_Temp` D512, `R1_MixTime` D514–D515, `R1_Speed` D516 |
| R2 | 500 | 300 | 1800 | `R2_Temp` D518, `R2_MixTime` D520–D521, `R2_Speed` D522 |
| R3 | 1000 | 900 | 3500 | `R3_Temp` D524, `R3_MixTime` D526–D527, `R3_Speed` D528 |

Mỗi recipe được đặt trong khối **sáu word** để thuận tiện thử `BMOV` ở tầng tích hợp. `DINT` chiếm hai word liên tiếp, phần còn lại có word đệm. Giá trị mặc định tương ứng R1 25,0 °C / 60 s / 7,00 Hz, R2 50,0 °C / 300 s / 18,00 Hz, R3 100,0 °C / 900 s / 35,00 Hz.

## Trình tự và mã lỗi

`ReadReq` chép recipe đã chọn vào ba đầu ra `Buffer_*` rồi phát `ReadDone`. HMI hiển thị hoặc chép ba giá trị này vào vùng nhập `Edit_*` để người dùng chỉnh sửa. Việc sao chép phía HMI là bước ghép giao diện, vì `Edit_*` là đầu vào do HMI sở hữu. Đọc được phép khi máy đang chạy và không làm thay đổi giá trị recipe. Yêu cầu đọc với `RecipeNo` không hợp lệ bị bỏ qua, `ReadDone` giữ FALSE và `Buffer_*` không đổi.

Khi có cạnh `SaveReq`, chương trình đặt `ErrorCode = 0`, kiểm từng điều kiện theo thứ tự ưu tiên sau rồi chỉ cho phép các rung `MOVE` ghi recipe nếu mã vẫn bằng 0.

| Mã | Điều kiện từ chối | Ưu tiên |
|---:|---|---:|
| 5 | `MachineRunning = TRUE` | 1 – cao nhất |
| 4 | `EditEnable = FALSE` | 2 |
| 6 | `RecipeNo` ngoài 1–3 | 3 |
| 7 | `ReadReq` và `SaveReq` cùng có cạnh lên | 4 – đọc vẫn thực hiện |
| 1 | `Edit_Temp` ngoài 0–1500 | 5 |
| 2 | `Edit_MixTime` ngoài 1–36000 | 6 |
| 3 | `Edit_Speed` ngoài 0–5000 | 7 |

Mã 6 và 7 là quy ước bổ sung của mẫu để xử lý số recipe sai và yêu cầu đọc/lưu đồng thời. Trong một lần lưu bị từ chối, `SaveReject = TRUE` đúng một scan, `ErrorCode` được giữ đến cạnh `SaveReq` tiếp theo. Lệnh bị từ chối đã tiêu thụ cạnh, nên phải nhả nút trước khi thử lại. `SaveDone`, `SaveReject` và `ReadDone` luôn là xung một scan. Các lệnh `MOVE` của từng recipe thực thi tuần tự trong một scan mô phỏng; tầng HMI không được sửa đồng thời bộ đầu vào khi đang thực hiện yêu cầu lưu.

## Bất biến, giả định và giới hạn

- **Không ghi khi máy chạy**, thiếu quyền, recipe sai, dữ liệu ngoài dải hoặc có yêu cầu đọc/lưu đồng thời. Recipe không được chọn giữ nguyên giá trị. `SaveDone` và `SaveReject` loại trừ nhau.
- Dữ liệu ngoài giới hạn không bị ép về cận và không được ghi một phần. Ưu tiên lỗi được quyết định trong cùng scan, lỗi cao hơn che lỗi thấp hơn.
- Mô hình quét lý tưởng 100 ms; thao tác đọc và ghi nội bộ hoàn tất trong một scan, **không có timer hay timeout truyền thông**. Các ngưỡng 0–150,0 °C, 1–36000 giây và 0–50,00 Hz chỉ là **tham số mô phỏng**.
- `startup = cold_nonretentive`: mọi biến, gồm ba recipe, nhận lại giá trị `initial` khi khởi động lạnh. Dữ liệu sửa tại runtime không được bảo đảm giữ sau mất điện. Khi triển khai thật cần vùng latch/retentive được cấu hình, pin hoặc cơ chế lưu thích hợp, cùng quy trình khởi tạo tránh ghi đè recipe đã lưu (xem `vendor_system.md`).
- IR 1.1 `analog_v1` chưa hỗ trợ mảng, chỉ số gián tiếp hay lệnh cạnh chuyên dụng. Mỗi recipe có ba nhánh `EQ` + `MOVE`; cạnh được dựng từ `PrevSaveReq` và `PrevReadReq`.
- E-Stop, dừng ưu tiên, liên động tải và mạch an toàn được xử lý độc lập bằng phần cứng và tầng điều khiển máy. Mẫu chỉ tiếp nhận trạng thái `MachineRunning`.

## Sinh mã và kiểm chứng

`program.ladder.json` là **nguồn duy nhất**. Các file `program.st`, `program.fx3u.il`, `program.plcopen.xml` và `siemens_lad.md` được sinh bởi exporter. Mức **`software_checked`** gồm xác thực IR, so sánh exporter và chạy test trên mô hình ST/FX3U IL. Chưa kiểm chứng trên IDE hoặc PLC thật.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/recipe_edit_validate/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/recipe_edit_validate/program.ladder.json --out 30_templates/G08_system/recipe_edit_validate
python tools/evaluate_templates.py --group G08_system --only recipe_edit_validate --no-report
python tools/mutate_templates.py --group G08_system --only recipe_edit_validate --targets '^(SavePulse|ReadPulse|RecipeValid|ReadAllowed|SaveAllowed|SaveDone|SaveReject|ReadDone)$'
```

`testcases.json` kiểm tra cold start, đọc ba công thức, lưu đúng và sát biên, giữ nút, quyền sửa, máy chạy, mã lỗi ưu tiên, chỉ số sai, đọc/lưu đồng thời và tính độc lập của các recipe. Đột biến hệ thống: `python tools/mutate_templates.py --group G08_system --only recipe_edit_validate --all --targets ".*"` bắt 17/18; đột biến còn lọt có lý do tương đương trong `tracking/s41_review_sample.json`.

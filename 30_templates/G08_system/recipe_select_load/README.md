# recipe_select_load – Chọn và nạp bốn công thức

## Chức năng

Mẫu điều khiển recipe cho sa bàn. HMI chọn `RecipeNo` từ 1 đến 4, phát `LoadReq` và nhận `LoadDone` đúng một scan khi dữ liệu được chép sang bộ tham số hoạt động. Chỉ nạp khi `MachineRunning = FALSE`. Mỗi công thức cố định có nhiệt độ đặt `INT` theo 0,1 °C, thời gian trộn `DINT` theo giây và tốc độ `INT` theo 0,01 Hz. `LoadedNo` cho biết công thức đã nạp gần nhất. Đổi lựa chọn khi đang chạy không thay đổi `ActTemp`, `ActMixTime` hoặc `ActSpeed`.

## Bảng I/O và ánh xạ Mitsubishi FX3U

Địa chỉ là ví dụ dành cho chương trình học tập. Dữ liệu HMI trong `D` và bit `X/Y` cần được ánh xạ vào giao diện, module hoặc bit trao đổi phù hợp khi tích hợp thật. `program.ladder.json` chứa đầy đủ `bindings.mitsubishi_fx3u`.

| Biến | Kiểu, vai trò | FX3U | Ý nghĩa |
|---|---|---|---|
| `LoadReq` | BOOL input | X000 | Nút nạp, tác động cạnh lên |
| `MachineRunning` | BOOL input | X001 | TRUE khi máy đang chạy, khóa nạp |
| `RecipeNo` | INT input | D0 | Chỉ số HMI, hợp lệ 1–4 |
| `LoadDone` | BOOL output | Y000 | Xung xác nhận một scan |
| `RecipeFault` | BOOL output | Y001 | TRUE khi chỉ số ngoài 1–4 |
| `ActTemp` | INT output | D2 | Nhiệt độ đặt 0,1 °C |
| `ActMixTime` | DINT output | D4–D5 | Thời gian trộn, giây |
| `ActSpeed` | INT output | D6 | Tốc độ đặt 0,01 Hz |
| `LoadedNo` | INT output | D8 | Công thức đã nạp, 0 nếu chưa nạp |
| `PrevLoadReq` | BOOL internal | M0 | Ảnh nút quét trước |
| `LoadPulse` | BOOL internal | M1 | Cạnh lên nhân tạo |
| `LoadAllowed` | BOOL internal | M2 | Quyền nạp trong scan hiện tại |

| Công thức | Nhiệt độ (INT) | Thời gian (DINT) | Tốc độ (INT) | Bộ nhớ internal có `initial` |
|---|---:|---:|---:|---|
| R1 | 300 | 60 | 800 | `R1_Temp` D512, `R1_MixTime` D514–D515, `R1_Speed` D516 |
| R2 | 650 | 180 | 1200 | `R2_Temp` D518, `R2_MixTime` D520–D521, `R2_Speed` D522 |
| R3 | 950 | 600 | 2500 | `R3_Temp` D524, `R3_MixTime` D526–D527, `R3_Speed` D528 |
| R4 | 1200 | 1200 | 4200 | `R4_Temp` D530, `R4_MixTime` D532–D533, `R4_Speed` D534 |

Để dễ thử chuyển khối, mỗi công thức dùng bước địa chỉ sáu word, có một word đệm sau `Temp` và sau `Speed`. `DINT` chiếm hai word liên tiếp, word thấp trước. Số liệu mẫu tương ứng R1 30,0 °C / 60 s / 8,00 Hz, R2 65,0 °C / 180 s / 12,00 Hz, R3 95,0 °C / 600 s / 25,00 Hz, R4 120,0 °C / 1200 s / 42,00 Hz.

## Trình tự và bất biến

1. Tính `RecipeFault` từ giới hạn 1–4 rồi tính `LoadPulse = LoadReq AND NOT PrevLoadReq`.
2. `LoadAllowed = LoadPulse AND NOT MachineRunning AND NOT RecipeFault`. Chỉ các rung `MOVE` tương ứng `RecipeNo` hiện tại mới ghi ba tham số; sau đó mới cập nhật `LoadedNo`.
3. Gán `LoadDone = LoadAllowed`, rồi cập nhật `PrevLoadReq` ở rung cuối. Nút giữ TRUE nhiều scan không phát xung mới. Yêu cầu bị từ chối cũng tiêu thụ cạnh, người vận hành phải thả rồi nhấn lại.

Bất biến: `LoadDone` chỉ TRUE ở cạnh hợp lệ khi máy dừng; chỉ số ngoài dải không làm thay đổi `Act*` hoặc `LoadedNo`; cả ba tham số chỉ đổi cùng một giao dịch nạp; công thức đang chạy được cô lập với lựa chọn mới. Máy dừng ưu tiên trước lệnh nạp. Các bất biến được kiểm chứng ở `testcases.json`.

## Giả định và giới hạn

- Mô phỏng một tác vụ tuần hoàn 100 ms. Thời điểm xử lý là đầu scan, không có timeout cho thao tác chép nội bộ tức thời. `RecipeFault` là trạng thái của chỉ số HMI, kể cả khi chưa nhấn `LoadReq`.
- Dải dữ liệu công thức mẫu nằm trong 0–150,0 °C, 1–36000 giây và 0–50,00 Hz. Đây là tham số sa bàn, không phải giới hạn của cảm biến hoặc biến tần.
- Theo `cold_nonretentive`, tất cả biến numeric/BOOL khởi tạo lại khi cold start. Dữ liệu recipe cố định đến từ `initial`, không phải cơ sở dữ liệu recipe lưu xuyên nguồn. Khi triển khai thay đổi recipe dài hạn phải dùng vùng latch/retentive thật, đặt chính sách khởi tạo lần đầu và lưu dự phòng theo `vendor_system.md`.
- Quyền chạy/dừng được nhận qua `MachineRunning` từ tầng máy. E-Stop, contactor, interlock và mạch an toàn độc lập thuộc hệ thống phần cứng bên ngoài mẫu.
- Không có mảng, địa chỉ gián tiếp hoặc cạnh chuyên dụng trong IR. Lựa chọn được diễn giải bằng bốn so sánh `EQ` và các `MOVE` có EN; bộ nhớ cạnh làm bằng bit `PrevLoadReq`.

## Sinh mã và kiểm chứng

`program.ladder.json` là **nguồn duy nhất**. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml` và `siemens_lad.md` do exporter sinh tự động. `software_checked` nghĩa là đã kiểm mô hình ST và FX3U IL theo scan, không xác nhận biên dịch trong GX Works, TIA Portal, CODESYS hay PLC thật.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/recipe_select_load/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/recipe_select_load/program.ladder.json --out 30_templates/G08_system/recipe_select_load
python tools/evaluate_templates.py --group G08_system --only recipe_select_load --no-report
python tools/mutate_templates.py --group G08_system --only recipe_select_load --targets '^(LoadPulse|LoadAllowed|RecipeFault)$'
```

Các ca bao gồm cold start, nạp đủ bốn công thức, giữ nút, thay recipe khi đang chạy, mọi ưu tiên khóa nạp và biên INT không hợp lệ. Đột biến hệ thống: `python tools/mutate_templates.py --group G08_system --only recipe_select_load --all --targets ".*"` bắt 3/3 (coil một contact như `LoadDone`, `PrevLoadReq` không có đột biến bỏ contact). Chi tiết ở `tracking/s41_review_sample.json`.

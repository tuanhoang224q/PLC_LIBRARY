# Bộ điều khiển PI rời rạc

`pi_controller` - GĐ 6.4 - S37 luồng E - `analog_v1` - `software_checked`.

## Dùng cho

Mẫu giáo dục/sa bàn để quan sát P, tích phân, anti-windup và chuyển Manual/Auto. Logic điều khiển là thiết kế nội bộ, không phải thuật toán PID đã được hãng chứng nhận. Đầu ra `Out` là REAL 0..100% và phải qua tầng xuất analog thích hợp trước khi điều khiển thiết bị.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Manual | BOOL | input | X001 |
| SP | REAL | input | D0-D1 |
| PV | REAL | input | D2-D3 |
| Kp | REAL | input | D4-D5 |
| KiTs | REAL | input | D6-D7 |
| ManualOut | REAL | input | D8-D9 |
| E | REAL | internal | D10-D11 |
| P | REAL | internal | D12-D13 |
| DeltaI | REAL | internal | D14-D15 |
| I | REAL | internal | D16-D17 |
| Candidate | REAL | internal | D18-D19 |
| Out | REAL | output | D20-D21 |
| TickTimer | TON | instance | T0 |
| Sample | BOOL | internal | M0 |

`SP` và `PV` cùng đơn vị kỹ thuật, ví dụ độ C, bar hoặc %; `Kp` có đơn vị % đầu ra / đơn vị sai số, `KiTs` là hệ số tích phân **đã nhân Ts**. Các tag REAL dùng cặp D chẵn và cần cấu hình cách nạp/đọc REAL 32-bit theo thiết bị thực.

**Module analog và dải raw:** ví dụ sa bàn dùng bộ phát 4-20 mA nối **FX3U-4AD** ở chế độ dòng, có thể đưa mẫu raw đã được cấu hình/chuyển đổi sang `PV`. Dải raw phụ thuộc chế độ và cấu hình module, **không giả định** 0..4000, 0..3200 hay 0..27648 cho `PV`. Mẫu này nhận `PV` đã ở đơn vị kỹ thuật, nên không đọc trực tiếp buffer/module và không có biến raw. Để lắp thực tế phải đối chiếu manual module FX3U-4AD, cấu hình kênh, xử lý đứt dây, tín hiệu quá dải, và làm bước scale raw riêng. Khi tín hiệu lỗi phải cấm điều khiển ở tầng tích hợp.

## Công thức và rung

Chu kỳ task kiểm thử giả định **100 ms/scan**. TON `TickTimer` có PT=100 ms, tự reset bằng `NOT Sample`; xung `Sample` bật một scan sau khi TON.Q lên, rồi TON reset ở scan kế. Vì thế nhịp cập nhật PI **Ts hiệu dụng = 200 ms** theo mô hình kiểm thử scan 100 ms. Đặt `KiTs = Ki * 0.2 s` theo cấu hình này. Trên PLC thật cần kiểm tra chu kỳ timer, task, jitter và đo Ts trước khi tune. Manual tính mỗi scan, Auto chỉ cập nhật khi `Sample` TRUE.

| Rung | Công thức/hành động | Điều kiện |
|---|---|---|
| r1-r2 | TON tự reset, lấy `Sample := TickTimer.Q` | Enable và Auto |
| r3-r4 | `E := SP - PV`, `P := Kp * E` | Enable |
| r5 | `I := ManualOut - P` | Enable và Manual |
| r6-r8 | `Out := ManualOut`, kẹp 0..100 | Enable và Manual |
| r9-r10 | `DeltaI := KiTs * E`, `I := I + DeltaI` | xung Auto |
| r11-r12 | kẹp `I` về 0..100 | xung Auto |
| r13-r16 | `Candidate := P + I`, `Out := Candidate`, kẹp 0..100 | xung Auto |

Chuyển Manual sang Auto giữ trạng thái tích phân từ lệnh Manual cuối cùng. Nếu `KiTs=0` và đầu ra Manual nằm trong giới hạn, lần Auto đầu không thay đổi `Out` khi sai số không đổi. Nếu `KiTs` khác 0, lần cập nhật Auto đầu sẽ cộng bước tích phân và có thể gây biến thiên `Out`. Manual ngoài 0..100 được kẹp ở `Out`, còn `I` vẫn theo `ManualOut - P`, nên trường hợp ngoài dải không bảo đảm chuyển êm. `Enable=FALSE` giữ `Out` và `I`, timer được reset.

## An toàn, giả định và giới hạn

- PI học thuật chỉ thích hợp tín hiệu hữu hạn, không có NaN/Inf; yêu cầu cấu hình `Kp`, `KiTs` theo đối tượng và chiều tác động. Không có phép chia, nên không có nhánh chia 0.
- Anti-windup kiểu **clamp tích phân 0..100** ngăn I tăng vô hạn, nhưng không phải back-calculation/conditional integration. Với `P` âm hoặc dương lớn, đầu ra vẫn có thể bão hòa và phục hồi chậm.
- Giới hạn `Out` cố định 0..100%; khởi động lạnh đưa `I` và `Out` về 0. `Enable=FALSE` giữ `Out` nên tích hợp thật phải có tầng ngắt chấp hành độc lập khi mất cho phép.
- Không dùng PI này thay bộ bảo vệ quá áp/quá nhiệt, E-Stop, giới hạn an toàn phần cứng, kiểm tra chất lượng cảm biến và fail-safe của actuator.

## Ánh xạ sang hãng thật và PID gốc

- **FX3U:** `D` cặp chẵn lưu REAL, `DEADD/DESUB/DEMUL` và so sánh REAL tương đương theo exporter; TON `T0` cơ sở 100 ms. Với hệ thống thật, ưu tiên **FNC88 PID** với các tham số lấy mẫu, chế độ và giới hạn được hãng hỗ trợ, cùng manual analog của module. Đối chiếu `42ccf0ec3a21` tr.478-481.
- **FX5:** dùng bộ lệnh toán REAL, timer và khối PID của CPU/firmware đã chọn. Cần đối chiếu manual FX5 thực tế và cấu hình module analog, không chép trực tiếp ánh xạ D/T của FX3U.
- **S7-1200:** dựng bằng SUB, MUL, ADD, so sánh REAL và TON trong LAD; với thiết bị thật ưu tiên **PID_Compact** hỗ trợ tuning, chế độ và giới hạn. Tài liệu PID_Compact `8a53125452ab` tr.245-260, hướng dẫn cấu trúc `20_structured/instructions/siemens_pid/s7pid_pid_compact.json`.
- **CODESYS:** ST `REAL` và TON chuẩn; xem `program.st` được sinh từ IR. Dự án thật ưu tiên thư viện PID có hỗ trợ tuning, anti-windup, bumpless theo loại PLC.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `program.st`, `program.fx3u.il`, `program.plcopen.xml` và `siemens_lad.md` đều do exporter sinh, không chỉnh tay.

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py validate 30_templates/G04_analog/pi_controller/program.ladder.json
python tools/ladder_ir.py export 30_templates/G04_analog/pi_controller/program.ladder.json --out 30_templates/G04_analog/pi_controller
python tools/evaluate_templates.py --group G04_analog --only pi_controller --no-report
```

## Kiểm thử

`testcases.json` kiểm thử P thuần (`KiTs=0`), đổi dấu sai số, bão hòa tích phân và phục hồi, Manual/Auto tracking, kẹp giới hạn Manual, giữ `Out` khi Disable và nhịp 200 ms. Dung sai REAL 0.001. Kết quả là `software_checked`, chưa build bằng GX Works/TIA Portal/CODESYS hoặc chạy PLC thật.

## Nguồn

- `42ccf0ec3a21`, FX3 Programming Manual, trang PDF 1-based **478-481**, FNC88 PID; **507-510**, tính REAL. Đã đọc text tài liệu và quy tắc chuyển đổi nội bộ.
- `8a53125452ab`, SIMATIC S7-1200/S7-1500 PID Control Function Manual, trang PDF 1-based **245** (PID_Compact), **260** (giám sát thời gian lấy mẫu); chỉ các trang này được đối chiếu trực tiếp.
- `20_structured/schemas/ANALOG_V1_NOTES.md`, `LADDER_IR_SPEC.md`, `CONVERSION_RULES.md` cho hợp đồng thực thi IR. Công thức PI và các chính sách Manual/Enable là thiết kế nội bộ.

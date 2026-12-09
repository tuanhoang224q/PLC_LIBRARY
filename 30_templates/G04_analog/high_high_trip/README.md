# Trip mức rất cao tự giữ và khoá đầu ra

`high_high_trip` - GĐ 6.4 - S37 luồng C - `analog_v1` - `software_checked`

## Dùng cho
Ngắt lệnh bơm khi PV vượt HighHigh hoặc có SensorFault, trip tự giữ cho tới Reset hợp lệ. Logic ứng dụng do nhóm biên soạn cho học tập và sa bàn.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| RunCmd | BOOL | input | X001 |
| Reset | BOOL | input | X002 |
| SensorFault | BOOL | input | X003 |
| PV | REAL | input | D0 |
| HighHigh | REAL | input | D2 |
| Hyst | REAL | input | D4 |
| ResetBelow | REAL | internal | D6 |
| Trip | BOOL | output | Y000 |
| PumpRun | BOOL | output | Y001 |

PV là giá trị REAL đã quy đổi từ module **FX3U-4AD** cấu hình dòng 4-20 mA, giả định chế độ analog và dải raw phù hợp phải chọn theo manual của đúng module. Ví dụ này raw 0..4000 ứng với 4..20 mA của FX3U-4AD chế độ 4, **không mặc định** dải đó cho mọi module/chế độ. Giá trị PV được scale bên ngoài mẫu. Kiểm tra đứt dây/vượt dải ở module và tạo tín hiệu lỗi tại tầng đo lường.

## Công thức và rung
`ResetBelow = HighHigh - Hyst`. Set Trip khi `PV > HighHigh` với Enable TRUE, hoặc SensorFault TRUE ở mọi trạng thái. Chỉ reset Trip khi Enable, Reset, hết SensorFault và `PV < ResetBelow`. Rung SET sau rung RESET để lỗi hiện hữu thắng reset. `PumpRun = Enable AND RunCmd AND NOT Trip AND NOT SensorFault`.

## An toàn, giả định và giới hạn
Yêu cầu `Hyst > 0`; đầu vào PV và ngưỡng phải cùng đơn vị kỹ thuật. SensorFault phải đến từ chẩn đoán đứt dây, quá dải, mất nguồn đo hoặc chất lượng tín hiệu. EN FALSE cắt PumpRun nhưng không xoá Trip; SensorFault vẫn đặt Trip dù EN FALSE. Đây là trip logic sa bàn, không thay mạch bảo vệ phần cứng.
Các đầu ra chỉ là lệnh logic. Dùng bảo vệ độc lập, liên động cứng và đánh giá rủi ro khi đưa lên thiết bị thực. Mẫu không xác nhận an toàn chức năng. Không có giá trị NaN/Inf trong hợp đồng REAL.

## Ánh xạ sang hãng thật
- FX3U: ECMP/DECMP cho REAL, DEADD/DESUB và T0..T191 cơ sở 100 ms; kiểm tra opcode theo CPU và firmware trước dùng.
- FX5: dùng so sánh/REAL math và TON tương đương trong GX Works3, map lại D/M/I/O và cấu hình module analog thực tế.
- S7-1200: dùng NORM_X/SCALE_X cho phép quy đổi analog trước logic, TON IEC và compare REAL; có thể đặt trong FB, sử dụng tham số module theo TIA Portal.
- CODESYS: dùng REAL, toán tử so sánh, TON Standard và lệnh SET/RESET theo thứ tự rung trong ST xuất ra.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn; `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` đều sinh bằng exporter. `testcases.json` mô tả scan kiểm thử.

`python tools/ladder_ir.py export 30_templates/G04_analog/high_high_trip/program.ladder.json --out 30_templates/G04_analog/high_high_trip`

## Kiểm thử
Thử PV đúng ngưỡng, vượt ngưỡng, trong hysteresis, lỗi cảm biến, Reset đồng thời lỗi, Enable FALSE và lệnh chạy. Scan mô phỏng 100 ms, TON khởi đếm từ lần đầu IN TRUE, sai số quan sát trong khoảng một scan. Phép REAL kiểm với tolerance 0.0001. Chưa thử import/compile hãng hoặc PLC thật.

## Nguồn (trang PDF 1-based đã đọc)
- `42ccf0ec3a21` tr.100-102: timer FX3U, cơ sở 100 ms và preset.
- `42ccf0ec3a21` tr.489: so sánh floating-point ECMP.
- `42ccf0ec3a21` tr.507-510: thao tác số REAL FX3U.
- `0c230f03bb59` tr.98: FX3U-4AD, chế độ 4 dòng 4-20 mA, raw 0..4000.
- `2858fe1bb0a9` tr.268-269: NORM_X/SCALE_X và ví dụ scaling analog.
- Hysteresis, Ack, trip và cách ưu tiên rung là thiết kế nội bộ.

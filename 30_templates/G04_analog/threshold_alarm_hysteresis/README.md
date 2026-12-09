# Cảnh báo ngưỡng cao/thấp có trễ và hysteresis

`threshold_alarm_hysteresis` - GĐ 6.4 - S37 luồng C - `analog_v1` - `software_checked`

## Dùng cho
Cảnh báo PV vượt ngưỡng cao hoặc xuống thấp, có trễ xác nhận 2 giây, hysteresis và đèn Ack. Logic ứng dụng do nhóm biên soạn cho học tập và sa bàn.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Ack | BOOL | input | X001 |
| PV | REAL | input | D0 |
| High | REAL | input | D2 |
| Low | REAL | input | D4 |
| Hyst | REAL | input | D6 |
| HighRelease | REAL | internal | D8 |
| LowRelease | REAL | internal | D10 |
| HighDelay | TON | instance | T0 |
| LowDelay | TON | instance | T1 |
| BlinkTimer | TON | instance | T2 |
| AlarmHigh | BOOL | output | Y000 |
| AlarmLow | BOOL | output | Y001 |
| AlarmUnacked | BOOL | output | Y002 |
| AlarmLamp | BOOL | output | Y003 |
| PreviousAlarm | BOOL | internal | M0 |
| NewAlarm | BOOL | internal | M1 |
| BlinkPhase | BOOL | internal | M2 |
| BlinkRise | BOOL | internal | M3 |
| BlinkFall | BOOL | internal | M4 |
| BlinkReset | BOOL | internal | M5 |

PV là giá trị REAL đã quy đổi từ module **FX3U-4AD** cấu hình dòng 4-20 mA, giả định chế độ analog và dải raw phù hợp phải chọn theo manual của đúng module. Ví dụ này raw 0..4000 ứng với 4..20 mA của FX3U-4AD chế độ 4, **không mặc định** dải đó cho mọi module/chế độ. Giá trị PV được scale bên ngoài mẫu. Kiểm tra đứt dây/vượt dải ở module và tạo tín hiệu lỗi tại tầng đo lường.

## Công thức và rung
`HighRelease = High - Hyst`; `LowRelease = Low + Hyst`. AlarmHigh bật sau PV > High liên tục 2 s và nhả khi PV < HighRelease. AlarmLow đối xứng với PV < Low và nhả PV > LowRelease. AlarmUnacked tự giữ từ lần Alarm xuất hiện tới Ack; AlarmLamp chớp chu kỳ xấp xỉ 1,2 s khi chưa Ack, sáng liên tục sau Ack. Timer chớp tự reset mỗi chu kỳ.

## An toàn, giả định và giới hạn
Yêu cầu `Hyst > 0`, `Low + Hyst < High - Hyst`. Enable FALSE giữ hai alarm, ngắt trễ xác nhận và tắt đèn. Ack chỉ xác nhận, không xoá AlarmHigh/Low. Đèn chưa Ack được kích lần đầu khi nhóm alarm chuyển từ không có sang có, không phát hiện từng alarm riêng nếu nhóm đã có alarm khác.
Các đầu ra chỉ là lệnh logic. Dùng bảo vệ độc lập, liên động cứng và đánh giá rủi ro khi đưa lên thiết bị thực. Mẫu không xác nhận an toàn chức năng. Không có giá trị NaN/Inf trong hợp đồng REAL.

## Ánh xạ sang hãng thật
- FX3U: ECMP/DECMP cho REAL, DEADD/DESUB và T0..T191 cơ sở 100 ms; kiểm tra opcode theo CPU và firmware trước dùng.
- FX5: dùng so sánh/REAL math và TON tương đương trong GX Works3, map lại D/M/I/O và cấu hình module analog thực tế.
- S7-1200: dùng NORM_X/SCALE_X cho phép quy đổi analog trước logic, TON IEC và compare REAL; có thể đặt trong FB, sử dụng tham số module theo TIA Portal.
- CODESYS: dùng REAL, toán tử so sánh, TON Standard và lệnh SET/RESET theo thứ tự rung trong ST xuất ra.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn; `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` đều sinh bằng exporter. `testcases.json` mô tả scan kiểm thử.

`python tools/ladder_ir.py export 30_templates/G04_analog/threshold_alarm_hysteresis/program.ladder.json --out 30_templates/G04_analog/threshold_alarm_hysteresis`

## Kiểm thử
Thử biên ngưỡng, trễ liên tục/ngắt quãng, EN FALSE, Ack, đèn và dải PV âm/vượt dải. Scan mô phỏng 100 ms, TON khởi đếm từ lần đầu IN TRUE, sai số quan sát trong khoảng một scan. Phép REAL kiểm với tolerance 0.0001. Chưa thử import/compile hãng hoặc PLC thật.

## Nguồn (trang PDF 1-based đã đọc)
- `42ccf0ec3a21` tr.100-102: timer FX3U, cơ sở 100 ms và preset.
- `42ccf0ec3a21` tr.489: so sánh floating-point ECMP.
- `42ccf0ec3a21` tr.507-510: thao tác số REAL FX3U.
- `0c230f03bb59` tr.98: FX3U-4AD, chế độ 4 dòng 4-20 mA, raw 0..4000.
- `2858fe1bb0a9` tr.268-269: NORM_X/SCALE_X và ví dụ scaling analog.
- Hysteresis, Ack, trip và cách ưu tiên rung là thiết kế nội bộ.

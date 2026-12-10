# GĐ 6.4 – Mẫu analog (G04_analog)

Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, schema 1.1, profile `analog_v1`). Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. Mỗi mẫu có test case scan chạy trên mô hình ST và IL. Hợp đồng kiểu số, vùng tạm và giới hạn của profile ở [ANALOG_V1_NOTES.md](../../20_structured/schemas/ANALOG_V1_NOTES.md).

| Mẫu | Chức năng | Analog/timer | Bất biến chính |
|---|---|---|---|
| [scale_4_20ma](scale_4_20ma/README.md) | 4–20 mA, giá trị thô 0..3200 (FX5 analog board) → 0..10 bar REAL; báo ngoài dải/đứt dây, giữ giá trị cuối | REAL, không timer | ValueEU trong 0..10 bar; SensorFault giữ kết quả cuối; EN FALSE giữ |
| [scale_int_permille](scale_int_permille/README.md) | Cùng bài nhưng chỉ dùng số nguyên: thô INT → DINT phần nghìn 0..1000, chặn chia 0, LIMIT | INT/DINT, không timer | 0..1000; Span ≤ 0 thì không chia và giữ kết quả |
| [low_pass_filter](low_pass_filter/README.md) | Lọc bậc 1 Y := Y + Alpha·(X − Y), Reset nạp Y := X | REAL; TON tự reset, Ts hiệu dụng 300 ms | Y chỉ đổi khi có xung; Alpha = 1 bám X |
| [moving_average_4](moving_average_4/README.md) | Trung bình trượt 4 mẫu bằng 4 biến REAL dịch, Ready sau 4 mẫu | REAL; TON tự reset, CTU 4 | Thứ tự dịch S3←S2←S1←S0←X |
| [threshold_alarm_hysteresis](threshold_alarm_hysteresis/README.md) | Cảnh báo cao/thấp trễ 2 s, chỉ nhả theo deadband, Ack và đèn chớp | REAL; TON 2 × 2 s + 0,5 s | Ack không xoá alarm đang còn |
| [high_high_trip](high_high_trip/README.md) | Cao-cao hoặc lỗi cảm biến → Trip tự giữ, cắt đầu ra; Reset chỉ khi đã về dưới ngưỡng trừ trễ | REAL, không timer | Trip ⇒ NOT PumpRun |
| [level_onoff_control](level_onoff_control/README.md) | Bơm cấp theo mức % có hysteresis, Auto/Manual, DryRunOK/OverloadOK, báo mức cao | REAL, không timer | Pump ⇒ mọi điều kiện cho phép |
| [temperature_onoff](temperature_onoff/README.md) | Gia nhiệt hai ngưỡng SP ± Band/2, kẹp SP, quá nhiệt tự giữ cần Reset | REAL, không timer | Heater tắt khi lỗi cảm biến/trip |
| [pi_controller](pi_controller/README.md) | PI rời rạc, chống bão hoà tích phân, Manual tracking (chuyển không giật), so sánh FNC88 và PID_Compact | REAL; TON tự reset, Ts hiệu dụng 200 ms | Out luôn 0..100 %; Enable FALSE giữ Out |

## Lưu ý riêng của nhóm
- **Dải giá trị thô là giả định của từng mẫu**, ghi trong README mẫu (vd FX5 analog board 4–20 mA → 0..3200, 6ea6d6739f2f tr.787; S7-1200 dòng điện 0..27648, 2858fe1bb0a9 tr.92). Đổi module thì phải đổi hằng và test.
- Phát hiện đứt dây bằng ngưỡng giá trị thô chỉ là lớp phần mềm. Trên PLC thật nên dùng thêm bit chẩn đoán của module.
- **Nhịp lấy mẫu:** TON tự reset trong mô hình scan 100 ms cho chu kỳ preset + 1 hoặc 2 scan tuỳ cách dựng (lọc: 300 ms, PI: 200 ms; README mẫu ghi rõ). Hằng Alpha và KiTs được tính theo Ts hiệu dụng này; trên CPU thật nên dùng ngắt định thời hoặc đo lại chu kỳ.
- REAL không dùng so sánh bằng; mọi phép chia có điều kiện chặn mẫu số 0; REAL → INT/DINT cắt về 0.
- PI là mẫu học thuật toán. Trên thiết bị thật ưu tiên khối PID gốc có tự chỉnh và giới hạn: FX3U FNC88 PID (42ccf0ec3a21 tr.478–481), S7-1200 PID_Compact (8a53125452ab tr.245–430).
- Trip và cảnh báo trong mẫu là logic phần mềm, bị xoá khi cold start theo profile. Bảo vệ quá nhiệt, chống tràn và chạy khô phải có thiết bị phần cứng độc lập. Các mẫu dùng cho học tập/sa bàn.
- Logic ứng dụng là thiết kế nội bộ. Nguồn trích trong từng mẫu xác nhận lệnh, dải số module và nguyên lý.

## Kiểm tra
```
python tools/evaluate_templates.py --group G04_analog
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G04_analog -Expected 9 -ReportPath tracking\template_xml_validation_g04.json
```
Mức kiểm chứng `software_checked`: schema, ngữ nghĩa Ladder-IR, export ổn định, XSD PLCopen, test case trên mô hình ST và IL, kiểm thử đột biến (55/55 bị bắt; bản sao tạm đã xoá). Chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC thật. Review: `tracking/s37_review_sample.json`.

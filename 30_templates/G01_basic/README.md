# GĐ 6.1 – Mẫu cơ bản (G01_basic)

Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`). Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. Mỗi mẫu có test case scan.

| Mẫu | Chức năng | Timer | Bất biến chính |
|---|---|---|---|
| [motor_start_stop](motor_start_stop/README.md) | Khởi động/dừng động cơ tự giữ, có rơ-le nhiệt và đèn báo | — | `NOT (KM AND NOT StopOK)` |
| [forward_reverse](forward_reverse/README.md) | Đảo chiều động cơ có khoá chéo và thời gian dừng tối thiểu | IdleTimer 1000 ms | `NOT (KM_Fwd AND KM_Rev)` |
| [star_delta](star_delta/README.md) | Khởi động sao-tam giác có khoảng hở chuyển mạch | StarTimer 5000 ms, GapTimer 200 ms | `NOT (KM_Star AND KM_Delta)` |
| [jog_run](jog_run/README.md) | Chạy nhấp (jog) và chạy liên tục | — | `NOT (KM AND NOT StopOK)` |
| [latch_set_reset](latch_set_reset/README.md) | Tự giữ bằng SET/RST, reset ưu tiên | — | `NOT (Pump AND NOT StopOK)` |
| [blink](blink/README.md) | Nhấp nháy bằng hai TON (0,5 s tắt / 0,5 s sáng) | OffTimer 500 ms, OnTimer 500 ms | `NOT (Lamp AND NOT Enable)` |

## Quy ước chung
- Tín hiệu dừng/bảo vệ dùng logic "OK = TRUE khi khoẻ" (nút Stop NC, rơ-le nhiệt NC). Đứt dây đọc thành FALSE nên máy dừng.
- Dừng/bảo vệ luôn ưu tiên hơn Start. Sau khi bảo vệ tác động, máy không tự chạy lại.
- Tải nguy hiểm khi đóng đồng thời (thuận/nghịch, sao/tam giác) phải có khoá chéo cứng ngoài PLC, cộng thêm khoá chéo trong chương trình.
- E-Stop phải là mạch an toàn cứng, không thay bằng các mẫu này.
- Địa chỉ FX3U chỉ là ví dụ. Với FX5, Siemens hay CODESYS, dùng tag và địa chỉ thật của dự án; tra vùng nhớ bằng MCP `map_address`.

## Kiểm tra
```
python tools/evaluate_templates.py --group G01_basic
powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G01_basic -Expected 6 -ReportPath tracking\template_xml_validation.json
```
Mức kiểm chứng là `software_checked`: schema, ngữ nghĩa Ladder-IR, export ổn định, XSD PLCopen, test case trên mô hình ST và IL (scan 100 ms lý tưởng). Chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC thật.

# GĐ 6.3 – Mẫu tuần tự (G03_sequence)

Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, profile `core_scan_v1`). Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. Mỗi mẫu có test case scan. Quy ước chung giống [G01_basic](../G01_basic/README.md) và [G02_timer_counter](../G02_timer_counter/README.md).

| Mẫu | Chức năng | Timer/counter | Bất biến chính |
|---|---|---|---|
| [step_sequence](step_sequence/README.md) | Idle → S1 (Done1) → S2 (3 s) → S3 (Done3) → S4 (2 s). CycleMode TRUE về S1; FALSE về Idle. S1/S3 có timeout riêng 10 s, đặt Alarm tự giữ. | TON 3/2 s; timeout 2 × 10 s | Một bước cuối scan; đầu ra đúng bước; dừng/lỗi về Idle |
| [selective_branch](selective_branch/README.md) | Idle → StartStep 1 s → chọn A1 2 s → A2 2 s hoặc B1 4 s → Finish 1 s → Idle. RecipeA TRUE chọn A, FALSE chọn B. Đổi Recipe trước thời điểm chuyển StartStep có hiệu lực; sau đó không đổi nhánh. | TON 1/2/2/4/1 s | Một bước cuối scan; đầu ra đúng bước; dừng/lỗi về Idle |
| [tank_mixing](tank_mixing/README.md) | Nạp A → B → khuấy → xả thêm, có lặp và Alarm | TON nạp A/B 30 s, khuấy 10 s, chờ xả 30 s, xả thêm 2 s | One-hot cuối scan; A/B loại trừ; không nạp và xả đồng thời; khuấy cần Low |
| [tank_heat_mix](tank_heat_mix/README.md) | Nạp → gia nhiệt/khuấy → giữ nhiệt → xả | TON nạp 30 s, gia nhiệt 60 s, giữ 15 s, xả 30 s | One-hot cuối scan; Heater ⇒ Mid AND Mixer; không nạp và xả đồng thời |
| [washing_machine](washing_machine/README.md) | Cấp nước, giặt thuận/nghịch 3 vòng, xả, vắt và giữ Done | 7 TON: 30/5/1/5/1/30/10 s; CTU K3 | One-hot; thuận/nghịch và nạp/xả loại trừ; cửa mở ngắt tải |
| [car_wash](car_wash/README.md) | Bốn hành trình xà phòng, rửa, sấy, về Home | 4 TON timeout 20 s; 3 TON nghỉ 1 s | One-hot; khoá chéo chiều; limit chặn chiều; mất xe dừng và giữ Alarm |
| [pneumatic_sequence](pneumatic_sequence/README.md) | Hai xi lanh van 2 cuộn A+ B+ B− A−, một chu trình hoặc liên tục, Stop dừng ngay | 4 TON timeout 5 s/bước | One-hot; Ext/Ret cùng xi lanh không cùng bật; Start chỉ từ gốc a0·b0 |
| [drilling_station](drilling_station/README.md) | Kẹp → khoan hạ → dwell 1 s → nâng → nhả → đếm; mất kẹp thì nâng mũi phục hồi | 5 TON timeout 8 s, dwell 1 s; CTU K3 | One-hot; DrillDown/Up loại trừ; DrillDown ⇒ Clamped AND DrillMotor |

## Lưu ý riêng của nhóm
- Bước (step) được dựng bằng bit nội bộ one-hot: chuyển tiếp = SET bước sau + RST bước hiện tại. Đây là cách viết SFC bằng Ladder thường, chạy được trên mọi hãng. Trên CPU thật nên cân nhắc ngôn ngữ SFC gốc: FX3U STL/RET (state relay S), FX5 SFC, S7-1500 GRAPH (S7-1200 không có GRAPH), CODESYS SFC. Mỗi README mẫu có mục ánh xạ.
- One-hot được bảo đảm ở cuối scan; giữa rung SET bước sau và RST bước trước có thể có hai bit TRUE. Không cho task/ngắt khác đọc bit bước giữa scan.
- Mọi chuỗi có bước Idle. Stop (StopOK = FALSE) đưa về Idle và tắt đầu ra; bước chờ cảm biến có giám sát thời gian, quá hạn thì Alarm tự giữ, cần Reset. Stop là dừng ngay, không tự hoàn tất chu trình hay về gốc: cần quy trình đưa về gốc riêng.
- Start đang TRUE khi cấp điện được xem là cạnh mới (như G02). Nếu ứng dụng cần, thêm liên động chống tự khởi động khi cấp nguồn.
- Profile không có so sánh/số học: cảm biến mức, nhiệt độ, hành trình là tiếp điểm BOOL; preset timer/counter cố định. Mức analog sẽ có ở GĐ 6.4.
- E-Stop và bảo vệ con người phải là mạch an toàn cứng, không thay bằng các mẫu này. Máy giặt, rửa xe, trạm khoan chỉ là ví dụ học tập/sa bàn.
- Logic ứng dụng là thiết kế nội bộ. Nguồn trích trong từng mẫu xác nhận lệnh, state relay/STL và hành vi timer/counter.

## Kiểm tra
```
python tools/evaluate_templates.py --group G03_sequence
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence -Expected 8 -ReportPath tracking\template_xml_validation_g03.json
```
Mức kiểm chứng `software_checked`: schema, ngữ nghĩa Ladder-IR, export ổn định, XSD PLCopen, test case trên mô hình ST và IL (scan 100 ms lý tưởng), kiểm thử đột biến (31/31 bị bắt, bản sao đột biến là tạm, đã xoá sau khi gộp). Chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC thật. Review từng luồng: `tracking/s35_review_sample.json`.

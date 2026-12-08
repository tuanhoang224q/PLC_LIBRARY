# GĐ 6.2 – Mẫu timer/counter ứng dụng (G02_timer_counter)

Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, profile `core_scan_v1`). Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. Mỗi mẫu có test case scan. Quy ước chung giống [G01_basic](../G01_basic/README.md).

| Mẫu | Chức năng | Timer/counter | Bất biến chính |
|---|---|---|---|
| [traffic_light](traffic_light/README.md) | Đèn giao thông một hướng | 3 TON: 10 s / 3 s / 10 s | Run ON đúng một đèn; Run OFF tất cả tắt |
| [traffic_crossroad](traffic_crossroad/README.md) | Ngã tư hai hướng, toàn đỏ chuyển pha | 6 TON: 10/3/1/10/3/1 s | Không đồng thời xanh/vàng hai hướng; mỗi hướng đúng một đèn |
| [product_counter](product_counter/README.md) | Đếm sản phẩm theo lô, dừng băng tải khi đủ | C0 CTU K10 | ConveyorRun chỉ khi StopOK và chưa đủ lô, reset ưu tiên |
| [box_pallet_counter](box_pallet_counter/README.md) | Đếm sản phẩm/thùng và thùng/pallet | C0 CTU K6, C1 CTU K4 | BoxFull một scan; PalletFull giữ đến reset và khóa đếm |
| [off_delay_fan](off_delay_fan/README.md) | Quạt làm mát trễ tắt 30 giây theo Heater | OffTimer 30000 ms | `NOT (Fan AND NOT FanOverloadOK)` |
| [one_shot_toggle](one_shot_toggle/README.md) | Một nút nhấn đảo trạng thái đèn (one-shot toggle) | — | `NOT (Pulse AND NOT PushPB)` |
| [sequential_start](sequential_start/README.md) | Khởi động M3 → M2 → M1; quá tải ngắt dây chuyền phía trước | 2 TON × 5000 ms | Motor1 → Motor2 → Motor3 |
| [sequential_stop](sequential_stop/README.md) | Dừng thường M1 → M2 → M3; bảo vệ ngắt cả ba | 4 TON × 5000 ms (2 chạy, 2 dừng) | Motor1 → Motor2 → Motor3; mọi lỗi ngắt toàn bộ |
| [jam_watchdog](jam_watchdog/README.md) | Giám sát cảm biến không đổi trạng thái, giữ lỗi và dừng băng tải | TON 8 s | ConveyorRun ⇒ StopOK và không JamAlarm |
| [interval_lubrication](interval_lubrication/README.md) | Chờ 60 s, bơm 5 s; thử tay khi dừng | 2 TON 60 s / 5 s | LubePump ⇒ PressureOK |

## Lưu ý riêng của nhóm
- Profile không có tiếp điểm cạnh. Cạnh lên được dựng bằng bit nhớ scan trước: `Pulse := In AND NOT InPrev`, rồi ở rung sau `InPrev := In`. Trên CPU thật có thể dùng PLS/LDP (FX3U), R_TRIG (IEC/FX5, Siemens).
- Không có TOF. Trễ tắt được dựng bằng TON. Trên CODESYS/FX5/S7-1200 nên dùng TOF chuẩn (xem README off_delay_fan).
- Preset timer/counter cố định trong chương trình (profile chưa có so sánh/số học, chưa đọc ET/CV). Muốn chỉnh preset từ HMI thì phải mở rộng Ladder-IR.
- Mô hình kiểm thử lấy scan đầu tiên có input TRUE làm t=0: TON preset P ms cho Q=TRUE ở scan thứ P/100 + 1 (scan 100 ms). Mỗi lần chuyển pha qua bit nội bộ có thể dài thêm 1 scan.
- Đèn giao thông chỉ dùng cho học tập, mô phỏng và sa bàn. Điều khiển giao thông thật phải dùng bộ điều khiển tín hiệu chuyên dụng đạt quy chuẩn, có giám sát xung đột độc lập. Chế độ nhấp nháy vàng ban đêm chưa làm.
- Logic ứng dụng là thiết kế nội bộ, trừ khởi động/dừng tuần tự có ví dụ trong manual FX3 (42ccf0ec3a21 tr.782). Nguồn trích trong từng mẫu xác nhận lệnh và hành vi timer/counter.

## Kiểm tra
```
python tools/evaluate_templates.py --group G02_timer_counter
powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G02_timer_counter -Expected 10 -ReportPath tracking\template_xml_validation_g02.json
```
Mức kiểm chứng `software_checked`: schema, ngữ nghĩa Ladder-IR, export ổn định, XSD PLCopen, test case trên mô hình ST và IL (scan 100 ms lý tưởng), kiểm thử đột biến 27/27 bị test bắt. Chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC thật. Review từng luồng: `tracking/s34_review_sample.json`.

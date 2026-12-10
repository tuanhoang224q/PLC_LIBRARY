# G10_textbook_projects – Dự án mẫu từ giáo trình (GĐ 6.10, S44)

5 dự án sa bàn lấy ý tưởng từ giáo trình trong `00_raw/20_TEXTBOOKS/`: PLC Handbook của AutomationDirect (`6a68d631c972` tr.36–45) và Lessons In Industrial Instrumentation v2.33 (`22256a8f4e25` tr.747, 795–796, 851–857, 2533–2551; CC BY). Sách chỉ mô tả khái niệm và ví dụ ngắn, không có chương trình Ladder. Mỗi mẫu là thiết kế mới theo quy ước repo. Mục "Phần thiết kế thêm ngoài sách" trong README từng mẫu ghi những gì sách không nói mà thiết kế bổ sung (ngưỡng, thời gian, khoá liên động, mã lỗi).

Mức kiểm chứng là **software_checked**: mô hình ST + FX3U IL, XSD PLCopen TC6 2.01 và đột biến hệ thống. Chưa import hay build trong GX Works/TIA/CODESYS, chưa chạy PLC thật. Không phải chương trình an toàn.

## Danh sách mẫu

| Mẫu | Nguồn (doc_id, trang PDF) | Profile | Rung / ca | Nội dung chính |
|---|---|---|---|---|
| [motor_starter_permissive_reversing](motor_starter_permissive_reversing/README.md) | Handbook `6a68d631c972` tr.43–45; Lessons `22256a8f4e25` tr.747 | core_scan_v1 | 33 / 35 | Khởi động motor đảo chiều theo chuỗi permissive của sách: E-stop, Stop, quá tải, cầu dao, chiều ngược, coast-down 5 s, còi cảnh báo 3 s trước khi chạy, giám sát phản hồi contactor 1 s |
| [ultrasonic_hopper_level_station](ultrasonic_hopper_level_station/README.md) | Handbook `6a68d631c972` tr.36–42 | analog_v1 | 38 / 26 | Phễu chứa đo bằng cảm biến siêu âm 4–20 mA: scale khoảng cách → độ đầy %, lọc, cảnh báo thấp/cao có trễ, trip quá đầy, mất tín hiệu, cấp liệu Auto/Manual |
| [trash_rack_screen_cleaner](trash_rack_screen_cleaner/README.md) | Lessons `22256a8f4e25` tr.795–796 (12.1), 851–857 (12.4) | core_scan_v1 | 37 / 21 | Làm sạch lưới chắn rác nước thải: Off/Hand/Auto, khởi động theo chênh mức hoặc hẹn giờ, băng tải trước cào, đếm xung hành trình, giám sát kẹt, chạy lại tối đa 3 lần rồi báo nghẽn |
| [cascade_temp_flow_control](cascade_temp_flow_control/README.md) | Lessons `22256a8f4e25` tr.2533–2541 (31.2) | analog_v1 | 56 / 25 | Cascade nhiệt độ (master) → lưu lượng (slave): hai PI với Ts riêng, Local/Cascade/Manual, chuyển chế độ không giật, anti-windup, lỗi cảm biến, trip cao-cao |
| [ratio_blending_control](ratio_blending_control/README.md) | Lessons `22256a8f4e25` tr.2541–2551 (31.3–31.4) | analog_v1 | 33 / 20 | Điều khiển tỷ lệ pigment/base: SP pigment = tỷ lệ × lưu lượng base đo được, kẹp giới hạn, chỉ chạy khi base ổn định, cảnh báo lệch tỷ lệ, lỗi cảm biến |

## Quy ước chung

- StopOK/EStopOK/OverloadOK TRUE khi khoẻ. Dừng ưu tiên; sau lỗi phải Reset theo cạnh rồi Start lại. E-Stop và mạch an toàn là phần cứng độc lập.
- Mẫu analog: mọi DIV có EN chặn mẫu số 0, không dùng REAL EQ/NE. Thời gian lấy mẫu PI hiệu dụng ghi trong README. PI là mẫu học; thiết bị thật dùng PID_Compact / FNC88.
- Khoá chéo và MasterEnable được giữ lặp ngay tại coil tải theo quy ước repo. Vì vậy một số đột biến lọt là tương đương có chủ ý; lý do từng cái nằm trong README mẫu và `tracking/s44_review_sample.json`.
- Dải raw, thang đo và địa chỉ I/O là giả định hoặc đề xuất, README từng mẫu nói rõ.
- Chỉ sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`. `vendor_project.md` viết tay.

## Kiểm tra

```
python tools/evaluate_templates.py --group G10_textbook_projects
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G10_textbook_projects -Expected 5 -ReportPath tracking\template_xml_validation_g10.json
python tools/mutate_templates.py --group G10_textbook_projects --all --targets ".*"
python tools/plc_lint.py --all-templates
```

Kết quả S44 (Claude tự đo lại):

- evaluate: 244 kiểm tra đạt.
- XSD: 5/5.
- lint: 0 error; 1 warning L003 (cờ khởi tạo `Initialized` của ultrasonic_hopper_level_station, cố ý).
- Đột biến: motor_starter_permissive_reversing 63/70, ultrasonic_hopper_level_station 30/31, trash_rack_screen_cleaner 35/40, cascade_temp_flow_control 27/28, ratio_blending_control 25/26.

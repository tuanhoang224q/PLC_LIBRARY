# G09_projects – Dự án mẫu tích hợp (GĐ 6.9, S43)

5 dự án sa bàn hoàn chỉnh. Mỗi dự án ghép nhiều khối của G01–G08: tự giữ, cạnh, Auto/Manual, bước one-hot, timeout, alarm chốt, MCR logic, scale analog, PI, adapter VFD. Chức năng và bảng I/O lấy từ năm project MIT trong `00_raw/21_PROJECTS/` (Project_01…05). Ladder-IR được **thiết kế lại**, không chép Ladder gốc. Phần khác bản gốc ghi ở mục "Khác bản gốc" trong README từng mẫu.

Mức kiểm chứng là **software_checked**: mô hình ST + FX3U IL, XSD PLCopen TC6 2.01 và đột biến hệ thống. Chưa import hay build trong GX Works/TIA/CODESYS, chưa chạy PLC thật. Đây không phải chương trình an toàn.

## Danh sách mẫu

| Mẫu | Nguồn (doc_id) | Profile | Rung / ca | Nội dung chính |
|---|---|---|---|---|
| [conveyor_jam_auto_manual](conveyor_jam_auto_manual/README.md) | Project_01_Conveyor (`316d537c3afb` tr.1) | core_scan_v1 | 21 / 15 | Băng tải một vùng: Auto/Manual, giám sát kẹt bằng timeout cảm biến vào/ra, alarm chốt, đổi chế độ phải dừng rồi Start lại |
| [tank_level_pump_valve](tank_level_pump_valve/README.md) | Project_02_Tank_Level (`f68fdb80e0e9` tr.1–2) | core_scan_v1 | 32 / 16 | Mức bồn bằng 4 công tắc, bơm cấp + van cấp + van xả: kiểm tra thứ tự công tắc, chống chạy khô (SupplyLowOK), timeout nạp 120 s và xả 180 s, khoá chéo bơm/van xả |
| [motor_dol_fault_hmi](motor_dol_fault_hmi/README.md) | Project_03_Motor_Control (`aa1f01fc1069` tr.1–2) | analog_v1 | 29 / 18 | Khởi động trực tiếp: Local/Remote HMI, chốt lỗi E-Stop/quá tải/nhiệt, giám sát phản hồi contactor hai chiều 1 s, đếm số lần khởi động |
| [pneumatic_pick_place_station](pneumatic_pick_place_station/README.md) | Project_04 Pick and Place (`6c11a7ce365e` tr.1–8) | analog_v1 | 116 / 81 | 14 bước one-hot, 10 timeout bước, khoá chéo van, Single/Auto, phân loại tốt/loại, đếm sản phẩm DINT |
| [pump_station_pid_vfd](pump_station_pid_vfd/README.md) | Project_05 Pump Station (`9d6386c3bf57` tr.1–12) | analog_v1 | 44 / 19 | Một bơm VFD: scale áp suất 0..27648 → 0..16 bar, PI, dốc tần số, trip áp cao/thấp và lỗi cảm biến tự giữ, chống tự chạy |

## Quy ước chung

- StopOK/EStopOK/OverloadOK TRUE khi khoẻ. Dừng ưu tiên; sau lỗi phải Reset theo cạnh rồi Start lại, không tự chạy lại. E-Stop và mạch an toàn là phần cứng độc lập.
- Tải loại trừ nhau có khoá chéo ngay tại coil tải, kể cả khi điều kiện phía trước đã loại trừ. Vì vậy một số đột biến là tương đương có chủ ý.
- Mỗi mẫu có `vendor_project.md` viết tay: ánh xạ địa chỉ FX3U/FX5/S7-1200 và cách thay adapter (HMI, VFD, analog) bằng lệnh thật, có doc_id + trang.
- Bảng I/O kế thừa bản gốc khi có thể. Địa chỉ nội bộ bổ sung là đề xuất, cần kiểm tra không trùng trong project đích.
- Chỉ sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`.

## Kiểm tra

```
python tools/evaluate_templates.py --group G09_projects
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G09_projects -Expected 5 -ReportPath tracking\template_xml_validation_g09.json
python tools/mutate_templates.py --group G09_projects --all --targets ".*"
python tools/plc_lint.py --all-templates
```

Kết quả S43 (Claude tự đo lại):

- evaluate: 273 kiểm tra đạt.
- XSD: 5/5.
- lint: 0 error, 0 warning.
- Đột biến: conveyor_jam_auto_manual 14/14, tank_level_pump_valve 38/40, motor_dol_fault_hmi 28/34, pump_station_pid_vfd 29/30, pneumatic_pick_place_station 154/172.
- Lý do tương đương cho từng đột biến lọt ghi trong README mẫu và `tracking/s43_review_sample.json`.

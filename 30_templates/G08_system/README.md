# G08_system – Mẫu hệ thống (GĐ 6.8, S41)

9 mẫu chức năng hệ thống cho sa bàn và học tập: alarm, chế độ vận hành, recipe, đếm giờ chạy/bảo trì, luân phiên bơm. Profile Ladder-IR `analog_v1` (schema 1.1). Mức kiểm chứng: **software_checked**. Nghĩa là đã kiểm bằng mô hình ST + FX3U IL, bằng XSD PLCopen TC6 2.01 và bằng đột biến hệ thống. Chưa import hay build trong GX Works/TIA/CODESYS, chưa chạy trên PLC thật.

## Danh sách mẫu

| Mẫu | Chức năng | Bất biến chính |
|---|---|---|
| [alarm_latch_ack](alarm_latch_ack/README.md) | 4 alarm lọc trễ 300 ms, tự giữ; Ack chung, Reset, Silence còi; đèn nháy/tĩnh; 2 nguồn trip gỡ TripOK | Reset chỉ xoá alarm đã Ack và đã hết điều kiện; alarm mới bật lại còi sau Silence; trip cần Start mới |
| [alarm_first_out](alarm_first_out/README.md) | Annunciator first-out 4 nguồn trip, FirstOutCode INT cho HMI | Chỉ một FirstOut TRUE; cùng scan thì số nhỏ thắng; Reset khi mọi nguồn hết |
| [auto_manual_mode](auto_manual_mode/README.md) | Off/Manual/Auto bằng 3 nút xung, dừng chu kỳ có kiểm soát (CycleStop/CycleDone), watchdog dừng | One-hot; vào Auto cần AllHome, không Alarm; Manual và Auto không cùng cấp lệnh; mất StopOK về Off ngay |
| [machine_state_lite](machine_state_lite/README.md) | Máy trạng thái kiểu PackML rút gọn: Stopped, Idle, Starting, Execute, Stopping, Held, Aborted; StateCode | Chỉ nhận chuyển hợp lệ; timeout Starting/Stopping → Aborted + Alarm; RunEnable chỉ trong Execute |
| [recipe_select_load](recipe_select_load/README.md) | 4 recipe × 3 tham số; nạp bằng EQ + MOVE theo RecipeNo | Không nạp khi máy chạy; RecipeNo sai → RecipeFault, giữ nguyên Act* |
| [recipe_edit_validate](recipe_edit_validate/README.md) | Sửa bộ đệm, kiểm giới hạn, lưu vào 3 recipe; ErrorCode | Lưu chỉ khi đủ quyền, máy dừng, mọi giá trị trong giới hạn; lỗi đầu tiên được giữ |
| [runtime_hour_meter](runtime_hour_meter/README.md) | Đếm giờ chạy (giây → giờ DINT), cảnh báo bảo trì, Ack | Bão hoà DINT; khôi phục giá trị qua cổng Restore* |
| [start_count_maintenance](start_count_maintenance/README.md) | Đếm lần khởi động DINT, chặn khởi động quá dày trong cửa sổ cố định 1 giờ, cảnh báo bảo trì | StartInhibit khi vượt MaxStartsPerHour; cửa sổ cố định, không trượt |
| [pump_duty_standby](pump_duty_standby/README.md) | 2 bơm duty/standby, luân phiên, khoá lỗi + thiếu feedback, HighDemand chạy cả hai với trễ 5 s | Không chạy bơm đang khoá; không chạy cả hai khi không HighDemand; Reset không gỡ khoá khi lỗi còn |

## Quy ước chung

- Profile **không có biến retentive**. Các giá trị phải giữ qua mất nguồn (giờ chạy, số lần khởi động, recipe) được lưu và khôi phục bởi adapter qua cổng `Restore*`, hoặc bằng initial. Mỗi `vendor_system.md` dẫn vùng latch/retentive thật có doc_id + trang: FX3U D latch (42ccf0ec3a21 tr.39–43), S7-1200 retentive memory (2858fe1bb0a9 tr.62–64, 82), IEC `VAR RETAIN` (63b123cc9026 tr.15), Veichi Saving Range (8d9225e42bea tr.29–30). Tuổi thọ ghi EEPROM/flash: **chưa có nguồn trong kho**.
- Không có mảng hay địa chỉ gián tiếp, nên recipe dựng bằng EQ + MOVE. Cách làm theo từng hãng (BMOV/chỉ số V,Z, mảng trong DB, ARRAY OF STRUCT) nằm trong `vendor_system.md`.
- Cạnh lên dựng bằng bit nhớ scan trước. StopOK TRUE khi khoẻ, dừng ưu tiên, sau lỗi không tự chạy lại. E-Stop và mạch an toàn là phần cứng độc lập.
- Thời gian, ngưỡng và giới hạn là tham số mô phỏng, xem README từng mẫu.
- `vendor_system.md` được **viết tay**. Chỉ sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`.

## Kiểm tra

```
python tools/evaluate_templates.py --group G08_system
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G08_system -Expected 9 -ReportPath tracking\template_xml_validation_g08.json
python tools/mutate_templates.py --group G08_system --all --targets ".*"
```

Cờ `--all` (thêm ở S41) đột biến mọi action có điều kiện: coil normal/set/reset, move, math. Mỗi đột biến bỏ một contact hoặc một compare. Kết quả cuối: alarm_first_out 30/34, alarm_latch_ack 29/33, auto_manual_mode 41/73, machine_state_lite 46/50, pump_duty_standby 23/35, recipe_edit_validate 17/18, recipe_select_load 3/3, runtime_hour_meter 8/8, start_count_maintenance 33/33. Mọi đột biến còn lọt đều có lý do tương đương theo số rung trong `tracking/s41_review_sample.json`. Phần lớn là các lớp chặn trùng có chủ ý, ví dụ SafeOK được kiểm ở cả rung chế độ lẫn rung output.

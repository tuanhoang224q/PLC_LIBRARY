# Trạm cấp liệu phễu đo mức siêu âm

`ultrasonic_hopper_level_station` · GĐ 6.10 · analog_v1 · software_checked

## Dùng cho

Sa bàn phễu vật liệu rời, một băng tải hoặc van cấp liệu, cảm biến siêu âm 4-20 mA trên đỉnh phễu và cảm biến hiện diện mức rất cao độc lập.

## Biến và ánh xạ đề xuất

| Tag | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Chuỗi dừng khẩn khỏe |
| StopOK | X001 | I0.1 | Nút dừng NC khỏe |
| OverloadOK | X002 | I0.2 | Bảo vệ quá tải khỏe |
| SignalOK | X003 | I0.3 | Chẩn đoán analog khỏe |
| HighSwitchOK | X004 | I0.4 | Chưa chạm công tắc mức rất cao |
| Auto | X005 | I0.5 | TRUE tự động, FALSE bằng tay |
| Start | X006 | I0.6 | Cho phép vận hành |
| Reset | X007 | I0.7 | Xóa trip khi đủ điều kiện |
| ManualFeed | X010 | I1.0 | Nhấn giữ cấp liệu tay |
| FeedCmd | Y000 | Q0.0 | Lệnh cấp liệu |
| SensorFault | Y001 | Q0.1 | Mất tín hiệu/ngoài dải |
| HighTrip | Y002 | Q0.2 | Trip quá đầy |
| TimeoutFault | Y003 | Q0.3 | Không tăng mức |
| LowAlarm | Y004 | Q0.4 | Cảnh báo thấp |
| HighAlarm | Y005 | Q0.5 | Cảnh báo cao |
| AlarmLamp | Y006 | Q0.6 | Báo lỗi tổng |
| RunLamp | Y007 | Q0.7 | Chỉ thị lệnh cấp liệu |
| Raw (INT) | D0 | MW10 | Giá trị đã chuẩn hóa |
| RawReal, RawSpan, Fraction | D2, D4, D6 | MD12, MD16, MD20 | Trung gian scale |
| DistanceIn, InstantLevel, Level | D8, D10, D12 | MD24, MD28, MD32 | inch, % tức thời, % lọc |
| Delta, WeightedDelta | D14, D16 | MD36, MD40 | Trung gian lọc |
| ProgressBase, RiseAmount | D18, D20 | MD44, MD48 | Giám sát mức tăng |
| Initialized, ModeChanged, PrevAuto, StartReleased, PrevReset, ResetAllowed, Healthy, Progress, MasterEnable, RunEnabled, AutoDemand | M0..M10 | M0.0..M1.2 | Trạng thái theo thứ tự |
| LowDelay, HighDelay, ProgressTimer | T0..T2 | Instance TON | 300 ms, 300 ms, 2 s |

## Hoạt động

Adapter cung cấp INT có dấu, raw 0..27648 tương ứng 4..20 mA. Dưới 4 mA phải báo raw âm hoặc SignalOK FALSE; trên dải phải báo raw > 27648 hoặc SignalOK FALSE. Không làm mất chẩn đoán do kẹp raw. Giả định 4 mA ứng với 3 inch (đầy), 20 mA ứng với 12 inch (rỗng).

- Fraction = Raw / 27648; DIV chỉ chạy khi tín hiệu hợp lệ và RawSpan > 0.
- DistanceIn = 3 + 9 × Fraction; InstantLevel = 100 × (1 - Fraction).
- Level = Level trước + 0,5 × (InstantLevel - Level trước); mẫu hợp lệ đầu tiên được gán trực tiếp. Mất tín hiệu giữ DistanceIn, InstantLevel và Level cuối.
- Auto bật dưới 25%, tự giữ đến khi vượt 75%. Manual cấp khi giữ ManualFeed và Level <= 75%, sau khi đã Start.
- LowAlarm bật dưới 25% liên tục 300 ms, nhả khi >= 37,5%. HighAlarm bật trên 75% liên tục 300 ms, nhả khi <= 62,5%. Lỗi tín hiệu giữ cảnh báo đã có và xóa thời gian chờ.
- HighTrip chốt khi InstantLevel >= 87,5% hoặc HighSwitchOK FALSE. Reset cạnh lên, chuỗi khỏe, Start và ManualFeed đã nhả, InstantLevel <= 75% mới xóa trip cao.
- Trong lúc cấp, nếu InstantLevel tăng ít nhất 2 điểm phần trăm so với ProgressBase thì cập nhật mốc và khởi động lại giám sát. Không tăng đủ trong 2 s chốt TimeoutFault. Reset cạnh lên khi khỏe và nhả nút điều khiển mới xóa lỗi.

## Trình tự/trạng thái

R01-R12 kiểm tra tín hiệu, scale, lọc, khởi tạo. R13-R18 cảnh báo. R19-R29 phát hiện đổi chế độ, điều kiện khỏe, reset, trip và giám sát tiến triển. R30-R33 MCR phần mềm, tự giữ cho phép, nhu cầu Auto và lệnh ra. R34-R38 báo đèn và lưu trạng thái scan trước.

Cold start không lưu trạng thái. Nhả Start rồi nhấn mới để cho phép chạy. Đổi chế độ hoặc mất điều kiện khỏe làm mất RunEnabled và AutoDemand. ManualFeed có thể được giữ khi nhấn Start; khi đã cho phép, cấp liệu tay chỉ chạy khi giữ nút và dưới giới hạn cao.

## An toàn

MasterEnable yêu cầu EStopOK, StopOK, OverloadOK, HighSwitchOK, tín hiệu analog khỏe, không trip, không timeout và không Reset. FeedCmd tắt cùng scan khi điều kiện không còn. Chỉ có một tải. Đèn lỗi tổng gồm SensorFault, HighTrip, TimeoutFault, mất EStopOK hoặc OverloadOK. RunLamp chỉ phản ánh lệnh, không xác nhận chuyển động thực.

Phải có mạch dừng khẩn, chống quá tải và chống tràn độc lập theo thiết kế an toàn của máy. MCR trong mẫu chỉ là logic cho phép phần mềm; không thay thế safety relay, thiết bị bảo vệ hay mạch cứng.

## Phần thiết kế thêm ngoài sách

PLC Handbook mô tả phép đo khoảng cách bằng siêu âm/laser và cấu hình kênh analog CLICK C0-04AD-1 4-20 mA, scale 3-12 inch vào DF1, so sánh khoảng cách 8 inch. Trang 36-39 giới thiệu phát hiện vật thể. Dự án bổ sung cách tính phần trăm chiều cao, adapter raw giả định, lọc, cảm biến mức rất cao, ngưỡng, hysteresis, thời gian, reset, chế độ, khóa liên động, cảnh báo và giám sát cấp liệu. Các giá trị này do thiết kế sa bàn lựa chọn.

Dựa trên mẫu G04 low_pass_filter, threshold_alarm_hysteresis, high_high_trip và level_onoff_control.

## Giả định

Chu kỳ 100 ms, hệ số lọc 0,5 mỗi scan, dải khoảng cách tuyến tính. Phần trăm là chiều cao tương đối, không phải khối lượng hay thể tích phễu côn. Bề mặt vật liệu đủ phản xạ; bụi, góc nghiêng, vùng chết và nhiễu cần kiểm tra trên thiết bị. Giám sát sử dụng mức tức thời, có thể bị ảnh hưởng bởi nhiễu. Các timer và trạng thái không retentive.

## Kiểm thử

38 rung, 26 ca, chu kỳ mô phỏng 100 ms. Đã chạy từ gốc repo:

| Lệnh | Kết quả thực tế |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json` | VALID |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only ultrasonic_hopper_level_station --no-report` | passed 50, templates 1 |
| `python tools/plc_validate.py --template ultrasonic_hopper_level_station` | ok true; 26/26 ca |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json` | 0 error, 1 warning, 7 info |
| `python tools/mutate_templates.py --group G10_textbook_projects --only ultrasonic_hopper_level_station --all --targets ".*"` | 30/31, 1 tương đương |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/program.ladder.json --out 30_templates/G10_textbook_projects/ultrasonic_hopper_level_station` | EXPORTED; SHA-256 của 4 file xuất giữ nguyên sau chuẩn hóa LF |

Mutation lần đầu 28/31. Bổ sung ca kiểm ResetAllowed khi Reset FALSE và ManualFeed trong Auto ở mức 50%, phát hiện thêm hai đột biến. Đột biến tương đương duy nhất: chỉ số 32 (r33), bỏ MasterEnable khỏi FeedCmd. R31 tính RunEnabled sau r30, bắt buộc MasterEnable cùng scan; r33 vẫn bắt buộc RunEnabled. Vì vậy bỏ tiếp điểm này không đổi FeedCmd ở mọi trạng thái hợp lệ. Giữ khóa trực tiếp để dễ đọc.

L003 r12: Initialized là cờ khởi tạo mẫu hợp lệ đầu tiên, SET chủ ý đến cold start, không retentive. L011 r08 Level (lọc), r11 Initialized (mẫu đầu), r19 PrevAuto (đổi chế độ), r21 PrevReset (cạnh reset), r24 ProgressBase (mốc), r26/r27 FeedCmd (lệnh scan trước), r31 StartReleased (nhả nút ở scan trước) đều chủ ý.

Mutation tool hiện tại chỉ bỏ lá điều kiện trong action có target/dst; không bao phủ mọi phép toán hay đầu vào TON. Các ca kiểm trực tiếp bao phủ cảnh báo, giới hạn, lỗi và thời điểm tác động. File siemens_lad.md có một ký tự en dash do exporter cố định sinh ra ở phần ghi nguồn; giữ nguyên nội dung file xuất theo quy định.

## Nguồn

- PLC Handbook `6a68d631c972`, trang PDF 36-39 (Object Detection), 40-42 (Distance Measuring).
- FX3U `42ccf0ec3a21`, trang 90-105, 185-193, 201-204, 489-492, 507-510, 519-520; analog `0c230f03bb59`, trang 98.
- S7-1200 `2858fe1bb0a9`, trang 81-95, 268-269; FX5 `31932c6bc71b`, trang 55-56, 138-140; IEC TON `63b123cc9026`, trang 40-41.

## Giới hạn

Mô hình software, địa chỉ chỉ đề xuất. Chưa compile hoặc nghiệm thu trên PLC thật. Cần hiệu chuẩn analog, chọn module và cảm biến phù hợp, đo thời gian thực và kiểm tra mạch bảo vệ.

# Điều khiển tỷ lệ pha trộn Base và Pigment

`ratio_blending_control` · GĐ 6.10 · `analog_v1` (schema 1.1) · software_checked

## Dùng cho

Sa bàn pha sơn hai dòng. Base là dòng wild do người vận hành điều chỉnh bên ngoài PLC. PLC đo Base để đặt lưu lượng Pigment, điều khiển van thường đóng bằng on/off có trễ. Dựa trên mẫu G09 `pump_station_pid_vfd` và `motor_dol_fault_hmi` về MCR logic, reset, chống tự khởi động. Tham khảo G04 `pi_controller` về vòng kín, chọn on/off để phù hợp van đóng/mở.

## Biến và ánh xạ

Các địa chỉ đều là đề xuất. FX3U dùng X/Y cơ số tám, REAL chiếm hai thanh ghi D liên tiếp. Adapter cung cấp hai lưu lượng đã scale và chất lượng đo.

| Biến | Kiểu | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|---|
| EStopOK | BOOL | X000 | I0.0 | Dừng khẩn khỏe |
| StopOK | BOOL | X001 | I0.1 | Dừng thường khỏe |
| Start | BOOL | X002 | I0.2 | Yêu cầu pha |
| Reset | BOOL | X003 | I0.3 | Xóa lỗi theo cạnh lên |
| Auto | BOOL | X004 | I0.4 | TRUE Auto |
| ManualOpen | BOOL | X005 | I0.5 | Mở van tay |
| BaseSensorOK | BOOL | X006 | I0.6 | Chất lượng đo Base |
| PigmentSensorOK | BOOL | X007 | I0.7 | Chất lượng đo Pigment |
| PigmentValve | BOOL | Y000 | Q0.0 | Van pigment thường đóng |
| Alarm | BOOL | Y001 | Q0.1 | Báo chung |
| BaseFault | BOOL | Y002 | Q0.2 | Lỗi Base |
| PigmentFault | BOOL | Y003 | Q0.3 | Lỗi Pigment |
| RatioAlarm | BOOL | Y004 | Q0.4 | Cảnh báo lệch tỷ lệ |
| BaseReady | BOOL | Y005 | Q0.5 | Base đã ổn định |
| RatioValid | BOOL | Y006 | Q0.6 | Tỷ lệ đo có giá trị |
| Trip | BOOL | M0 | M0.0 | Chốt lỗi |
| MasterEnable | BOOL | M1 | M0.1 | MCR logic |
| RunRequest | BOOL | M2 | M0.2 | Yêu cầu chạy tự giữ |
| Armed | BOOL | M3 | M0.3 | Đã nhả Start |
| PrevReset | BOOL | M4 | M0.4 | Reset scan trước |
| ResetAllowed | BOOL | M5 | M0.5 | Cạnh reset hợp lệ |
| BaseFlowOK | BOOL | M6 | M0.6 | Base hợp lệ và > 5 |
| PigmentPermit | BOOL | M7 | M0.7 | Liên động van |
| AutoValve | BOOL | M8 | M1.0 | Lệnh on/off Auto |
| Deviation | BOOL | M9 | M1.1 | Lệch tỷ lệ |
| BaseTimer | TON | T0 | DB instance | 3 s |
| RatioTimer | TON | T1 | DB instance | 10 s |
| BaseFlow | REAL | D0 | MD20 | Base đo, L/phút |
| PigmentFlow | REAL | D2 | MD24 | Pigment đo, L/phút |
| RatioRequest | REAL | D4 | MD28 | Tỷ lệ đặt tay |
| RatioSet | REAL | D6 | MD32 | Tỷ lệ đã kẹp |
| PigmentSP | REAL | D8 | MD36 | SP Pigment, L/phút |
| ActualRatio | REAL | D10 | MD40 | Tỷ lệ thực |
| LowFlow | REAL | D12 | MD44 | Ngưỡng mở |
| HighFlow | REAL | D14 | MD48 | Ngưỡng đóng |
| LowRatio | REAL | D16 | MD52 | Biên dưới tỷ lệ |
| HighRatio | REAL | D18 | MD56 | Biên trên tỷ lệ |

## Hoạt động

- Base đo 0..100 L/phút; Pigment đo 0..60 L/phút. Bit chất lượng FALSE hoặc ngoài dải làm lỗi tương ứng.
- Khi RatioValid, RatioSet = kẹp RatioRequest trong 0,125..0,5; PigmentSP = kẹp (RatioSet × BaseFlow) trong 0..30 L/phút. Khi không hợp lệ, RatioSet về 0,125, SP và ActualRatio về 0.
- ActualRatio = PigmentFlow / BaseFlow. EN của DIV là RatioValid AND BaseFlow > 0, chỉ TRUE khi Base hợp lệ > 5 L/phút và Pigment hợp lệ. HMI dùng RatioValid để phân biệt số 0 thật và số 0 thay thế.
- Auto mở khi PV < SP - 0,5 L/phút, giữ mở khi PV < SP + 0,5 L/phút và đóng khi đạt biên trên. ManualOpen điều khiển van ở Manual với cùng liên động.
- Khi có PigmentPermit, tỷ lệ thực ngoài RatioSet ± 0,0625 liên tục 10 s làm RatioAlarm. Cảnh báo tự hết khi điều kiện hết; dùng cả Auto và Manual. Khi SP bị kẹp, tỷ lệ yêu cầu có thể không đạt và cảnh báo vẫn hữu ích.

## Trình tự/trạng thái

1. Rung 1-9: phát hiện lỗi, reset cạnh lên khi khỏe và Start đã nhả; SET Trip ưu tiên, MCR, tự giữ RunRequest và chống khởi động lại khi giữ Start.
2. Rung 10-14: khi RunRequest và Base > 5 liên tục 3 s, BaseReady và PigmentPermit cho phép van. Base mất làm van tắt cùng scan; Base trở lại phải xác nhận lại đủ 3 s.
3. Rung 15-27: tính tỷ lệ, SP, tỷ lệ thực và chọn lệnh van.
4. Rung 28-33: so sánh tỷ lệ, TON cảnh báo và đèn chung Trip OR RatioAlarm.

## An toàn

StopOK hoặc EStopOK FALSE làm mất MCR; lỗi một trong hai cảm biến cũng làm mất MCR và chốt Trip. Reset chỉ hợp lệ khi EStopOK, StopOK và cả hai cảm biến khỏe, Start đã nhả. Sau reset phải yêu cầu chạy lại. Cold start không retentive; giữ Start từ trước không làm chạy. Dừng khẩn, bảo vệ và cắt năng lượng thực tế phải dùng mạch cứng độc lập, van có trạng thái mất điện đóng. MCR trong mẫu chỉ là logic học tập.

## Phần thiết kế thêm ngoài sách

Các ngưỡng 5 L/phút, 3 s, 10 s, giới hạn tỷ lệ 0,125..0,5, SP tối đa 30, dung sai ±0,0625, hysteresis ±0,5 L/phút, Auto/Manual, chốt Trip, chất lượng đo, reset, đèn và thời gian scan là lựa chọn thiết kế sa bàn. Sách trình bày nguyên lý nhân wild flow với tỷ lệ, phép chia để đo tỷ lệ và ví dụ pha sơn. Mục 31.4 mô tả relation control (quan hệ có phần cộng/trừ), mục 31.5 tham khảo feedforward.

## Giả định

Scan 100 ms, REAL hữu hạn. Adapter chuyển 4-20 mA thành L/phút theo cấu hình module và phát hiện lỗi đường đo. Không cố định dải raw khi chưa chọn module. Không có điều khiển Base, tổng lượng pha hoặc mô hình động lực học van. Timer mô hình bắt đầu tại t=0 khi IN TRUE, đạt 3 s sau 31 scan và 10 s sau 101 scan liên tục.

## Kiểm thử

Đã kiểm thử 33 rung, 20 ca, 20 invariants trên mô hình ST-subset và FX3U IL-subset.

| Lệnh (tại gốc repo) | Kết quả |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json --out 30_templates/G10_textbook_projects/ratio_blending_control` | EXPORTED; 4 file có SHA256 giống nhau sau khi xuất lại và chuẩn hóa LF |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only ratio_blending_control --no-report` | 47 kiểm tra đạt, 1 mẫu |
| `python tools/plc_validate.py --template ratio_blending_control` | ok true, 20/20 ca đạt |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/ratio_blending_control/program.ladder.json` | 0 error, 0 warning, 2 info |
| `python tools/mutate_templates.py --group G10_textbook_projects --only ratio_blending_control --all --targets ".*"` | 25/26 đột biến bị phát hiện, 1 tương đương |

L011 ở r03 đọc PrevReset của scan trước để bắt cạnh lên; r07 đọc Armed của scan trước để yêu cầu nhả Start trước khi chạy. Đây là hành vi chủ đích.

Đột biến vòng đầu 24/26. Bổ sung ca Reset khi Pigment còn lỗi để bắt trường hợp bỏ tiếp điểm /PigmentFault tại r03. Vòng cuối còn đúng đột biến `5:coil MasterEnable -EStopOK` (r06, chỉ số tool bắt đầu từ 0). R05 đã SET Trip trong cùng scan khi EStopOK FALSE trước r06, nên tiếp điểm /Trip tại r06 luôn làm MasterEnable FALSE trong trường hợp này. Nếu EStopOK TRUE, bỏ tiếp điểm EStopOK không đổi kết quả. Hai chương trình tương đương theo thứ tự scan; giữ tiếp điểm để thể hiện rõ liên động.

Tất cả file UTF-8 không BOM, LF. Riêng dòng 145 của siemens_lad.md có một ký tự gạch dài do exporter tự sinh trong số trang PDF. Giữ nguyên nội dung sinh tự động theo yêu cầu không sửa file xuất.


## Nguồn

- `22256a8f4e25`, Lessons In Industrial Instrumentation v2.33, PDF 2541-2549 (31.3), 2549-2551 (31.4), 2551-2570 (31.5 tham khảo), CC BY.
- `42ccf0ec3a21`, Mitsubishi FX3U: PDF 90-105, 133-134, 185-204, 489-492, 507-510, 827, 867.
- `2858fe1bb0a9`, S7-1200: PDF 81-95, 196-220, 227-229.
- `31932c6bc71b`, FX5: PDF 55-56, 138-140.
- `63b123cc9026`, IEC: PDF 40-41 (TON).

## Giới hạn

Mô phỏng phần mềm ST/FX3U IL và kiểm tra cấu trúc PLCopen XML. Cần cấu hình module, xác nhận dây, thời gian scan, tải van, kiểm tra IDE và sa bàn thật trước khi sử dụng.

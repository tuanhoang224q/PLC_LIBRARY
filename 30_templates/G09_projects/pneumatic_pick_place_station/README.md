# Trạm gắp đặt và phân loại khí nén

`pneumatic_pick_place_station` · GĐ 6.9 · `analog_v1` (IR 1.1)

## Dùng cho

Mẫu học tập/sa bàn gắp phôi từ vị trí lấy sang khay, phân loại phôi tốt và loại bằng cơ cấu đẩy. Dựa trên mẫu G03 `pneumatic_sequence` (bước one-hot) và G08 `pump_duty_standby` (khóa lỗi, giám sát, cạnh Reset). Thiết kế lại từ mô tả chức năng và I/O của `Project_04_Pneumatic_Pick_and_Place` (MIT). Nguồn chỉnh sửa là `program.ladder.json`; bốn định dạng xuất sinh tự động.

## Biến và ánh xạ

| Biến BOOL | FX3U | S7-1200 | Ý nghĩa |
| --- | --- | --- | --- |
| EStopOK | X000 | I0.0 | TRUE khi mạch dừng khẩn khỏe |
| StopOK | X001 | I0.1 | TRUE khi nút dừng thường nhả |
| StartPB | X002 | I0.2 | Nút bắt đầu |
| ResetPB | X003 | I0.3 | Nút xác nhận lỗi |
| AutoMode | X004 | I0.4 | TRUE Auto, FALSE chu kỳ đơn |
| PartPresent | X005 | I0.5 | Có phôi |
| PartType | X006 | I0.6 | TRUE phôi tốt |
| XHome | X007 | I0.7 | X về gốc |
| XExtended | X010 | I1.0 | X tới vị trí đặt |
| ZUp | X011 | I1.1 | Z lên |
| ZDown | X012 | I1.2 | Z xuống |
| GripOpen | X013 | I1.3 | Kẹp mở |
| GripClosed | X014 | I1.4 | Kẹp đóng |
| RejectHome | X015 | I1.5 | Đẩy loại về gốc |
| RejectExtended | X016 | I1.6 | Đẩy loại ra |
| TrayFull | X017 | I1.7 | Khay đầy |
| PressureOK | X020 | I2.0 | Áp khí khỏe (bổ sung) |
| XExtend | Y000 | Q0.0 | Lệnh X ra |
| XRetract | Y001 | Q0.1 | Lệnh X về |
| ZValveDown | Y002 | Q0.2 | Lệnh Z xuống |
| ZValveUp | Y003 | Q0.3 | Lệnh Z lên |
| GripValveClose | Y004 | Q0.4 | Lệnh đóng kẹp |
| GripValveOpen | Y005 | Q0.5 | Lệnh mở kẹp |
| RejectExtend | Y006 | Q0.6 | Lệnh đẩy loại |
| RunLamp | Y007 | Q0.7 | Đèn chu trình hoạt động |
| StopLamp | Y010 | Q1.0 | Đèn Idle |
| Alarm | Y011 | Q1.1 | Lỗi tự giữ |
| AutoLamp | Y012 | Q1.2 | Đèn chọn Auto |
| Beep | Y013 | Q1.3 | Xung báo hoàn thành một scan |

Ánh xạ nội bộ S7 giữ địa chỉ tương đương bản gốc khi có, bổ sung vùng M10 trở lên cho thiết kế mới. X/Y FX dùng cơ số tám.

| Biến | FX3U | S7-1200 đề xuất |
| --- | --- | --- |
| MasterEnable, CycleActive, StopReq | M25, M29, M26 | M0.0, M0.1, M0.2 |
| Timeout, SensorFault, TrayFault | M21, M20, M22 | M0.4, M0.5, M0.6 |
| RunAuto, PartGood, Home | M27, M28, M19 | M10.0, M1.1, M1.3 |
| Idle tới WaitClear (14 bước theo bảng dưới) | M0 tới M13 | M20.0 tới M21.5 |
| Initialized, StartPrev, ResetPrev, StartPulse, ResetPulse | M14 tới M18 | M22.0 tới M22.4 |
| RawFault, ResetAllowed | M23, M24 | M22.5, M22.6 |
| GoStart tới GoRearm (18 bit theo thứ tự IR) | M30 tới M47 | M23.0 tới M25.1 |
| T_PickDown tới T_RetractReject | T0 tới T9 | 10 instance TON IEC riêng |
| T_CloseDwell, T_OpenDwell, T_RejectDwell | T10, T11, T12 | 3 instance TON IEC riêng |
| TotalCount, GoodCount, RejectCount (DINT) | D0, D2, D4 (mỗi biến 2 word) | DB bộ đếm, 3 tag DINT |

## Hoạt động

Cold start đưa trạng thái về Idle, bộ đếm về 0. Cạnh Start được chấp nhận sau scan khởi tạo với Home, StopOK và MasterEnable khỏe. Home = XHome AND ZUp AND GripOpen AND RejectHome. Người vận hành phục hồi cơ khí an toàn rồi xác nhận Home; mẫu không tự chạy về gốc.

Chọn chu kỳ đơn hoặc Auto lúc Start. Auto đợi phôi, chạy từng phôi và đợi PartPresent tắt trước khi nhận phôi mới. Stop thường hoặc đổi Auto sang chu kỳ đơn chốt yêu cầu dừng cuối chu kỳ; khi chờ phôi hoặc chờ phôi rời thì về Idle ngay. Đổi từ đơn sang Auto không kéo dài chu kỳ đã bắt đầu. Cần cạnh Start mới để chạy tiếp.

PartType được chốt vào PartGood khi nhận phôi. Phôi tốt hoàn thành sau khi X về gốc; phôi loại chạy thêm cơ cấu đẩy. Complete kéo dài một scan và tăng TotalCount cùng bộ đếm loại tương ứng. Ba bộ đếm DINT bão hòa 32767, không lưu qua cold start.

## Trình tự/trạng thái

| Bước | Lệnh chính | Điều kiện tiếp |
| --- | --- | --- |
| Idle | Tất cả van OFF | Start hợp lệ |
| WaitPart | Chờ phôi | Có phôi, Home, chưa yêu cầu dừng |
| PickDown | Z xuống ở X gốc, kẹp mở | ZDown |
| CloseGrip | Đóng kẹp | GripClosed ổn định 300 ms |
| Lift | Z lên, kẹp đóng | ZUp |
| Traverse | X ra khi Z lên và kẹp đóng | XExtended |
| PlaceDown | Z xuống tại vị trí đặt | ZDown |
| OpenGrip | Mở kẹp | GripOpen ổn định 300 ms |
| Raise | Z lên, kẹp mở | ZUp |
| ReturnX | X về gốc khi Z lên | XHome; rẽ theo PartGood |
| PushReject | Đẩy loại ra | RejectExtended |
| RetractReject | Van đẩy OFF, lò xo hồi | RejectHome ổn định 1 s |
| Complete | Xung Beep, đếm | Idle hoặc WaitClear |
| WaitClear | Chờ phôi rời | PartPresent FALSE, Home, chưa yêu cầu dừng |

Mỗi chuyển động cần cảm biến đích và điều kiện vị trí phụ ghi trong IR. Mười TON riêng giám sát bước 8 s (T0 tới T9), kể cả thời gian ổn định. Timer được gọi trước khi chốt điều kiện chuyển; mỗi scan tối đa một lần chuyển trạng thái từ các bit Go tính trước SET/RST.

## An toàn

EStopOK FALSE, PressureOK FALSE, cặp cảm biến đối nghịch cùng TRUE, timeout hoặc khay đầy với phôi tốt chốt Alarm, hủy chu trình về Idle và cắt cả bảy lệnh van trong scan phát hiện. Mất Home khi WaitPart, WaitClear hoặc Complete cũng báo lỗi. Reset cần cạnh mới, Idle, Home, StopOK, Start nhả, hết lỗi hiện hành và khay trống. Hết lỗi không tự chạy.

Ba cặp cuộn đối nghịch có tiếp điểm khóa chéo riêng và điều kiện bước loại trừ. Mạch cứng dừng khẩn, liên động cuộn van, chống rơi và cách ly năng lượng phải độc lập PLC. Mẫu không phải chức năng an toàn được chứng nhận.

## Khác bản gốc

- Chuyển sang one-hot với Idle và chốt trước điều kiện chuyển; lỗi ưu tiên hơn chuyển bước.
- Bổ sung PressureOK và kiểm tra cảm biến đối nghịch; Reset cần Home, hết lỗi và cạnh mới.
- Bản nguồn mô tả Auto/Manual nhưng trình tự Auto là phần được đặc tả; mẫu dùng chu kỳ đơn/Auto, không cung cấp jog.
- Bản nguồn dùng van 5/2 hai cuộn; mẫu giả định van 5/3 trung vị khóa cho X/Z/kẹp và van đơn hồi lò xo cho đẩy loại.
- Dùng bộ đếm DINT để kiểm chứng giá trị từng sản phẩm qua hai mô hình phần mềm.

## Giả định

Van hai cuộn 5/3 về trung vị khi OFF. Trung vị khóa không bảo đảm giữ tải khi rò khí hoặc mất áp. Z cần chống rơi độc lập và kẹp cần cơ cấu giữ vật độc lập với khí nén, được đánh giá theo tải thực tế. Van đơn đẩy loại hồi lò xo khi mất lệnh nếu cơ khí không kẹt. Người vận hành phục hồi an toàn trước khi Reset. Phản hồi và PartType phải phù hợp vị trí phôi; 100 ms là scan mô phỏng lý tưởng.

## Kiểm thử

```powershell
python tools/ladder_ir.py validate 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json
python tools/ladder_ir.py export 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json --out 30_templates/G09_projects/pneumatic_pick_place_station
python tools/evaluate_templates.py --group G09_projects --only pneumatic_pick_place_station --no-report
python tools/plc_validate.py --template pneumatic_pick_place_station
python tools/plc_lint.py 30_templates/G09_projects/pneumatic_pick_place_station/program.ladder.json
python tools/mutate_templates.py --group G09_projects --only pneumatic_pick_place_station --all --targets ".*"
```

Kết quả S43 (Claude đo lại): validate VALID; evaluate đạt (81 ca); plc_validate ok; lint 0 error, 0 warning; XSD PASS; đột biến **154/172**. Cả 18 đột biến lọt đều tương đương:

- r046 bỏ GripClosed, r050 bỏ GripOpen, r055 bỏ RejectHome: T_CloseDwell/T_OpenDwell/T_RejectDwell (r018–r020) đã có chính cảm biến đó trong đầu vào và chạy trước, nên Q tắt ngay trong cùng scan.
- r044 và r059 bỏ Home: WaitPart/WaitClear mà mất Home thì r007 bật SensorFault, kéo theo Alarm và MasterEnable FALSE. r028 xoá bước trước khi tới rung chuyển bước.
- r105–r111 bỏ MasterEnable hoặc khoá chéo van đối nghịch: Alarm đã xoá mọi bước. Các bước one-hot loại trừ nhau. Khoá chéo và MasterEnable được giữ ngay tại coil van theo quy ước tải loại trừ nhau.

## Nguồn

- `6c11a7ce365e`, trang PDF 1, 3, 5, 7: dự án nguồn, I/O, trình tự và đèn báo (MIT).
- `42ccf0ec3a21`, trang 90-109, 185-204, 216-217, 251-253, 273-276, 656-657: thiết bị, timer, tiếp điểm, SET/RST, chuyển số, cộng và so sánh FX3U.
- `31932c6bc71b`, trang 55-56, 230-231: lệnh đầu ra và DADD FX5.
- `2858fe1bb0a9`, trang 82, 201-206, 214, 219-220: vùng nhớ, TON, so sánh và ADD S7-1200.
- `63b123cc9026`, trang 26, 40-41: ADD và TON IEC.

## Giới hạn

Không kiểm tra lực kẹp, rò khí, tải rơi, cảm biến kẹt ở mức hợp lệ, thời gian vật lý hoặc hành trình cơ khí bằng mô phỏng. Chưa import/build IDE và chưa chạy PLC thật. Xem `vendor_project.md` để chuyển đổi theo hãng.

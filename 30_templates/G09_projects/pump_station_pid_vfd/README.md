# Trạm bơm áp suất PI và VFD

`pump_station_pid_vfd` · GĐ 6.9 · `analog_v1` (schema 1.1) · `software_checked`

## Dùng cho

Sa bàn một bơm tăng áp, điều khiển VFD ở Auto hoặc Manual, có MCR logic, liên động và báo lỗi tự giữ. Thiết kế 44 rung, dựa trên mẫu G04 `scale_4_20ma`, `pi_controller`, G06 `vfd_setpoint_ramp` và adapter VFD, G08 `pump_duty_standby` (khóa lỗi, reset, giám sát feedback), G03 `drilling_station` (dừng ưu tiên và chống tự khởi động). Mô tả chức năng lấy từ Project_05_Pump_Station_with_PID_Pressure_Control_and_VFD (MIT).

## Biến và ánh xạ

Các địa chỉ Siemens I/Q kế thừa bảng I/O nguồn (chuyển từ OpenPLC), MD20 và IW64/QW64 là ví dụ của nguồn. M0.0..M1.1 là đề xuất cho trạng thái nội bộ. DB/HMI/adapter là tag tượng trưng; không cấp trùng vùng nhớ. FX3U X/Y theo cơ số tám; REAL chiếm hai D liên tiếp. Y002..Y005 có thể dùng cho đèn sa bàn hoặc giám sát. Adapter phải đảo đúng tín hiệu DrvFault trước khi vào logic, kể cả khi dùng X005. Địa chỉ và cực tính thực cần xác nhận.

| Biến | Kiểu | FX3U | S7-1200 (đề xuất) | Ý nghĩa |
|---|---|---|---|---|
| `EStopOK` | BOOL | `X000` | I0.0 | Dừng khẩn NC, TRUE khi khỏe |
| `Reset` | BOOL | `X001` | I0.1 | Nút xác nhận lỗi, cạnh lên |
| `Auto` | BOOL | `X002` | I0.2 | TRUE Auto, FALSE Manual |
| `OverloadOK` | BOOL | `X003` | I0.4 | Quá tải bơm NC |
| `DrvRunning` | BOOL | `X004` | I1.0 | Phản hồi VFD chạy |
| `DrvFault` | BOOL | `X005` | NOT I1.1 | Lỗi VFD TRUE; đảo tiếp điểm NC |
| `SumpOK` | BOOL | `X006` | I1.2 | Mức nước đủ, NC |
| `Start` | BOOL | `X007` | I1.3 | Nút chạy cho cả hai chế độ |
| `StopOK` | BOOL | `X010` | I1.4 | Nút dừng NC |
| `HighSwitchOK` | BOOL | `X011` | I1.7 | Công tắc áp cao độc lập, NC |
| `CommOK` | BOOL | `X012` | DB adapter | Truyền thông/adapter khỏe |
| `DrvRun` | BOOL | `Y000` | Q0.2 | Lệnh cho phép VFD chạy |
| `Alarm` | BOOL | `Y001` | Q0.6 | Báo lỗi chung |
| `SensorFault` | BOOL | `Y002` | DB | Raw ngoài miền hợp lệ |
| `HighTrip` | BOOL | `Y003` | DB | Khóa áp cao tự giữ |
| `LowTrip` | BOOL | `Y004` | DB | Khóa áp thấp tự giữ |
| `FaultTrip` | BOOL | `Y005` | DB | Khóa lỗi nguồn, VFD, quá tải hoặc cảm biến |
| `HealthyBase` | BOOL | `M0` | M0.0 | Tổng hợp điều kiện khỏe |
| `ResetAllowed` | BOOL | `M1` | M0.1 | Cạnh Reset hợp lệ |
| `PrevReset` | BOOL | `M2` | M0.2 | Reset scan trước |
| `HighCause` | BOOL | `M3` | M0.3 | Nguyên nhân áp cao hiện tại |
| `HighReset` | BOOL | `M4` | M0.4 | Điều kiện xóa khóa áp cao |
| `FaultCause` | BOOL | `M5` | M0.5 | Nguyên nhân lỗi hiện tại |
| `MasterEnable` | BOOL | `M6` | M0.6 | MCR logic |
| `Armed` | BOOL | `M7` | M0.7 | Cho phép cạnh Start tiếp theo |
| `Sample` | BOOL | `M8` | M1.0 | Xung mẫu PI |
| `Integrate` | BOOL | `M9` | M1.1 | Cho phép cập nhật tích phân |
| `FeedbackTimer` | TON | `T0` | DB instance | Giám sát phản hồi 1 s |
| `LowTimer` | TON | `T1` | DB instance | Áp thấp 10 s |
| `TickTimer` | TON | `T2` | DB instance | TON tạo nhịp PI |
| `Raw` | INT | `D0` | IW64 | Raw INT 0..27648 sau chuẩn hóa module |
| `ManualRef` | INT | `D1` | DB HMI | Đặt tay, 0,01 Hz |
| `FreqRef` | INT | `D2` | DB adapter | Lệnh tần số, 0,01 Hz; adapter đưa ra QW64 nếu dùng AO |
| `TargetRef` | INT | `D3` | DB | Đích trước dốc, 0,01 Hz |
| `RampDelta` | INT | `D4` | DB | Sai lệch đích và lệnh scan trước |
| `RawReal` | REAL | `D6` | DB | Raw đổi REAL |
| `RawSpan` | REAL | `D8` | DB | Mẫu số cố định 27648 |
| `Normalized` | REAL | `D10` | DB | Raw chia RawSpan |
| `Pressure` | REAL | `D12` | MD20 | Áp suất bar |
| `Error` | REAL | `D14` | DB | Sai số SP - PV |
| `P` | REAL | `D16` | DB | Thành phần tỷ lệ |
| `I` | REAL | `D18` | DB | Thành phần tích phân |
| `Sum` | REAL | `D20` | DB | Tổng trước tích phân |
| `DeltaI` | REAL | `D22` | DB | Bước tích phân |
| `TargetHz` | REAL | `D24` | DB | Đích REAL, Hz |
| `ManualReal` | REAL | `D26` | DB | Lệnh tay đổi REAL |
| `Scaled` | REAL | `D28` | DB | Đích Auto nhân 100 |

## Hoạt động

| Tham số | Giá trị |
|---|---|
| Cảm biến | 4-20 mA = 0..27648 raw = 0..16 bar |
| SP | 6 bar |
| Kp, KiTs | 8 Hz/bar, 1 Hz/bar mỗi mẫu |
| Tần số chạy | 10..50 Hz, FreqRef 1000..5000 |
| Dốc | 200 đơn vị (2 Hz) mỗi scan, tương ứng 20 Hz/s ở scan 100 ms |
| Áp cao | Trip >= 12 bar, cho reset <= 11,5 bar |
| Áp thấp | < 4 bar liên tục 10 s khi có lệnh và phản hồi chạy |
| Feedback | Mất phản hồi chạy liên tục 1 s |
| Scan | 100 ms, TON lấy mẫu PT 100 ms, xung lặp 300 ms theo mô hình |

Scale: Pressure = (REAL(Raw) / RawSpan) * 16. Raw ngoài [0, 27648] làm SensorFault TRUE, giữ giá trị PV cuối cùng để chẩn đoán và khóa bơm. r3 có EN kiểm tra RawSpan > 0 cùng raw hợp lệ. RawSpan là hằng cấu hình nội bộ không ghi trong runtime.

Auto: Error = 6 - Pressure; P = 8 * Error. Tại Sample, tính Sum = P + I. Chỉ cập nhật I += Error khi Error > 0 và Sum < 50, hoặc Error < 0 và Sum > 10. Sau đó kẹp P + I về 10..50 Hz. Đây là PI rời rạc minh họa với tích phân có điều kiện chống windup. TickTimer tự reset một scan sau Q; với scan lý tưởng 100 ms, mẫu đầu ở scan chạy thứ hai, tiếp theo mỗi ba scan.

Manual: kẹp ManualRef nguyên trong [1000, 5000], đổi sang Hz, tracking I = TargetHz - P. Khi đổi Auto, giữ đích cũ tới nhịp PI kế tiếp (sai số lượng tử hóa tối đa khoảng 0,01 Hz do REAL -> INT). Dốc bám đích mỗi scan. Khi khởi động lệnh nhảy lên tối thiểu 10 Hz; sau đó tăng/giảm tối đa 2 Hz mỗi scan. Khi mất điều kiện chạy, DrvRun FALSE và FreqRef = 0 ngay, không đợi dốc.

## Trình tự và trạng thái

- r1-r8: kiểm tra raw, scale, tổng hợp điều kiện khỏe, gọi timer từ lệnh scan trước và xác định cạnh reset.
- r9-r16: chốt áp cao, áp thấp, lỗi tổng hợp; tính Alarm và MasterEnable.
- r17-r21: lệnh chạy tự giữ khi MasterEnable, Reset không tác động; chỉ Start mới sau khi nhả Start trong trạng thái khỏe mới được phép chạy. Nhớ Reset và phát xung lấy mẫu.
- r22-r38: sai số, PI, tracking Manual, giới hạn và chuyển đổi đích.
- r39-r44: tính dốc từ FreqRef scan trước, kẹp khởi động và xóa lệnh khi dừng.

Cold start không giữ trạng thái. Khi thiếu tín hiệu khỏe ngay scan đầu, có thể chốt HighTrip/FaultTrip; sau khi đủ tín hiệu, nhả Start và dùng cạnh Reset mới. Stop hoặc EStop không tự tạo trip nếu mọi lỗi khác đều khỏe, nhưng luôn hủy phiên chạy. Reset trong lúc chạy làm dừng; chỉ cạnh Reset ở scan đã dừng và Start nhả mới được chấp nhận. Nếu nguyên nhân còn tồn tại, trip có ưu tiên giữ. Khi xóa lỗi áp thấp, PV có thể vẫn thấp nếu bơm đã dừng và SumpOK khỏe; lần Start sau phải qua giám sát đầy đủ.

## An toàn

- Mất MasterEnable, StopOK hoặc EStopOK: DrvRun FALSE, FreqRef = 0 cùng scan ở cả hai chế độ.
- Không tự chạy lại khi nhả dừng, phục hồi truyền thông hoặc reset. Phải nhả Start và tạo yêu cầu chạy mới.
- Áp cao hoặc công tắc high-high tác động: HighTrip tự giữ, chỉ xóa khi áp <= 11,5 bar và Reset hợp lệ. Áp thấp/chạy khô có trễ khi bơm được xác nhận chạy. SumpOK mất thì khóa ngay.
- Feedback, quá tải, lỗi VFD, lỗi raw hoặc CommOK mất đều khóa lỗi. Khi dừng, xóa tích phân và đích Hz. Timer không lưu.
- MCR ở đây là cổng logic MasterEnable, dùng cho sa bàn. E-Stop, quá tải, chống chạy khô, áp cao và ngắt năng lượng phải có mạch cứng độc lập phù hợp thiết bị; tín hiệu PLC chỉ giám sát. Adapter phải ưu tiên STOP và có cơ chế mất truyền thông về trạng thái an toàn.

## Khác bản gốc

Nguồn là trạm hai bơm với P1 VFD, P2 DOL dự phòng, flow/van và tổng thời gian. Mẫu này chọn một bơm VFD theo phạm vi S43, bỏ P2, duty swap, flow, van, tổng thời gian và Test Mode bypass. Dùng cùng nút Start/Stop trong Auto/Manual; không bypass bảo vệ. PI tự thiết kế lại, tần số lệnh theo 0,01 Hz thay cho phần trăm AO. Đưa việc mã hóa AO hoặc truyền thông vào adapter. Thêm kiểm tra raw, chống tự khởi động, reset theo cạnh, trip áp cao/thấp tự giữ, giới hạn và dốc. Không sao chép Ladder gốc.

## Giả định

- Adapter chuẩn hóa raw 4-20 mA vào miền đã nêu và không che mất lỗi ngoài dải. Nếu module kẹp raw, phải dùng bit chẩn đoán module ở tầng adapter để đưa lỗi về logic.
- DrvRunning là feedback thật hoặc giả lập bên ngoài; DrvFault TRUE khi lỗi; StopOK, EStopOK, OverloadOK, SumpOK, HighSwitchOK, CommOK TRUE khi khỏe.
- RawSpan cố định dương; các biến không retentive. Giữ một task tuần hoàn và thứ tự rung.
- Tần số 10..50 Hz, gain, SP và thời gian là thông số minh họa. Hiệu chỉnh theo bơm, hệ thống nước và thời gian khởi động thật.

## Kiểm thử

Từ gốc repo:

```powershell
python tools/ladder_ir.py export 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json --out 30_templates/G09_projects/pump_station_pid_vfd
python tools/ladder_ir.py validate 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json
python tools/evaluate_templates.py --group G09_projects --only pump_station_pid_vfd --no-report
python tools/plc_validate.py --template pump_station_pid_vfd
python tools/plc_lint.py 30_templates/G09_projects/pump_station_pid_vfd/program.ladder.json
python tools/mutate_templates.py --group G09_projects --only pump_station_pid_vfd --all --targets ".*"
```

- Schema: VALID; evaluate: 51 checks đạt; plc_validate: ok true, 19/19 ca, 20 invariant.
- Lint: 0 error, 0 warning, 5 info L011 do cố ý dùng trạng thái scan trước.
- Mutation: 29/30, một đột biến tương đương cuối scan (r42 bỏ DrvRun, r44 luôn xóa FreqRef khi dừng). Không tính crash là đạt.

## Nguồn

- Project_05, doc_id `9d6386c3bf57`, trang PDF 1, 3, 5, 7; README và giấy phép MIT trong kho nguồn.
- FX3U `42ccf0ec3a21`: trang 90-105, 133-134 (thiết bị, timer, D); 185-193, 201-204 (logic); 273-282 (số học); 338-339, 489-492, 507-510, 519-520 (REAL); 656-657, 663-665 (so sánh, LIMIT); 478-481 (FNC88 PID).
- Siemens `2858fe1bb0a9`, trang 81-95, 268-269 (vùng nhớ, kiểu dữ liệu, scale); `8a53125452ab`, trang 245-261 (PID_Compact).
- IEC TON `63b123cc9026`, trang 40-41; FX5 `31932c6bc71b`, trang 55-56, 138-140. Chi tiết xem [vendor_project.md](vendor_project.md).

## Giới hạn

Đã kiểm chứng mô hình ST-subset và FX3U IL-subset trong kho với scan lý tưởng. Chưa import/compile GX Works, TIA Portal, CODESYS hoặc thử PLC/VFD thực. Trên thiết bị thật nên dùng PID_Compact (S7-1200) hoặc FNC88 PID (FX3U) khi thích hợp, có task lấy mẫu xác định, tuning và giới hạn độc lập; cần kiểm tra hỗ trợ CPU/firmware. Mẫu không mô hình hóa thủy lực, quán tính bơm, đặc tuyến cảm biến, tần số thực hoặc phản hồi cơ khí. Không dùng làm mạch an toàn thật.

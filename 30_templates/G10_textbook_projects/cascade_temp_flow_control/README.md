# Điều khiển cascade nhiệt độ và lưu lượng

`cascade_temp_flow_control` · GĐ 6.10 · `analog_v1` (schema 1.1) · `software_checked`

## Dùng cho

Sa bàn trao đổi nhiệt nước nóng: nhiệt độ là PV chính, lưu lượng nước nóng là PV phụ, van điều tiết là cơ cấu chấp hành. Dựa trên mẫu G04 `pi_controller` (PI rời rạc và tracking), G09 `pump_station_pid_vfd` (MCR, khóa lỗi và chống tự khởi động). Theo giáo trình, vòng phụ phải có động học nhanh hơn vòng chính và được chỉnh định trước.

## Biến và ánh xạ

Địa chỉ FX3U và S7-1200 đều là đề xuất. X/Y cơ số tám; DINT chiếm hai D liên tiếp. DB tượng trưng, không gán trùng vùng nhớ. Tín hiệu số khỏe TRUE. Hai raw là ảnh adapter chuẩn hóa, không phải giá trị raw mặc định của module cụ thể.

| Biến | Kiểu | FX3U | S7-1200 (đề xuất) | Ý nghĩa |
|---|---|---|---|---|
| EStopOK | BOOL | X000 | I0.0 | Dừng khẩn khỏe |
| StopOK | BOOL | X001 | I0.1 | Dừng thường khỏe |
| Start | BOOL | X002 | I0.2 | Nút khởi động |
| Reset | BOOL | X003 | I0.3 | Nút xác nhận lỗi |
| ManualApply | BOOL | X004 | I0.4 | Cạnh áp dụng lệnh tay |
| TempRaw | DINT | D0 | DB TempRaw | Dòng nhiệt độ, µA |
| FlowRaw | DINT | D2 | DB FlowRaw | Dòng lưu lượng, µA |
| Mode | DINT | D4 | DB Mode | 0 Manual, 1 Local, 2 Cascade |
| TempSet | DINT | D6 | DB TempSet | SP nhiệt độ, °C |
| LocalSet | DINT | D8 | DB LocalSet | SP lưu lượng tại chỗ |
| ManualValve | DINT | D10 | DB ManualValve | Lệnh van tay, % |
| SafeValve | DINT | D12 | DB SafeValve | Lệnh van dự phòng, % |
| TempFault | BOOL | Y000 | Q0.0 | Lỗi raw nhiệt độ |
| FlowFault | BOOL | Y001 | Q0.1 | Lỗi raw lưu lượng |
| SensorFault | BOOL | Y002 | Q0.2 | Tổng lỗi cảm biến |
| FaultTrip | BOOL | Y003 | Q0.3 | Lỗi cảm biến hoặc mode tự giữ |
| HighTrip | BOOL | Y004 | Q0.4 | Trip nhiệt độ cao-cao tự giữ |
| Alarm | BOOL | Y005 | Q0.5 | Tổng báo lỗi |
| Run | BOOL | Y006 | Q0.6 | Phiên chạy |
| FlowWarning | BOOL | Y007 | Q0.7 | Cảnh báo thiếu lưu lượng |
| FaultCause | BOOL | M0 | M0.0 | Nguyên nhân lỗi hiện tại |
| HighCause | BOOL | M1 | M0.1 | Nguyên nhân cao-cao |
| ResetAllowed | BOOL | M2 | M0.2 | Cạnh reset hợp lệ |
| HighReset | BOOL | M3 | M0.3 | Điều kiện xóa cao-cao |
| MasterEnable | BOOL | M4 | M0.4 | MCR logic |
| Armed | BOOL | M5 | M0.5 | Đã nhả Start trong trạng thái khỏe |
| PrevReset | BOOL | M6 | M0.6 | Reset scan trước |
| ControlEnable | BOOL | M7 | M0.7 | Điều khiển thường được phép |
| CascadeActive | BOOL | M8 | M1.0 | Master đang hoạt động |
| AutoActive | BOOL | M9 | M1.1 | Slave đang Auto |
| ModeChanged | BOOL | M10 | M1.2 | Chuyển chế độ hoặc mới cho phép điều khiển |
| PrevControl | BOOL | M11 | M1.3 | ControlEnable scan trước |
| PrevApply | BOOL | M12 | M1.4 | Apply scan trước |
| MasterSample | BOOL | M13 | M1.5 | Xung lấy mẫu master |
| SlaveSample | BOOL | M14 | M1.6 | Xung lấy mẫu slave |
| MasterIntegrate | BOOL | M15 | M1.7 | Cho tích phân master |
| MasterTimer | TON | T0 | DB instance riêng | TON master 1000 ms |
| SlaveTimer | TON | T1 | DB instance riêng | TON slave 100 ms |
| FlowTimer | TON | T2 | DB instance riêng | TON giám sát 1000 ms |
| TempPV | DINT | D14 | DB TempPV | Nhiệt độ °C |
| FlowPV | DINT | D16 | DB FlowPV | Lưu lượng, đơn vị kỹ thuật |
| SlaveSP | DINT | D18 | DB SlaveSP | SP slave |
| Valve | DINT | D20 | DB Valve | Lệnh van 0..100% |
| TempOffset | DINT | D22 | DB TempOffset | Raw nhiệt độ trừ 4000 |
| FlowOffset | DINT | D24 | DB FlowOffset | Raw lưu lượng trừ 4000 |
| TempSetBound | DINT | D26 | DB TempSetBound | SP nhiệt độ kẹp 0..110 |
| LocalBound | DINT | D28 | DB LocalBound | SP local kẹp 0..100 |
| SafeBound | DINT | D30 | DB SafeBound | Van dự phòng kẹp 0..100 |
| MasterE | DINT | D32 | DB MasterE | Sai số nhiệt độ |
| MasterP | DINT | D34 | DB MasterP | Tỷ lệ master |
| MasterI | DINT | D36 | DB MasterI | Tích phân master |
| MasterSP | DINT | D38 | DB MasterSP | Đầu ra master |
| SlaveE | DINT | D40 | DB SlaveE | Sai số lưu lượng |
| SlaveP | DINT | D42 | DB SlaveP | Tỷ lệ slave |
| SlaveI | DINT | D44 | DB SlaveI | Tích phân slave |
| PrevMode | DINT | D46 | DB PrevMode | Mode scan trước |
| TempDiv | DINT | D48 | DB TempDiv | Hằng chia 80 µA/°C |
| FlowDiv | DINT | D50 | DB FlowDiv | Hằng chia 160 µA/đơn vị |
| FlowMax | DINT | D52 | DB FlowMax | Giới hạn SP slave 100 |

## Hoạt động

- Scale giả định adapter AI dòng 4-20 mA: 4000..20000 µA. Nhiệt độ 0..200 °C, TempPV = (TempRaw - 4000)/80; lưu lượng 0..100 đơn vị (ví dụ L/min), FlowPV = (FlowRaw - 4000)/160. DINT chia cắt về 0; độ phân giải 1 đơn vị. Hai DIV đều có EN cảm biến hợp lệ và mẫu số dương. Raw ngoài miền giữ PV tốt gần nhất và báo lỗi. Module vật lý và raw riêng cần cấu hình tại adapter; nếu kẹp raw, adapter phải chuyển diagnostic thành giá trị ngoài dải.
- Mode 0 Manual: giữ van khi vào mode, HMI hiển thị Valve hiện tại và người vận hành nhấn Apply mới để nhận ManualValve đã kẹp 0..100. Cạnh Apply trong scan chuyển mode bị bỏ qua để tránh giật. Mode 1 Local: slave nhận LocalSet kẹp 0..FlowMax. Mode 2 Cascade: slave nhận MasterSP. Mode sai gây FaultTrip. TempSet kẹp 0..110 °C, FlowMax cố định 100, SafeValve là cấu hình 0..100% đã kẹp. AO adapter đổi 0..100% sang tín hiệu module thực tế.
- Master: E = TempSetBound - TempPV; P = 2E. Mỗi mẫu, cộng I += E nếu E dương và Valve scan trước < 100 hoặc E âm và Valve scan trước > 0. SP = LIMIT(0, P + I, FlowMax), sau đó I = SP - P để chống windup ở giới hạn SP. Khi slave bão hòa cùng hướng sai số, master không cộng tích phân. MasterSP và MasterI giữ nguyên ngoài Cascade.
- Slave: E = SlaveSP - FlowPV; P = 2E. Mỗi mẫu, I += E, Valve = LIMIT(0, P + I, 100), sau đó I = Valve - P. Tracking theo giá trị kẹp ngăn tích phân tích lũy khi van bão hòa và cho phép I âm để chuyển chế độ êm.
- Bumpless: khi vào Cascade, MasterSP lấy SlaveSP scan trước (Local SP hoặc FlowPV nếu trước đó Manual/dừng), MasterI = MasterSP - MasterP. Khi vào Auto hoặc chuyển Local/Cascade, SlaveI = Valve scan trước - SlaveP với SP mới, chưa chạy PI ngay. Cả hai timer reset trong scan đổi mode. Van giữ chính xác ở scan chuyển; các mẫu sau điều chỉnh theo sai số. Chuyển Auto sang Manual giữ van tới cạnh Apply mới. Thay đổi lệnh tay có thể tạo bước nhảy có chủ ý. Dừng/lỗi ưu tiên hơn bumpless.
- Scan lý tưởng 100 ms; TON độc lập tự reset một scan sau Q. Master PT 1000 ms: mẫu đầu sau 11 scan đủ điều kiện, chu kỳ hiệu dụng 1200 ms; slave PT 100 ms: mẫu đầu sau 2 scan, chu kỳ 300 ms. KiTs = 1 cho mỗi vòng, tương đương Ki master 1/1,2, slave 1/0,3 theo đơn vị của vòng. Gain chỉ minh họa số học; phải chỉnh định vòng lưu lượng trước rồi vòng nhiệt độ, kiểm chứng thời gian đáp ứng thực. Thời gian lấy mẫu nhanh hơn không tự chứng minh động học vòng phụ nhanh hơn.

## Trình tự và trạng thái

- r1-r14: kiểm tra hai raw, scale, khóa lỗi và trip cao-cao.
- r15-r21: MCR, phiên chạy, chống tự khởi động, trạng thái mode.
- r22-r37: giới hạn cấu hình, nhịp độc lập, PI master và anti-windup.
- r38-r48: chọn SP, PI slave, bumpless và lệnh tay.
- r49-r56: ưu tiên van dự phòng/đóng, giám sát và nhớ trạng thái scan trước.

Giám sát thiếu lưu lượng: Auto, Valve >= 90%, SlaveSP >= 30 và FlowPV < 10 trong 1000 ms liên tục. FlowWarning tự xóa khi hết điều kiện, chỉ là cảnh báo học tập. Cold start không lưu, yêu cầu nhả Start trước khi chạy. Reset làm dừng phiên; chỉ cạnh Reset khi Start nhả và hai tín hiệu dừng khỏe được phép xóa lỗi. Nếu nguyên nhân còn tồn tại, khóa lỗi ưu tiên giữ.

## An toàn

- MCR MasterEnable = EStopOK AND StopOK AND NOT HighTrip. Khi mất MCR, Run FALSE và Valve = 0 ngay, cả Manual, Local, Cascade và dự phòng. Nhả Stop/EStop không tự chạy lại.
- Cao-cao TempPV >= 120 °C khi cảm biến nhiệt độ hợp lệ: HighTrip tự giữ; chỉ reset tại <= 110 °C và raw nhiệt độ hợp lệ. Trip đóng van dù cảm biến lưu lượng lỗi.
- Lỗi raw/mode tự giữ FaultTrip và Alarm. Nếu đang chạy, dừng PI và chuyển Valve về SafeBound; nếu đang dừng, giữ đóng. Khi raw/mode hồi phục vẫn giữ lỗi, cần reset rồi Start mới. Chọn SafeValve = 0 cho ứng dụng gia nhiệt thông thường; giá trị khác chỉ cho mô phỏng sa bàn có đánh giá riêng.
- MCR chỉ là logic sa bàn. E-stop, giới hạn nhiệt độc lập, cắt nguồn gia nhiệt và cơ chế van fail-close phải thực hiện bằng mạch cứng độc lập phù hợp thiết bị. Không phụ thuộc PLC mẫu làm bảo vệ thật.

## Phần thiết kế thêm ngoài sách

Mục 31.2 giải thích hai vòng lồng nhau, ví dụ dryer, flow cascade và ba chế độ slave. Mẫu kết hợp nhiệt độ/lưu lượng cho sa bàn nước nóng. Các gain, phép PI DINT, chu kỳ 1200/300 ms, raw µA, SP, ngưỡng trip/reset, MCR, Start/Reset, Apply, cảnh báo thiếu lưu lượng và quy tắc tracking là thiết kế bổ sung của mẫu, không phải chương trình Ladder trong sách.

## Giả định

Một task scan 100 ms lý tưởng, mọi input thuộc miền DINT; raw được chuẩn hóa bằng adapter. Hằng TempDiv, FlowDiv, FlowMax cố định trong runtime, không cho HMI ghi. Mọi biến không retentive. Tất cả địa chỉ chỉ là đề xuất. Van mô phỏng tăng độ mở làm tăng lưu lượng và nhiệt độ.

## Kiểm thử

Từ gốc repo:

```powershell
python tools/ladder_ir.py export 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json --out 30_templates/G10_textbook_projects/cascade_temp_flow_control
python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json
python tools/evaluate_templates.py --group G10_textbook_projects --only cascade_temp_flow_control --no-report
python tools/plc_validate.py --template cascade_temp_flow_control
python tools/plc_lint.py 30_templates/G10_textbook_projects/cascade_temp_flow_control/program.ladder.json
python tools/mutate_templates.py --group G10_textbook_projects --only cascade_temp_flow_control --all --targets ".*"
```

Kết quả thực tế:

- Validate: VALID. Evaluate: 49 kiểm tra đạt, 1 template.
- PLC validate: ok=true, 25/25 ca đạt trên ST-subset và FX3U IL-subset. Lint: 0 error, 0 warning, 9 info L011 do chủ ý đọc trạng thái scan trước (r10, r16, r21, r25, r27, r31, r33, r43, r48).
- Mutation: lần đầu 23/28; thêm 3 ca và invariant ResetAllowed, lần cuối 27/28. Đột biến tương đương còn lại tại r48 (index 47): bỏ tiếp điểm ControlEnable khỏi LIMIT Manual. Nếu ControlEnable FALSE, r49 ghi đè bằng SafeBound khi Run và FaultTrip TRUE, hoặc r50 ghi đè bằng 0 khi Run FALSE. Không có rung đọc Valve giữa r48 và r49/r50, nên mọi trạng thái cuối scan và scan kế tiếp giống nhau. Giữ tiếp điểm để rõ điều kiện cấp lệnh tay.
- Xuất lại 4 file, chuẩn hóa LF, SHA-256 trùng từng file. Chưa kiểm tra IDE và PLC thật.

## Nguồn

- `22256a8f4e25`, Lessons In Industrial Instrumentation v2.33, mục 31.2, trang PDF 2533-2540 (CC BY). Trang 2534-2538: hai vòng và động học, flow cascade; trang 2540: thứ tự tuning, ba chế độ.
- `42ccf0ec3a21`, FX3U, trang 90-105, 185-204, 251-253, 273-282, 656-665, 827, 867.
- `2858fe1bb0a9`, S7-1200, trang 81-95, 201-206, 268-269; `31932c6bc71b`, FX5, trang 55-56, 138-140; `63b123cc9026`, IEC TON, trang 40-41. Xem [vendor_project.md](vendor_project.md).

## Giới hạn

Mẫu không mô phỏng động học nhiệt, lưu lượng hay đặc tuyến van. Kiểm tra ST/IL subset không thay cho import/build GX Works, TIA Portal, CODESYS và thử PLC thật. Không dùng làm mạch an toàn thật.

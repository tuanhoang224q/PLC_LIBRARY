# pulse_axis_scaling - GĐ 6.7 - S40 luồng D - analog_v1 - software_checked

## Dùng cho

Sa bàn trục stepper/servo pulse-dir, vít me hoặc băng tải định vị. Chuyển vị trí và vận tốc đơn vị **0,01 mm** sang xung và Hz, đổi ngược số xung phản hồi để hiển thị. Tầng ứng dụng yêu cầu định vị tuyệt đối khi đã homed, driver trừu tượng thực hiện thao tác pulse thực tế. Không dùng trực tiếp để chạy máy thật.

## Biến và ánh xạ FX3U

Các địa chỉ chỉ dành cho ảnh tín hiệu của ứng dụng, không phải chân phát xung vật lý. BOOL input `X` và output `Y`, trạng thái nội bộ `M`, DINT `D` dùng **hai D liên tiếp** từ word thấp; TON `T0`. Toàn bộ bảng ánh xạ thực tế nằm trong `program.ladder.json` mục `bindings.mitsubishi_fx3u`.

| Nhóm | Biến | Ý nghĩa |
|---|---|---|
| Lệnh | `Start`, `ResetPB`, `Enable`, `StopOK` | Start bắt cạnh, reset alarm khi an toàn; StopOK TRUE khi đủ điều kiện |
| Trạng thái trục | `AxHomed`, `AxStandstill`, `AxError` | Adapter cập nhật đầu scan |
| Trạng thái xung | `PulseDone`, `PulseBusy`, `PulseError`, `PulseAborted` | Driver phản hồi theo hợp đồng bên dưới |
| Hành trình | `LimitPosOK`, `LimitNegOK` | TRUE khi chiều đó còn được phép di chuyển |
| Cấu hình | `PulsesPerRev`, `LeadMm` | Xung/vòng và 0,01 mm/vòng, DINT dương |
| Đặt vị trí | `TargetMm`, `VelMmS` | 0,01 mm; 0,01 mm/s |
| Giới hạn | `SoftMin`, `SoftMax`, `MaxPulseHz` | 0,01 mm và Hz |
| Phản hồi | `AxActPulses` | Số xung đếm có dấu, DINT |
| Kết quả | `TargetPulses`, `PulseHz`, `ActMm` | Đích xung, tần số phát và 0,01 mm hiển thị |
| Điều khiển | `AxEnable`, `PulseExec` | Mức cho phép và Execute giữ mức |
| Báo trạng thái | `ConfigFault`, `Alarm`, `MoveDone` | Cấu hình sai, lỗi chốt, lệnh hoàn tất |
| Nội bộ | `StartEdge`, `PrevStart`, `ConfigOK`, `CalcOK`, `Healthy`, `Active`, `EndMove`, `DirectionOK`, `NewMove`; `ClampedMm`, `MulTarget`, `CalcPulses`, `MulVel`, `CalcHz`, `MulAct`, `CalcMm`; `MoveTimer` | Cạnh, chặn lỗi, tích/trung gian an toàn và watchdog |

Ví dụ `PulsesPerRev=2000`, `LeadMm=500` tương ứng 2000 xung/vòng và vít me 5 mm/vòng. `TargetMm=1000` → 4000 xung; `VelMmS=500` → 2000 Hz, được kẹp về `MaxPulseHz`. `AxActPulses=2000` → `ActMm=500` (5 mm). Phép chia DINT cắt về 0, sai số lượng tử tối đa nhỏ hơn một đơn vị kết quả (0,01 mm hoặc một xung) trên mỗi phép chia. Nguồn trạng thái là adapter số, không có dải raw module analog.

## Giao diện trục trừu tượng và hợp đồng handshake

`AxEnable` là mức tương đương yêu cầu cấp trục. `PulseExec` là mức yêu cầu DRVA tuyệt đối, `TargetPulses` và `PulseHz` được chốt khi bắt đầu. Adapter quan sát cạnh lên của `PulseExec`, chuyển thành lệnh bản địa duy nhất, giữ `PulseDone`/`PulseError`/`PulseAborted` TRUE khi Execute còn TRUE (theo ngữ nghĩa terminal PLCopen), cập nhật `PulseBusy` trong khi thực hiện và xóa terminal sau khi Execute FALSE. Ứng dụng hạ `PulseExec` khi nhận terminal và yêu cầu ít nhất một scan thấp trước cạnh Start hợp lệ kế. `MoveDone` chốt cho đến lệnh mới. Không phát lại sau alarm nếu chưa ResetPB và Start có cạnh mới. Không thay đổi cấu hình, giới hạn hay target trong một giao dịch đang chạy.

## Logic theo rung

`StartEdge` phát hiện cạnh. `ConfigOK` kiểm giới hạn cơ khí và giới hạn trung gian để không tràn phép nhân DINT; phép DIV có EN `ConfigOK` nên mẫu số đã khác 0. `ClampedMm=LIMIT(SoftMin,TargetMm,SoftMax)`. `CalcPulses=TRUNC(ClampedMm×PulsesPerRev/LeadMm)`; `CalcHz=TRUNC(VelMmS×PulsesPerRev/LeadMm)` rồi `PulseHz=LIMIT(10,CalcHz,MaxPulseHz)`. `ActMm=TRUNC(AxActPulses×LeadMm/PulsesPerRev)`. `CalcOK` kiểm địa chỉ ±999999 xung trước khi chấp nhận. `NewMove` chỉ TRUE khi Start mới, trục đứng yên, không lỗi, homed, giới hạn chiều cho phép. `Active` duy trì Execute cho đến Done/Error/Aborted/Stop hoặc timeout. `MoveTimer` 5000 ms chốt `Alarm` khi lệnh quá hạn.

## An toàn, giả định và giới hạn

Giới hạn bảo thủ của mẫu để chứng minh **không tràn tích DINT**: `1≤PulsesPerRev≤10000`, `1≤LeadMm≤1000`, `−100000≤TargetMm≤100000`, `1≤VelMmS≤100000`, `10≤MaxPulseHz≤100000`, `−100000≤SoftMin≤SoftMax≤100000`, `|AxActPulses|≤1000000`. Tích trị tuyệt đối lớn nhất không quá 1.000.000.000, nhỏ hơn DINT max 2.147.483.647; giá trị xung đích còn phải thuộc [−999999,+999999] cho DRVA FX3U 32-bit theo `42ccf0ec3a21` tr.562. `ConfigFault` bật nếu vi phạm, chặn phát lệnh. Kẹp vị trí mềm xảy ra trước đổi xung. Chưa homed, `Enable=FALSE`, `StopOK=FALSE`, `AxError`, `PulseError`, `PulseAborted`, `Alarm` hoặc hành trình chiều đi không OK đều làm `PulseExec=FALSE` cuối scan. Reset chỉ khi đứng yên, không Busy, không có lệnh và không còn lỗi; cần Start mới sau sự cố. Cơ cấu homing và Stop độc lập được adapter/ứng dụng cấp trên xử lý.

Tốc độ thấp được kẹp tối thiểu 10 Hz phục vụ ví dụ DRVA FX3U. Kẹp Hz phải được điều chỉnh theo CPU, output transistor, adapter tốc độ cao, acceleration/deceleration và model drive thực tế. Dừng khẩn cấp/STO/limit cứng là phần cứng độc lập. Không suy ra bất kỳ chân Y, cờ M8xxx hoặc tham số servo thực tế từ mapping ứng dụng.

## Ánh xạ sang hãng thật

Xem `vendor_motion.md` cho PLCopen/CODESYS SoftMotion, Mitsubishi FX3U/FX5, Siemens S7-1200 technology object PTO, Veichi VC basic/VC5 và Inovance. Nguồn đã kiểm trong kho gồm `adac5d8d5f77` tr.19–21,35; `42ccf0ec3a21` tr.556,558,560–563; `31932c6bc71b` tr.1049,1057; `2858fe1bb0a9` tr.531,533–534,537; `8d9225e42bea` tr.240–243.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn; `testcases.json` định nghĩa ca thử. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh bằng `python tools/ladder_ir.py export 30_templates/G07_motion/pulse_axis_scaling/program.ladder.json --out 30_templates/G07_motion/pulse_axis_scaling`, không sửa tay. `vendor_motion.md` là bảng tích hợp viết tay.

## Kiểm thử

`python tools/ladder_ir.py validate 30_templates/G07_motion/pulse_axis_scaling/program.ladder.json`; `python tools/evaluate_templates.py --group G07_motion --only pulse_axis_scaling --no-report`; XSD bằng `tools/evaluate_ladder_xml.ps1`. Bộ kiểm thử gồm **16 ca, 16 bất biến** chạy trên ST và FX3U IL với scan giả lập 100 ms. Bất biến `AxEnable` yêu cầu `Enable`, `StopOK`, không `AxError`, không `Alarm` và không `ConfigFault` ngay cuối mỗi scan; các ca lỗi adapter, hủy lệnh và watchdog kiểm chứng đầu ra bị cắt trong scan chốt alarm. Kiểm thử bỏ từng contact liên động có **6/9 đột biến bị bắt, 3/9 tương đương logic** do rung kết thúc/chấp nhận lệnh chặn trước. Mẫu đạt `software_checked`, chưa chạy IDE hoặc phần cứng.

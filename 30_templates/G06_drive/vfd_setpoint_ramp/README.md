# vfd_setpoint_ramp - GĐ 6.6 - S39 luồng E - analog_v1 - software_checked

## Dùng cho
Tạo dốc tần số trong PLC cho băng tải/bơm/quạt ở sa bàn. `SetpointHz` (REAL Hz) được kẹp, sau đó tiến gần đích không quá `AccelRate × Ts` hoặc `DecelRate × Ts` mỗi nhịp; `RampOut` là REAL Hz; `FreqRef` là INT theo 0.01 Hz. Chỉ chạy thuận. StopReq là dừng mềm có chốt, còn mất điều kiện khỏe là dừng tức thời kiểu coast theo hợp đồng adapter.

## Biến và ánh xạ FX3U

| Tên | Kiểu, vai trò | FX3U | Ý nghĩa |
|---|---|---|---|
| Enable, StopOK, StopReq, StartReq | BOOL input | X000–X003 | Cho phép, tiếp điểm khỏe, dừng mềm, yêu cầu chạy |
| ResetReq, CommOK, DrvFault, DrvRunning | BOOL input | X004–X007 | Reset, tình trạng kênh, lỗi, phản hồi chạy |
| SetpointHz, AccelRate, DecelRate, FreqMax | REAL input | D0–D7 (cặp D0, D2, D4, D6) | Hz, Hz/s, Hz/s, Hz |
| FreqOut | INT input | D8 | Phản hồi 0.01 Hz |
| DrvRun, DrvRev, FaultReset | BOOL output | Y000–Y002 | Run, reverse (luôn FALSE), reset lỗi |
| FreqRef, RampOut | INT / REAL output | D9 / D10–D11 | 0.01 Hz / Hz |
| Healthy, Arm, Active, TimerDone, SamplePulse, Stopping | BOOL internal | M0–M5 | Liên động, tái-arm, latch Run, timer và stop |
| Target, MaxSafe, AccelSafe, DecelSafe | REAL internal | D12–D19 | Giá trị đã kẹp |
| UpStep, DownStep, Delta, Scaled, DownLimit | REAL internal | D20–D29 | Bước tăng, giảm, sai lệch, quy đổi, âm bước giảm |
| SampleTimer | TON instance | T0 | TON tự reset |

D0–D29 trong phạm vi FX3U; DINT/REAL chiếm hai word. Input REAL là các giá trị kỹ thuật đã chuẩn hoá từ HMI/logic ứng dụng, không có giả định raw của module analog. Không dùng D7000–D7999 hoặc M7000–M7679 của exporter.

## Giao diện biến tần trừu tượng

`DrvRun`, `DrvRev` và `FreqRef` là **mức giữ liên tục** chụp ở cuối mỗi scan (không có `DrvReq` theo giao dịch). `FaultReset` là mức theo `ResetReq`; adapter tạo **cạnh lên một lần** cho lệnh native, chặn retrigger nếu giữ nút, chỉ phát khi `DrvRun` FALSE và StartReq FALSE. `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` được adapter cập nhật đầu mỗi scan từ bản trạng thái mới nhất. `CommOK` chỉ TRUE khi trạng thái còn tươi theo timeout giám sát của adapter, không phải khi mới có kết nối cổng. Không có `Done/Error` trên giao diện mẫu, vì mỗi ghi tần số là best-effort có xác nhận ngầm qua status mới và watchdog. Lỗi/timeout phải hạ `CommOK` hoặc dựng `DrvFault` trước scan kế tiếp. Adapter phải ưu tiên gửi lệnh STOP khi `DrvRun` hạ và cấu hình drive tự xử lý mất truyền thông. Poll/ghi native bất đồng bộ và giới hạn tốc độ thực thi riêng theo hãng; không mặc định mỗi scan là một giao dịch serial mới. `FreqOut` và `DrvRunning` chỉ để giám sát, không điều khiển điểm dừng trong mẫu này.

## Logic theo rung

`Healthy = Enable AND StopOK AND CommOK AND NOT DrvFault`. Nhả cả StartReq/StopReq khi Healthy mới set `Arm`; nhấn StartReq tiêu thụ Arm và set `Active`. `StopReq` set `Stopping` và giữ chốt dù nhả nút. Khi Stopping, Target = 0, `DrvRun` vẫn TRUE cho tới khi `RampOut ≤ 0.01 Hz`, sau đó Active được reset ở scan sau. Trip Healthy FALSE reset Active ngay, xóa RampOut/FreqRef về 0 trong scan. `FaultReset` chỉ khi nhấn ResetReq, StartReq đã nhả và DrvRun đang FALSE.

TON `SampleTimer` PT=100 ms, gọi mỗi scan với `NOT TimerDone`; Q ghi lại vào TimerDone và tạo SamplePulse. Theo mô hình scan 100 ms, xung xuất hiện scan 2, 5, 8… nên **Ts hiệu dụng = 300 ms**. Mỗi pulse tính `UpStep = AccelSafe × 0.3`, `DownStep = DecelSafe × 0.3`, `Delta = Target - RampOut`. Nếu Delta vượt UpStep thì tăng một bước, nếu thấp hơn -DownStep thì giảm một bước, còn lại đặt bằng Target. Kẹp RampOut về [0, MaxSafe], nhân 100 và `REAL_TO_INT` cắt về 0. Kẹp FreqMax vào [0,300] Hz, AccelRate [0,100] Hz/s, DecelRate [0.1,100] Hz/s. FreqRef luôn [0,30000], dưới giới hạn chuyển INT 32767.

## An toàn, giả định và giới hạn

StopReq ưu tiên SetpointHz và StartReq. Soft stop cần `DecelRate ≥ 0.1` để tiến về 0. Fault/CommOK FALSE/StopOK FALSE/Enable FALSE coast và xoá ramp ngay. Sau khôi phục, phải nhả rồi nhấn StartReq mới chạy. Reset lỗi không thể phát khi đang có lệnh chạy. Chỉ chạy thuận, vì thế không có chuyển hướng khi đang chạy. Dốc là giá trị lệnh PLC, không thay thế giới hạn giảm tốc thực tế của tải, giám sát nhiệt/quá dòng hay STO phần cứng. Giá trị REAL phải hữu hạn, không NaN/Inf/subnormal; scan và jitter thực tế cần đo lại. Dốc từ 0 đến 0.01 có thể bị cắt thành FreqRef 0 trong khi DrvRun còn TRUE. Không chạy thiết bị thật.

## Ánh xạ sang hãng thật

Xem `vendor_drive.md` cho Mitsubishi FR (`42ccf0ec3a21` tr.687–698; `59d55abddfe3` tr.349–353), Siemens USS (`2858fe1bb0a9` tr.922–925, `e01b21f7169d` tr.580–581), Veichi PLC VC (`8d9225e42bea` tr.200–201,377), Inovance Easy320 (`40ed6fcc29a3` tr.39). Tham số drive của Veichi/Inovance/G120 cần manual biến tần – chưa có trong kho.

## File và sinh lại

Nguồn chuẩn là `program.ladder.json`; test `testcases.json`; `vendor_drive.md` viết tay. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng:

```powershell
$env:PYTHONIOENCODING='utf-8'; $env:PYTHONDONTWRITEBYTECODE='1'
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_setpoint_ramp/program.ladder.json --out 30_templates/G06_drive/vfd_setpoint_ramp
```

## Kiểm thử

Các case gồm tăng tốc, giảm tốc và chốt Stop, fault/coast, mất truyền thông/phục hồi, StopOK/Enable, dải setpoint/rate và FaultReset. Invariant mỗi scan kiểm DrvRun không cùng fault/mất CommOK/mất StopOK/Disable, FaultReset không trùng DrvRun, chiều thuận, tần số trong miền. `software_checked` chỉ là chạy phần mềm mô hình ST/IL và XSD, chưa biên dịch IDE hoặc kiểm trên drive.
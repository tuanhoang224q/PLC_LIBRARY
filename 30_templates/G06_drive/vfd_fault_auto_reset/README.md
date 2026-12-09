# vfd_fault_auto_reset - GĐ 6.6 - S39 luồng C - analog_v1 - software_checked

## Dùng cho

Xử lý lỗi VFD: chốt FaultLatched; tối đa ba xung reset trong cửa sổ 60 s, chỉ sau 5 s liên tục không còn fault. Sự kiện fault thứ tư trong cùng cửa sổ tạo Lockout cần ResetPB khi RunCmd=FALSE. AutoRestart mặc định FALSE. Khi cho TRUE, drive có thể khởi động lại ngay sau reset nếu RunCmd vẫn giữ mức, có rủi ro chuyển động bất ngờ.

## Biến và ánh xạ FX3U

Ánh xạ minh họa của tầng ứng dụng. `X` là input logic, `Y` là output logic, `M` là trạng thái, `D` chứa INT 16-bit, `T` là TON, `C` là CTU. Bộ adapter giao tiếp biến tần nối qua image PLC.

| Biến | Kiểu | Vai trò | FX3U |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `RunCmd` | BOOL | input | `X002` |
| `RevCmd` | BOOL | input | `X003` |
| `DrvRunning` | BOOL | input | `X004` |
| `DrvFault` | BOOL | input | `X005` |
| `CommOK` | BOOL | input | `X006` |
| `FreqCmd` | INT | input | `D0` |
| `FreqCeiling` | INT | input | `D1` |
| `FreqOut` | INT | input | `D2` |
| `ResetPB` | BOOL | input | `X007` |
| `AutoRestart` | BOOL | input | `X010` |
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FaultReset` | BOOL | output | `Y002` |
| `FreqRef` | INT | output | `D3` |
| `FaultLatched` | BOOL | output | `Y003` |
| `Lockout` | BOOL | output | `Y004` |
| `PrevFault` | BOOL | internal | `M0` |
| `FaultRise` | BOOL | internal | `M1` |
| `PendingReset` | BOOL | internal | `M2` |
| `WindowActive` | BOOL | internal | `M3` |
| `PrevRunCmd` | BOOL | internal | `M4` |
| `StartPermit` | BOOL | internal | `M5` |
| `LatchedRev` | BOOL | internal | `M6` |
| `ManualClear` | BOOL | internal | `M7` |
| `AttemptLimit` | BOOL | internal | `M8` |
| `WindowTimer` | TON | instance | `T0` |
| `ClearTimer` | TON | instance | `T1` |
| `Attempts` | CTU | instance | `C0` |

`FreqCmd`, `FreqCeiling`, `FreqRef`, `FreqOut` dùng INT 0,01 Hz. Cấu hình `FreqCeiling` ở miền 0..32767. Đầu vào số từ bộ adapter là dữ liệu quy chuẩn, không gán mặc định dải raw analog của module.

## Giao diện biến tần trừu tượng

`DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` được xuất cuối mỗi scan. `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` là ảnh trạng thái đầu scan, cập nhật **mỗi scan** từ adapter, có watchdog/độ tươi dữ liệu riêng. `DrvRun` là **mức**, `FaultReset` là **xung một scan**. Adapter tự tuần tự hóa transaction, không tự giữ `DrvRun` qua mất link, chuẩn hóa status và chỉ xác nhận `CommOK` khi status đủ mới. Không có chân Done/Error ứng dụng vì interface mức trạng thái, driver thật có thể dùng Done/Error một scan và trạng thái BUSY nhiều scan. `FaultReset phải được adapter chuyển thành xác nhận lỗi xung ở drive, không phát lặp khi drive chưa nhận.`

## Logic theo rung

Bộ đếm Attempts chỉ tăng theo FaultReset, saturate 3. Cửa sổ bắt đầu ở fault đầu tiên, khi hết 60 s tự xóa bộ đếm, Lockout vẫn chốt. FaultLatched được xóa sau xung reset. StartPermit bị hủy khi fault, và chỉ phục hồi sau cạnh RunCmd mới hoặc AutoRestart=TRUE đúng thời điểm reset.

## An toàn, giả định và giới hạn

`StopOK=TRUE` khi khỏe. `Enable=FALSE`, `StopOK=FALSE`, `DrvFault=TRUE` hoặc `CommOK=FALSE` hủy lệnh chạy trong scan. `DrvRev` chốt tại cạnh Start khi đang dừng, yêu cầu nhả RunCmd và chờ drive dừng (`DrvRunning=FALSE`, adapter xác minh `FreqOut≈0`) trước khi đổi hướng trong ứng dụng. `FreqRef` kẹp 0..`FreqCeiling` (yêu cầu max ≥0). `FaultReset` không đồng thời `DrvRun`. Dừng khẩn/STO thực hiện độc lập bằng phần cứng ngoài phạm vi mẫu. Dừng do mất link trên phía PLC chưa chứng minh drive thực sự dừng: cấu hình timeout truyền thông trên biến tần là điều kiện tích hợp bắt buộc.

Scan mô phỏng 100 ms, TON/CTU không retentive; cold start không giữ lỗi/đếm. Các trường trạng thái driver phải đồng nhất theo scan; việc đọc lại sau lỗi phải được adapter lọc nhiễu. Đây là mẫu học tập/sa bàn, chưa kiểm thử PLC hoặc drive thật.

## Ánh xạ sang hãng thật

Xem `vendor_drive.md` về FX3U/FX5 IVCK/IVDR/IVRD, S7-1200 USS, S7-200 SMART USS_CTRL, PLC VC Modbus và Easy320/MD800. Phần thanh ghi/word/tỉ lệ thuộc manual biến tần đúng model và firmware. Nguồn kho `42ccf0ec3a21` tr.687–694, `31932c6bc71b` tr.1101–1104, `59d55abddfe3` tr.343–360,831, `2858fe1bb0a9` tr.922–929, `e01b21f7169d` tr.580–582, `8d9225e42bea` tr.200–201,377, `40ed6fcc29a3` tr.39.

## File và sinh lại

Nguồn chuẩn là `program.ladder.json` và `testcases.json`. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng lệnh

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_fault_auto_reset/program.ladder.json --out 30_templates/G06_drive/vfd_fault_auto_reset
```

## Kiểm thử

6 chuỗi kiểm thử start/stop, fault và trễ 5 s, mặc định không restart, AutoRestart, khóa khi quá 3 lần, mất link, kẹp tần số, hướng.

# vfd_comm_loss_fallback - GĐ 6.6 - S39 luồng C - analog_v1 - software_checked

## Dùng cho

Giám sát CommOK từ adapter heartbeat/status. Mất liên lạc khi đang chạy hạ DrvRun lập tức; sau 1 s liên tục chốt CommLoss/CommAlarm. Khi phục hồi cần nhả và phát lại cạnh Start.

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
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FaultReset` | BOOL | output | `Y002` |
| `FreqRef` | INT | output | `D3` |
| `CommLoss` | BOOL | output | `Y003` |
| `CommAlarm` | BOOL | output | `Y004` |
| `PrevRunCmd` | BOOL | internal | `M0` |
| `StartPermit` | BOOL | internal | `M1` |
| `LatchedRev` | BOOL | internal | `M2` |
| `WasRunning` | BOOL | internal | `M3` |
| `LossWatch` | BOOL | internal | `M4` |
| `LossTimer` | TON | instance | `T0` |

`FreqCmd`, `FreqCeiling`, `FreqRef`, `FreqOut` dùng INT 0,01 Hz. Cấu hình `FreqCeiling` ở miền 0..32767. Đầu vào số từ bộ adapter là dữ liệu quy chuẩn, không gán mặc định dải raw analog của module.

## Giao diện biến tần trừu tượng

`DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` được xuất cuối mỗi scan. `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` là ảnh trạng thái đầu scan, cập nhật **mỗi scan** từ adapter, có watchdog/độ tươi dữ liệu riêng. `DrvRun` là **mức**, `FaultReset` là **xung một scan**. Adapter tự tuần tự hóa transaction, không tự giữ `DrvRun` qua mất link, chuẩn hóa status và chỉ xác nhận `CommOK` khi status đủ mới. Không có chân Done/Error ứng dụng vì interface mức trạng thái, driver thật có thể dùng Done/Error một scan và trạng thái BUSY nhiều scan. `Adapter tự tổng hợp CommOK từ response hợp lệ và heartbeat timeout; thời gian phát hiện nội bộ cộng thêm 1 s TON báo động.`

## Logic theo rung

WasRunning chụp trạng thái chạy cuối scan trước, LossWatch giữ điều kiện cho TON qua khoảng mất link. CommLoss chốt cho tới khi CommOK và RunCmd đã nhả. StartPermit xóa ngay khi CommOK thấp. FaultReset luôn FALSE.

## An toàn, giả định và giới hạn

`StopOK=TRUE` khi khỏe. `Enable=FALSE`, `StopOK=FALSE`, `DrvFault=TRUE` hoặc `CommOK=FALSE` hủy lệnh chạy trong scan. `DrvRev` chốt tại cạnh Start khi đang dừng, yêu cầu nhả RunCmd và chờ drive dừng (`DrvRunning=FALSE`, adapter xác minh `FreqOut≈0`) trước khi đổi hướng trong ứng dụng. `FreqRef` kẹp 0..`FreqCeiling` (yêu cầu max ≥0). `FaultReset` không đồng thời `DrvRun`. Dừng khẩn/STO thực hiện độc lập bằng phần cứng ngoài phạm vi mẫu. Dừng do mất link trên phía PLC chưa chứng minh drive thực sự dừng: cấu hình timeout truyền thông trên biến tần là điều kiện tích hợp bắt buộc.

Scan mô phỏng 100 ms, TON/CTU không retentive; cold start không giữ lỗi/đếm. Các trường trạng thái driver phải đồng nhất theo scan; việc đọc lại sau lỗi phải được adapter lọc nhiễu. Đây là mẫu học tập/sa bàn, chưa kiểm thử PLC hoặc drive thật.

## Ánh xạ sang hãng thật

Xem `vendor_drive.md` về FX3U/FX5 IVCK/IVDR/IVRD, S7-1200 USS, S7-200 SMART USS_CTRL, PLC VC Modbus và Easy320/MD800. Phần thanh ghi/word/tỉ lệ thuộc manual biến tần đúng model và firmware. Nguồn kho `42ccf0ec3a21` tr.687–694, `31932c6bc71b` tr.1101–1104, `59d55abddfe3` tr.343–360,831, `2858fe1bb0a9` tr.922–929, `e01b21f7169d` tr.580–582, `8d9225e42bea` tr.200–201,377, `40ed6fcc29a3` tr.39.

## File và sinh lại

Nguồn chuẩn là `program.ladder.json` và `testcases.json`. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng lệnh

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_comm_loss_fallback/program.ladder.json --out 30_templates/G06_drive/vfd_comm_loss_fallback
```

## Kiểm thử

6 chuỗi kiểm thử chạy/dừng/Enable, mất link khi chạy, mất link lúc đứng yên, fault, kẹp tần số và chập chờn heartbeat.

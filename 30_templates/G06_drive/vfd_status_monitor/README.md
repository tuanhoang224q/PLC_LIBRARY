# vfd_status_monitor - GĐ 6.6 - S39 luồng A - analog_v1 - software_checked

## Dùng cho
Giám sát tốc độ, dòng điện, lệch tốc độ và cảnh báo kẹt băng tải/bơm. Mẫu học tập trên sa bàn và mô hình scan 100 ms.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U minh họa |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `CommOK` | BOOL | input | `X002` |
| `DrvRunning` | BOOL | input | `X003` |
| `DrvFault` | BOOL | input | `X004` |
| `FreqOut` | INT | input | `D0` |
| `CurrentOut` | INT | input | `D1` |
| `FreqRef` | INT | input | `D2` |
| `Ack` | BOOL | input | `X005` |
| `FreqOutHz` | REAL | output | `D4` |
| `CurrentAmp` | REAL | output | `D6` |
| `AtSpeed` | BOOL | output | `Y000` |
| `StallAlarm` | BOOL | output | `Y001` |
| `OverCurrentWarn` | BOOL | output | `Y002` |
| `Always` | BOOL | internal | `M0` |
| `Healthy` | BOOL | internal | `M1` |
| `FreqOutD` | DINT | internal | `D8` |
| `FreqRefD` | DINT | internal | `D10` |
| `Diff` | DINT | internal | `D12` |
| `AbsDiff` | DINT | internal | `D14` |
| `FreqRefReal` | REAL | internal | `D16` |
| `StallLimit` | REAL | internal | `D18` |
| `StallCondition` | BOOL | internal | `M2` |
| `OverCondition` | BOOL | internal | `M3` |
| `AckEdge` | BOOL | internal | `M4` |
| `PrevAck` | BOOL | internal | `M5` |
| `AtSpeedTimer` | TON | instance | `T0` |
| `StallTimer` | TON | instance | `T1` |
| `CurrentTimer` | TON | instance | `T2` |

## Giao diện biến tần trừu tượng
Các input `FreqOut`, `CurrentOut`, `FreqRef` là ảnh giá trị đã được adapter chuẩn hoá và đánh dấu tươi bằng CommOK. Mẫu giám sát nhận `DrvRunning`, `DrvFault`, `FreqOut`, `FreqRef` (INT, 0.01 Hz), `CurrentOut` (INT, 0.01 A) và `CommOK` từ adapter. Xuất `FreqOutHz`, `CurrentAmp`, `AtSpeed`, `StallAlarm`, `OverCurrentWarn`; không phát lệnh chạy. Không có giao dịch truyền thông trực tiếp trong Ladder-IR.

Hợp đồng driver: Req vận hành là **mức giữ liên tục** `DrvRun`/`DrvRev` và setpoint cập nhật mỗi scan; không dùng xung Done/Error tại tầng ứng dụng. `FaultReset` là **xung một scan** theo cạnh lên của nút reset. Adapter phải đệm giao dịch, đồng bộ hoá ảnh trạng thái ở đầu mỗi scan, cập nhật ít nhất mỗi 100 ms theo cấu hình sa bàn; quá hạn phải hạ `CommOK`. Các write tới VFD có thể mất nhiều scan, adapter phải sắp thứ tự stop → xác nhận dừng → đảo chiều. Status không được coi là mới khi CommOK FALSE. Không giả định một lệnh IVDR hoàn tất trong một scan. `DrvRunning` chỉ phản ánh trạng thái đã xác thực, không suy từ `DrvRun`.

## Logic theo rung
Đổi INT sang REAL rồi chia 100; hiệu tần số dùng DINT để tránh tràn INT. AtSpeed khi sai lệch tuyệt đối <50 (0.5 Hz) liên tục 1 s. StallCondition khi DrvRunning và FreqOut < 20% FreqRef, FreqRef > 0, kéo dài 5 s. OverCurrentWarn khi dòng >10.00 A trong 2 s; cảnh báo chốt đến cạnh Ack lúc điều kiện đã hết.

## An toàn, giả định và giới hạn
Ngưỡng 10 A, 20%, 0.5 Hz là giả định ứng dụng để học tập; phải cấu hình theo motor và tải. Các cảnh báo giữ chốt qua mất truyền thông cho đến khi điều kiện đã hết và có Ack. StopOK TRUE khi khoẻ. Mất Enable/StopOK/CommOK hay DrvFault TRUE buộc bỏ run và huỷ yêu cầu đảo chiều, không tự khởi động lại khi hồi phục. Dừng khẩn cấp/STO là phần cứng độc lập ngoài mô hình. Cần adapter có watchdog độc lập với chu kỳ polling; cấp lệnh dừng VFD trên mất kết nối phải xác nhận với tích hợp thực tế. Các địa chỉ FX là gợi ý trong vùng D0–D6999/M0–M6999. REAL đầu vào hữu hạn, miền khuyến nghị −100..100 Hz, kẹp về 0..50 trước khi đổi sang INT; không sử dụng REAL EQ/NE. Cold start nonretentive.

## Ánh xạ sang hãng thật
Xem `vendor_drive.md` và nguồn `42ccf0ec3a21` tr.687–698, `59d55abddfe3` tr.349–353, `2858fe1bb0a9` tr.922–925, `e01b21f7169d` tr.580–581, `8d9225e42bea` tr.200–201, `40ed6fcc29a3` tr.39. Các bảng mã chạy/tần số của VFD cần kiểm theo model và tham số vận hành trước khi triển khai.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn, `testcases.json` là kiểm thử. Chỉ sinh `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` bằng:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_status_monitor/program.ladder.json --out 30_templates/G06_drive/vfd_status_monitor
```

## Kiểm thử
`python tools/evaluate_templates.py --group G06_drive --only vfd_status_monitor --no-report`. Kiểm tra scan, bất biến, XSD và đột biến ghi trong `tracking/s39_review_sample.json`. `software_checked` chưa có build IDE hoặc thử PLC/biến tần thật.

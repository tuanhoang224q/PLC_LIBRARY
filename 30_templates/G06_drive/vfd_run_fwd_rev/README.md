# vfd_run_fwd_rev - GĐ 6.6 - S39 luồng A - analog_v1 - software_checked

## Dùng cho
Khởi động thuận/nghịch và dừng ưu tiên, đảo hướng có xác nhận tốc độ ≤0.5 Hz và TON 1 s. Mẫu học tập trên sa bàn và mô hình scan 100 ms.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U minh họa |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `StartFwd` | BOOL | input | `X002` |
| `StartRev` | BOOL | input | `X003` |
| `StopPB` | BOOL | input | `X004` |
| `ResetPB` | BOOL | input | `X005` |
| `DrvRunning` | BOOL | input | `X006` |
| `DrvFault` | BOOL | input | `X007` |
| `CommOK` | BOOL | input | `X010` |
| `SpeedHz` | REAL | input | `D0` |
| `FreqOut` | INT | input | `D2` |
| `DrvRun` | BOOL | output | `Y000` |
| `DrvRev` | BOOL | output | `Y001` |
| `FreqRef` | INT | output | `D3` |
| `FaultReset` | BOOL | output | `Y002` |
| `Always` | BOOL | internal | `M0` |
| `Healthy` | BOOL | internal | `M1` |
| `FwdEdge` | BOOL | internal | `M2` |
| `RevEdge` | BOOL | internal | `M3` |
| `ResetEdge` | BOOL | internal | `M4` |
| `PrevFwd` | BOOL | internal | `M5` |
| `PrevRev` | BOOL | internal | `M6` |
| `PrevReset` | BOOL | internal | `M7` |
| `RunFwd` | BOOL | internal | `M8` |
| `RunRev` | BOOL | internal | `M9` |
| `PendingFwd` | BOOL | internal | `M10` |
| `PendingRev` | BOOL | internal | `M11` |
| `SwitchReq` | BOOL | internal | `M12` |
| `ZeroSpeed` | BOOL | internal | `M13` |
| `SpeedSafe` | REAL | internal | `D4` |
| `SpeedScaled` | REAL | internal | `D6` |
| `WaitZero` | TON | instance | `T0` |

## Giao diện biến tần trừu tượng
Input StartFwd/StartRev/StopPB/ResetPB là nút mô phỏng. SpeedHz REAL do HMI mô phỏng cung cấp. Mẫu điều khiển xuất `DrvRun`, `DrvRev`, `FreqRef` (INT, 0.01 Hz) và `FaultReset` (xung). Nhận `DrvRunning`, `DrvFault`, `FreqOut` (INT, 0.01 Hz), `CommOK` từ adapter. Không có giao dịch truyền thông trực tiếp trong Ladder-IR.

Hợp đồng driver: Req vận hành là **mức giữ liên tục** `DrvRun`/`DrvRev` và setpoint cập nhật mỗi scan; không dùng xung Done/Error tại tầng ứng dụng. `FaultReset` là **xung một scan** theo cạnh lên của nút reset. Adapter phải đệm giao dịch, đồng bộ hoá ảnh trạng thái ở đầu mỗi scan, cập nhật ít nhất mỗi 100 ms theo cấu hình sa bàn; quá hạn phải hạ `CommOK`. Các write tới VFD có thể mất nhiều scan, adapter phải sắp thứ tự stop → xác nhận dừng → đảo chiều. Status không được coi là mới khi CommOK FALSE. Không giả định một lệnh IVDR hoàn tất trong một scan. `DrvRunning` chỉ phản ánh trạng thái đã xác thực, không suy từ `DrvRun`.

## Logic theo rung
Bắt cạnh Start để không chạy lại khi giữ nút qua lỗi. Chốt Pending khi yêu cầu hướng đối nghịch, bỏ Run hiện tại, chờ ZeroSpeed liên tục một giây rồi mới chốt hướng mới. Kẹp SpeedHz, nhân 100 và truncate để ra 0.01 Hz. FaultReset chỉ khi không chạy và còn liên lạc.

## An toàn, giả định và giới hạn
Hai lệnh Start đồng thời trong trạng thái nghỉ có thể tạo yêu cầu cạnh tranh; chương trình cần kiểm tra tình huống này qua invariants trước khi triển khai. StopOK TRUE khi khoẻ. Mất Enable/StopOK/CommOK hay DrvFault TRUE buộc bỏ run và huỷ yêu cầu đảo chiều, không tự khởi động lại khi hồi phục. Dừng khẩn cấp/STO là phần cứng độc lập ngoài mô hình. Cần adapter có watchdog độc lập với chu kỳ polling; cấp lệnh dừng VFD trên mất kết nối phải xác nhận với tích hợp thực tế. Các địa chỉ FX là gợi ý trong vùng D0–D6999/M0–M6999. REAL đầu vào hữu hạn, miền khuyến nghị −100..100 Hz, kẹp về 0..50 trước khi đổi sang INT; không sử dụng REAL EQ/NE. Cold start nonretentive.

## Ánh xạ sang hãng thật
Xem `vendor_drive.md` và nguồn `42ccf0ec3a21` tr.687–698, `59d55abddfe3` tr.349–353, `2858fe1bb0a9` tr.922–925, `e01b21f7169d` tr.580–581, `8d9225e42bea` tr.200–201, `40ed6fcc29a3` tr.39. Các bảng mã chạy/tần số của VFD cần kiểm theo model và tham số vận hành trước khi triển khai.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn, `testcases.json` là kiểm thử. Chỉ sinh `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` bằng:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_run_fwd_rev/program.ladder.json --out 30_templates/G06_drive/vfd_run_fwd_rev
```

## Kiểm thử
`python tools/evaluate_templates.py --group G06_drive --only vfd_run_fwd_rev --no-report`. Kiểm tra scan, bất biến, XSD và đột biến ghi trong `tracking/s39_review_sample.json`. `software_checked` chưa có build IDE hoặc thử PLC/biến tần thật.

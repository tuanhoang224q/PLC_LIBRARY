# Điều khiển mức bồn, bơm cấp và van xả

`tank_level_pump_valve` · GĐ 6.9 · `core_scan_v1` · software_checked

## Dùng cho

Sa bàn điều khiển mức bồn bằng bốn công tắc số, một bơm cấp, một van cấp và một van xả. Dựa trên mẫu pump_duty_standby và tank_mixing; chức năng và I/O tham khảo Project_02_Tank_Level (MIT).

## Biến và ánh xạ

| Biến | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| StopOK | X000 | I0.0 | Dừng khẩn NC, TRUE khi khoẻ |
| Reset | X001 | I0.1 | Nút reset |
| ModeAuto | X002 | I0.2 | TRUE Auto, FALSE Manual |
| LevelLowLow | X003 | I0.3 | Mức cạn bồn nhận |
| LevelLow | X004 | I0.4 | Ngưỡng bắt đầu nạp khi mất mức |
| LevelHigh | X005 | I0.5 | Ngưỡng dừng nạp |
| LevelHighHigh | X006 | I0.6 | Mức tràn |
| ManDrain | X007 | I0.7 | Nút giữ xả |
| ManFill | X010 | I1.0 | Nút giữ nạp (bổ sung) |
| SupplyLowOK | X011 | I1.1 | Mức nguồn hút đủ (bổ sung) |
| OverloadOK | X012 | I1.2 | Tiếp điểm bảo vệ quá tải (bổ sung) |
| PumpCmd | Y000 | Q0.0 | Bơm cấp |
| FillValve | Y001 | Q0.1 | Van cấp |
| DrainValve | Y002 | Q0.2 | Van xả |
| RunLamp | Y003 | Q0.3 | Đèn bơm |
| AlarmLamp | Y004 | Q0.4 | Đèn lỗi |
| DrainLamp | Y005 | Q0.5 | Đèn xả |
| ResetRise | M0 | M1.4 | Bit nội bộ |
| PrevReset | M1 | M1.5 | Bit nội bộ |
| SensorInvalid | M2 | M1.6 | Bit nội bộ |
| Healthy | M3 | M1.7 | Bit nội bộ |
| ResetOK | M4 | M2.0 | Bit nội bộ |
| Permit | M5 | M2.1 | Bit nội bộ |
| ManualReady | M6 | M2.2 | Bit nội bộ |
| AutoDemand | M7 | M2.3 | Bit nội bộ |
| FillRequest | M8 | M2.4 | Bit nội bộ |
| DrainRequest | M9 | M2.5 | Bit nội bộ |
| FaultOverflow | M10 | M0.1 | Bit nội bộ |
| FaultDryRun | M11 | M0.2 | Bit nội bộ |
| FaultSensor | M12 | M2.6 | Bit nội bộ |
| FaultOverload | M13 | M2.7 | Bit nội bộ |
| FaultFillTimeout | M14 | M1.2 | Bit nội bộ |
| FaultDrainTimeout | M15 | M1.3 | Bit nội bộ |
| FaultAny | M16 | M0.3 | Bit nội bộ |
| MasterEnable | M17 | M0.0 | Bit nội bộ |
| AutoMode | M18 | M0.4 | Bit nội bộ |
| ManualMode | M19 | M0.5 | Bit nội bộ |
| FillActive | M20 | M0.6 | Bit nội bộ |
| DrainActive | M21 | M0.7 | Bit nội bộ |
| TankEmpty | M22 | M1.0 | Bit nội bộ |
| TankFull | M23 | M1.1 | Bit nội bộ |
| FillTimer | T0 | DB_FillTimer | TON 120 s |
| DrainTimer | T1 | DB_DrainTimer | TON 180 s |

## Hoạt động

- Auto: bơm và van cấp bật khi Low FALSE; tự giữ khi Low TRUE, dừng khi High TRUE. Khi High mất nhưng Low còn TRUE, bơm vẫn dừng.
- Manual: giữ ManFill để nạp đến High, giữ ManDrain để xả đến khi LowLow FALSE. Hai nút cùng bật thì hai tải dừng. Phải nhả hai nút khi mới vào Manual.
- Tràn HighHigh, mất nước nguồn, quá tải, mức mâu thuẫn hoặc timeout đều tự giữ lỗi, tắt MCR và tất cả tải. Đèn báo sáng liên tục.
- Reset theo cạnh lên khi điều kiện khoẻ và nút tay nhả; giữ Reset chặn tải. Auto có thể chạy khi nhả Reset.

## Trình tự/trạng thái

R1-R5 bắt cạnh và xác nhận điều kiện. R6-R10 xác lập cho phép, nhu cầu Auto, Manual và khoá chéo theo ảnh tải scan trước. R11-R12 giám sát liên tục bằng TON. R13-R19 tự giữ và tổng hợp lỗi; R20 MCR. R21-R32 ghi tải và trạng thái. Chuyển trực tiếp từ nạp sang xả hoặc ngược lại có ít nhất một scan tắt cả hai tải.

## An toàn

StopOK FALSE dừng ngay trong scan, mất nước nguồn hoặc quá tải cũng vậy. Mức phải thoả HighHigh kéo theo High, High kéo theo Low, Low kéo theo LowLow. Không tự khởi động lại sau dừng khẩn/lỗi khi chưa có cạnh Reset hợp lệ. E-stop, bảo vệ quá tải, tràn, cạn nguồn và khoá chéo phải có mạch cứng độc lập theo thiết kế thiết bị.

## Khác bản gốc

Bản gốc dùng LowLow của bồn nhận cho giám sát chạy khô 5 s. Khi bồn nhận cạn, điều này có thể chặn quá trình nạp hợp lệ. Mẫu dùng SupplyLowOK riêng ở nguồn hút, trip tức thời khi mất mức; LowLow bồn nhận chỉ giới hạn xả. Giữ địa chỉ I/Q/M gốc, thêm ManFill, SupplyLowOK, OverloadOK và bit phụ. Bổ sung kiểm tra thứ tự công tắc, reset theo cạnh, khoá chéo, Manual có điều kiện nhả nút, giám sát timeout nạp/xả và đèn báo liên tục. Tự thiết kế Ladder-IR; không sao chép bản in Ladder.

## Giả định

Công tắc bồn nhận TRUE khi ngập. StopOK, SupplyLowOK, OverloadOK TRUE khi khoẻ. Timeout nạp 120 s, xả 180 s là tham số sa bàn. TON gọi mỗi scan, IN TRUE lần đầu ET=0; mất điều kiện đúng biên ưu tiên dừng timer. Tất cả bit không lưu khi cold start. Lệnh tải dùng làm đại diện trạng thái chạy; chưa có phản hồi contactor/van.

## Kiểm thử

- `python tools/ladder_ir.py validate 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json`: VALID.
- `python tools/ladder_ir.py export 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json --out 30_templates/G09_projects/tank_level_pump_valve`: EXPORTED; xuất lại giống byte. Trên Windows đặt newline LF trong tiến trình xuất để tuân thủ quy ước repo.
- `python tools/evaluate_templates.py --group G09_projects --only tank_level_pump_valve --no-report`: 34 kiểm tra đạt.
- `python tools/plc_validate.py --template tank_level_pump_valve`: ok true, 16/16 ca đạt.
- `python tools/plc_lint.py 30_templates/G09_projects/tank_level_pump_valve/program.ladder.json`: 0 error, 0 warning, 4 info L011 do chủ đích đọc ảnh scan trước.
- `python tools/mutate_templates.py --group G09_projects --only tank_level_pump_valve --all --targets ".*"`: 38/40; hai đột biến tương đương là bỏ /DrainValve tại r21 (r9 đã chặn) và /PumpCmd tại r23 (r7-r10 loại trừ yêu cầu nạp/xả). Giữ cả hai tiếp điểm dự phòng ngay ở coil tải.

## Nguồn

- f68fdb80e0e9, trang 1-2: Project_02_Tank_Level, bảng I/O và yêu cầu (MIT).
- 42ccf0ec3a21, trang 90-103, 185-193, 202-204: vùng nhớ, timer, tiếp điểm/OUT, ANB/ORB FX3U.
- 31932c6bc71b, trang 54-55: tiếp điểm, OUT, OUT T FX5U.
- 2858fe1bb0a9, trang 81-95, 201-206: vùng nhớ và TON S7-1200.
- 63b123cc9026, trang 40-41: TON IEC.

## Giới hạn

Chỉ dùng học tập và sa bàn; không phải chương trình an toàn. Không phát hiện cảm biến kẹt ở tổ hợp hợp lý, mất lưu lượng khi lệnh bơm vẫn bật, van kẹt, hoặc phản hồi contactor. Chưa kiểm tra trên IDE/PLC thật.

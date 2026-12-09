# Điều khiển bơm cấp theo mức hai ngưỡng

`level_onoff_control` - GĐ 6.4 - S37 luồng D - `analog_v1` - `software_checked`.

## Dùng cho

Mẫu học tập, sa bàn và khởi đầu thiết kế. Logic điều khiển là thiết kế nội bộ, phải thẩm định riêng cho quy trình thực tế.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Raw | INT | input | D0 |
| Level | REAL | input | D2 |
| StartLevel | REAL | input | D4 |
| StopLevel | REAL | input | D6 |
| HighLevel | REAL | input | D8 |
| Auto | BOOL | input | X000 |
| ManualRequest | BOOL | input | X001 |
| Enable | BOOL | input | X002 |
| DryRunOK | BOOL | input | X003 |
| OverloadOK | BOOL | input | X004 |
| SensorOK | BOOL | input | X005 |
| RangeOK | BOOL | internal | M0 |
| RawOK | BOOL | internal | M1 |
| AutoDemand | BOOL | internal | M2 |
| Pump | BOOL | output | Y000 |
| HighAlarm | BOOL | output | Y001 |

Giả định module **FX3U-4AD, mode 4, dòng 4-20 mA, RAW 0..4000** theo tài liệu `0c230f03bb59` trang PDF 98. Giá trị REAL đã chuẩn hóa ngoài mẫu, theo dải cảm biến thực tế. Không mặc định dải RAW cho mọi module, không coi D đầu vào là ảnh I/O phần cứng tự động. Cần cấu hình module, đọc buffer/module, phát hiện đứt dây và scale trong tầng I/O riêng. REAL dùng hai thanh ghi D liên tiếp bắt đầu từ địa chỉ chẵn.

## Công thức và rung

- `AutoDemand := Permit AND ((Level < StartLevel) OR (AutoDemand AND Level <= StopLevel))`, với `Permit = Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK`.
- `Pump := Permit AND ((Auto AND AutoDemand) OR (NOT Auto AND ManualRequest))`.
- `HighAlarm := (Level > HighLevel) OR (Level > 100)`. `RawOK` kiểm RAW INT trong 0..4000; `RangeOK` kiểm 0 <= Level <= 100 và 0 <= StartLevel < StopLevel <= 100, HighLevel trong 0..100. Phép so sánh dùng REAL, không EQ/NE.

| Rung | Hành động |
|---|---|
| r1 | Validate engineering-unit inputs |
| r2 | Validate mode-4 raw value |
| r3 | Auto hysteresis: on below Start, off above Stop |
| r4 | Pump output gated in both modes |
| r5 | High-level alarm, including out-of-range high |

## An toàn, giả định và giới hạn

- `Pump => Enable AND DryRunOK AND OverloadOK AND SensorOK AND RangeOK AND RawOK`. Chế độ Manual vẫn phải qua các điều kiện cho phép.
- Khi mất điều kiện cho phép, `AutoDemand` xóa; hồi phục giữa hai ngưỡng cần hạ mức dưới StartLevel để chạy lại.
- `SensorOK` do chẩn đoán bên ngoài cung cấp, vì đứt dây 4-20 mA có thể không nhận ra nếu chỉ xem REAL sau scale. `HighAlarm` không tự giữ, có thể cần cảnh báo riêng khi sensor lỗi.
- Cần bảo vệ chạy khô, tràn bồn và E-Stop phần cứng độc lập. Không dùng mẫu đơn lẻ để bảo vệ người và thiết bị.

- Mỗi scan 100 ms theo mô hình, xử lý rung từ trên xuống; biến BOOL và trạng thái không retentive khi cold start. Không sử dụng timer/PID; không có chia cho biến thiên có thể bằng 0.
- Lệnh output là lệnh logic để mô phỏng, chưa chứng minh điều kiện điện, lỗi tiếp điểm, trạng thái contactor hoặc chống tự khởi động trên thiết bị thực.

## Ánh xạ sang hãng thật

- FX3U/FX5: dùng bit trạng thái duy trì theo scan và compare REAL cho vùng hysteresis. Liên động output đặt sau logic tự giữ.

- FX3U: dùng FNC110 DECMP cho REAL compare, DEMOV cho REAL move, DEADD/DESUB/DEDIV cho phép toán. Xác thực module và số buffer trong GX Works.
- FX5: dùng floating-point compare/math cùng cấu hình module analog tương ứng trong GX Works3, xác nhận giá trị thang đo theo module lắp.
- S7-1200: có thể xử lý raw bằng NORM_X rồi SCALE_X, triển khai hysteresis và interlock bằng LAD/FBD; cần đánh giá mã lỗi analog trong cấu hình kênh.
- CODESYS: dùng REAL, toán học và bit nhớ scan với điều kiện bảo vệ; xác nhận ánh xạ I/O và runtime target.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. Chạy `python tools/ladder_ir.py export 30_templates/G04_analog/level_onoff_control/program.ladder.json --out 30_templates/G04_analog/level_onoff_control` để sinh `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`. `testcases.json` chứa các kịch bản và bất biến.

## Kiểm thử

4 kịch bản nhiều scan và trường hợp biên. Lệnh: `python tools/evaluate_templates.py --group G04_analog --only level_onoff_control --no-report`. Kiểm chứng schema, mô hình ST/IL, XSD và kiểm thử đột biến có ghi trong `tracking/s37_review_sample.json`. Mức `software_checked`, chưa build/import IDE hãng hoặc thử PLC thật.

## Nguồn (trang PDF 1-based đã đọc)

- `0c230f03bb59` trang 98: FX3U-4AD mode 4, 4-20 mA, 0..4000.
- `42ccf0ec3a21` trang 489: so sánh REAL bằng ECMP/DECMP.
- `42ccf0ec3a21` trang 507-510: cộng, trừ, nhân, chia REAL.
- `2858fe1bb0a9` trang 268-269: NORM_X/SCALE_X.

Ngưỡng, tính tự giữ và logic an toàn của ví dụ là thiết kế nội bộ, không phải công thức do manual xác nhận.

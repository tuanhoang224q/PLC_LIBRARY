# Gia nhiệt ON/OFF hai ngưỡng có khóa quá nhiệt

`temperature_onoff` - GĐ 6.4 - S37 luồng D - `analog_v1` - `software_checked`.

## Dùng cho

Mẫu học tập, sa bàn và khởi đầu thiết kế. Logic điều khiển là thiết kế nội bộ, phải thẩm định riêng cho quy trình thực tế.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Raw | INT | input | D0 |
| Temp | REAL | input | D2 |
| SP | REAL | input | D4 |
| Band | REAL | input | D6 |
| OverTempLimit | REAL | input | D8 |
| SensorFault | BOOL | input | X001 |
| Reset | BOOL | input | X002 |
| SPUsed | REAL | internal | D10 |
| HalfBand | REAL | internal | D12 |
| LowThreshold | REAL | internal | D14 |
| HighThreshold | REAL | internal | D16 |
| BandOK | BOOL | internal | M0 |
| TempOK | BOOL | internal | M1 |
| RawOK | BOOL | internal | M2 |
| HeatDemand | BOOL | internal | M3 |
| OverTempTrip | BOOL | internal | M4 |
| Heater | BOOL | output | Y000 |

Giả định module **FX3U-4AD, mode 4, dòng 4-20 mA, RAW 0..4000** theo tài liệu `0c230f03bb59` trang PDF 98. Giá trị REAL đã chuẩn hóa ngoài mẫu, theo dải cảm biến thực tế. Không mặc định dải RAW cho mọi module, không coi D đầu vào là ảnh I/O phần cứng tự động. Cần cấu hình module, đọc buffer/module, phát hiện đứt dây và scale trong tầng I/O riêng. REAL dùng hai thanh ghi D liên tiếp bắt đầu từ địa chỉ chẵn.

## Công thức và rung

- `SPUsed := MIN(150, MAX(0, SP))` thực hiện bằng `move` và hai rung compare+move REAL.
- `HalfBand := Band / 2.0`; `LowThreshold := SPUsed - HalfBand`; `HighThreshold := SPUsed + HalfBand`. Mẫu số 2.0 là hằng REAL khác 0.
- `HeatDemand := Permit AND ((Temp < LowThreshold) OR (HeatDemand AND Temp <= HighThreshold))`. Heater theo HeatDemand và interlock.
- `OverTempTrip` SET khi `Temp >= OverTempLimit`, RESET chỉ khi `Reset AND NOT SensorFault AND Temp < OverTempLimit`. SET chạy sau RESET nên lỗi hiện tại thắng. `RawOK` khi RAW INT 0..4000; `BandOK` khi 0 < Band <= 100; `TempOK` khi -50 <= Temp <= 200.

| Rung | Hành động |
|---|---|
| r1 | Copy requested SP when enabled |
| r2 | Clamp SP lower edge |
| r3 | Clamp SP upper edge |
| r4 | Require positive bounded band |
| r5 | Validate sensor engineering temperature |
| r6 | Validate mode-4 raw value |
| r7 | Calculate band half |
| r8 | Calculate low threshold |
| r9 | Calculate high threshold |
| r10 | Reset trip if cool and sensor healthy |
| r11 | Latch overtemp at limit |
| r12 | Heat-demand hysteresis |
| r13 | Heater must satisfy all interlocks |

## An toàn, giả định và giới hạn

- `Heater => Enable AND NOT SensorFault AND NOT OverTempTrip AND BandOK AND TempOK AND RawOK`. Giới hạn SP 0..150 °C, Band 0..100 °C (không nhận Band=0).
- **Bắt buộc có bộ giới hạn quá nhiệt và mạch cắt contactor độc lập phần cứng**, không phụ thuộc PLC hoặc phần mềm này. Dùng cảm biến lỗi, relay nhiệt và fail-safe được thiết kế/đánh giá riêng.
- Trip là tự giữ trong thời gian vận hành, nhưng cold start theo profile xóa trạng thái. Hệ thống thật cần lưu trip hoặc khóa an toàn phần cứng phù hợp.
- `Enable` FALSE giữ nguyên giá trị SPUsed và ngưỡng tính toán; ngắt Heater ngay. Cấu hình OverTempLimit thực tế phải nằm trong vùng an toàn của công nghệ; ví dụ không tự xác nhận cấu hình đó.

- Mỗi scan 100 ms theo mô hình, xử lý rung từ trên xuống; biến BOOL và trạng thái không retentive khi cold start. Không sử dụng timer/PID; không có chia cho biến thiên có thể bằng 0.
- Lệnh output là lệnh logic để mô phỏng, chưa chứng minh điều kiện điện, lỗi tiếp điểm, trạng thái contactor hoặc chống tự khởi động trên thiết bị thực.

## Ánh xạ sang hãng thật

- S7-1200/1500 có thể dùng NORM_X/SCALE_X đầu vào và logic ON/OFF hai ngưỡng; PID_Compact là phương án điều khiển khác sau khi thiết kế và tuning, không được triển khai bằng profile này.

- FX3U: dùng FNC110 DECMP cho REAL compare, DEMOV cho REAL move, DEADD/DESUB/DEDIV cho phép toán. Xác thực module và số buffer trong GX Works.
- FX5: dùng floating-point compare/math cùng cấu hình module analog tương ứng trong GX Works3, xác nhận giá trị thang đo theo module lắp.
- S7-1200: có thể xử lý raw bằng NORM_X rồi SCALE_X, triển khai hysteresis và interlock bằng LAD/FBD; cần đánh giá mã lỗi analog trong cấu hình kênh.
- CODESYS: dùng REAL, toán học và bit nhớ scan với điều kiện bảo vệ; xác nhận ánh xạ I/O và runtime target.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. Chạy `python tools/ladder_ir.py export 30_templates/G04_analog/temperature_onoff/program.ladder.json --out 30_templates/G04_analog/temperature_onoff` để sinh `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`. `testcases.json` chứa các kịch bản và bất biến.

## Kiểm thử

4 kịch bản nhiều scan và trường hợp biên. Lệnh: `python tools/evaluate_templates.py --group G04_analog --only temperature_onoff --no-report`. Kiểm chứng schema, mô hình ST/IL, XSD và kiểm thử đột biến có ghi trong `tracking/s37_review_sample.json`. Mức `software_checked`, chưa build/import IDE hãng hoặc thử PLC thật.

## Nguồn (trang PDF 1-based đã đọc)

- `0c230f03bb59` trang 98: FX3U-4AD mode 4, 4-20 mA, 0..4000.
- `42ccf0ec3a21` trang 489: so sánh REAL bằng ECMP/DECMP.
- `42ccf0ec3a21` trang 507-510: cộng, trừ, nhân, chia REAL.
- `2858fe1bb0a9` trang 268-269: NORM_X/SCALE_X.

Ngưỡng, tính tự giữ và logic an toàn của ví dụ là thiết kế nội bộ, không phải công thức do manual xác nhận.

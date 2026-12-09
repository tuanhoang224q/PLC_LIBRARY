# Chuyển raw analog sang phần nghìn bằng số nguyên

`scale_int_permille` - GĐ 6.4 - S37 luồng A - `analog_v1` - `software_checked`.

## Dùng cho

Sa bàn PLC cần đổi raw analog thành phần nghìn 0..1000 khi muốn tránh số thực. Logic ứng dụng là thiết kế nội bộ phục vụ học tập.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Raw | INT | input | D0 |
| RawMin | INT | input, initial 0 | D1 |
| RawMax | INT | input, initial 3200 | D2 |
| ConfigFault | BOOL | output | Y000 |
| RawWide | DINT | internal | D4-D5 |
| MinWide | DINT | internal | D6-D7 |
| MaxWide | DINT | internal | D8-D9 |
| Delta | DINT | internal | D10-D11 |
| Span | DINT | internal | D12-D13 |
| Numerator | DINT | internal | D14-D15 |
| Quotient | DINT | internal | D16-D17 |
| Permille | DINT | output | D18-D19 |

**Giả định module**: FX5 analog board chế độ 4-20 mA, raw **0..3200**, theo `6ea6d6739f2f` trang PDF 787. `RawMin` và `RawMax` là tham số đầu vào của ví dụ, giá trị mặc định 0/3200. Khi chuyển sang FX3U phải cấu hình đúng module AI và cấp raw vào D0; dải dữ liệu của FX3U-4AD/4AD-ADP phụ thuộc chế độ và cấu hình, không mặc định 0..3200.

## Công thức và rung

`Permille = LIMIT(0, TRUNC(((DINT)Raw - (DINT)RawMin) * 1000 / ((DINT)RawMax - (DINT)RawMin)), 1000)`.

Rung 1-2 đặt/xóa `ConfigFault` theo `RawMax <= RawMin` khi Enable bật. Rung 3-5 đổi INT sang DINT rõ ràng, rung 6-7 tính `Delta`, `Span`. Rung 8 nhân DINT với 1000; rung 9 DIV chỉ khi Enable, cấu hình hợp lệ và `Span != 0`; rung 10 LIMIT DINT vào 0..1000. Chia nguyên cắt về 0, sai số lượng tử `<1` phần nghìn khi nội suy bên trong dải. Khi cấu hình sai, giữ `Permille` cuối hợp lệ. EN FALSE giữ kết quả và bit lỗi.

**So sánh REAL**: cùng raw 1601/3200, cách REAL trả `500.3125` phần nghìn; số nguyên trả 500. Với raw 1, REAL `0.3125`, số nguyên 0. Cách REAL bảo lưu phần thập phân nhưng có sai số float32; DINT chia nguyên chủ động bỏ phần lẻ. Đối với raw -800 hoặc 3201, LIMIT buộc 0 hoặc 1000 nếu cấu hình hợp lệ. Cách này không tự phát hiện đứt dây.

## An toàn, giả định và giới hạn

- Dùng DINT trước phép nhân vì INT có thể tràn với raw lớn. Dải INT đầu vào -32768..32767 bảo đảm độ lớn `(Raw - RawMin)*1000` tối đa 65,535,000 trong DINT.
- Cấu hình `RawMax <= RawMin` bao gồm chia 0 hoặc đảo dải, báo lỗi và giữ kết quả. Khi cấu hình hợp lệ trở lại, tự tính tiếp.
- Raw ngoài dải được kẹp ra 0..1000. Board FX5 có thể kẹp raw khi quá dải, nên phải sử dụng cờ diagnostic kênh và đường bảo vệ độc lập trong triển khai thật.
- Mô hình scan 100 ms lý tưởng, không có lọc, timer hoặc mảng. Không sử dụng làm chức năng an toàn máy. Chưa có kiểm thử trên PLC thực tế.

## Ánh xạ sang hãng thật

- FX3U: dùng chuyển INT sang DINT, DSUB, DMUL, DDIV cùng giới hạn DINT tương đương; đọc raw qua tầng cấu hình module analog. Kiểm địa chỉ D đôi và vùng tạm lệnh.
- FX5: dùng bộ phép tính DINT/giới hạn tương ứng trên iQ-F và board analog được cấu hình thực tế.
- S7-1200: có thể dùng số học DINT với `LIMIT`; nếu dùng `NORM_X`/`SCALE_X`, tính theo REAL và kiểm định cách làm tròn khi đổi sang số nguyên.
- CODESYS: phép tính DINT và chia nguyên có điều kiện như `program.st`; chú ý ngữ nghĩa TRUNC khi so với bản REAL.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn, `testcases.json` là dữ liệu kiểm. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` sinh bằng exporter.

`python tools/ladder_ir.py export 30_templates/G04_analog/scale_int_permille/program.ladder.json --out 30_templates/G04_analog/scale_int_permille`

## Kiểm thử

Biên raw 0/3200, giá trị trong/ngoài dải, dải âm, thay đổi RawMin/RawMax, cấu hình đảo/0 và EN FALSE. `python tools/evaluate_templates.py --group G04_analog --only scale_int_permille --no-report`. Kết quả XSD và kiểm thử đột biến nằm ở `tracking/s37_review_sample.json`. Mức `software_checked` chỉ xác nhận trên mô hình.

## Nguồn (doc_id và trang PDF 1-based đã đọc)

- `6ea6d6739f2f` trang 787: FX5 analog board 4-20 mA, raw 0..3200 và giới hạn/kẹp.
- `42ccf0ec3a21` trang 280: phép DIV số nguyên; trang 519: chuyển kiểu số (tham khảo).
- `2858fe1bb0a9` trang 268: cách chuẩn hóa và scale với NORM_X/SCALE_X để đối chiếu.

Công thức phần nghìn, lựa chọn ngưỡng và xử lý lỗi là thiết kế nội bộ.

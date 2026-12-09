# Chuyển đổi dòng 4-20 mA sang bar

`scale_4_20ma` - GĐ 6.4 - S37 luồng A - `analog_v1` - `software_checked`.

## Dùng cho

Sa bàn cảm biến áp suất 4-20 mA, dải kỹ thuật 0.0..10.0 bar. Logic ứng dụng là thiết kế nội bộ để học tập và khởi đầu triển khai.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Raw | INT | input | D0 |
| SensorFault | BOOL | output | Y000 |
| RawReal | REAL | internal | D2-D3 |
| Normalized | REAL | internal | D4-D5 |
| SpanEU | REAL | internal | D6-D7 |
| LoEU | REAL | internal, initial 0.0 | D8-D9 |
| HiEU | REAL | internal, initial 10.0 | D10-D11 |
| Scaled | REAL | internal | D12-D13 |
| ValueEU | REAL | output | D14-D15 |

**Giả định module**: Mitsubishi FX5 analog board ở chế độ dòng 4-20 mA, **raw danh định 0..3200** theo `6ea6d6739f2f` trang PDF 787. FX3U ở bảng chỉ là ánh xạ vùng nhớ của chương trình đã xuất. Muốn chạy trên FX3U phải dùng module analog FX3U tương ứng, xác nhận dải đo và viết tầng đọc buffer/module đưa kết quả vào `D0`. Không mặc định dải 0..3200 cho mọi module FX3U. Bit `Y000` chỉ là ví dụ xuất cảnh báo, cần liên kết với bảo vệ phù hợp.

## Công thức và rung

`Normalized = REAL(Raw) / 3200.0`; `ValueEU = LoEU + Normalized * (HiEU - LoEU)`. Mặc định `LoEU=0.0`, `HiEU=10.0` bar. Rung 1-2 SET/RESET lỗi nếu `Enable` và raw ngoài/trong 0..3200. Rung 3-7 chuyển kiểu và thực hiện số học REAL, rung 8 ghi kết quả, rung 9-10 kẹp REAL bằng so sánh và MOVE ở hai biên. Mỗi rung có một action. Mẫu số 3200.0 cố định khác 0. `Enable=FALSE` giữ mọi kết quả và lỗi. Khi `SensorFault=TRUE`, giữ `ValueEU` cuối hợp lệ, khi raw trở lại dải và Enable bật thì tự phục hồi.

## An toàn, giả định và giới hạn

- Board FX5 có thể **kẹp giá trị raw ngoài dải**, theo trang 787. Vì vậy raw 0 hoặc 3200 cũng có thể là tín hiệu bị kẹp. Không thể bảo đảm phát hiện đứt dây/underrange từ raw đơn lẻ. Các giá trị raw âm (ví dụ -800 khi mất dòng nếu module cung cấp) mới kích hoạt `SensorFault` theo ngưỡng `<0` của thiết kế nội bộ. Cần thêm diagnostic/status từ module, giám sát tín hiệu hoặc thiết kế failsafe ở hệ thật.
- Dải kỹ thuật LoEU/HiEU là biến internal khởi tạo, giả định `LoEU <= HiEU` và không bị ghi trực tuyến ngoài chương trình. Không dùng giá trị áp suất để kích hoạt thiết bị nguy hiểm trực tiếp.
- Trình tự scan 100 ms lý tưởng, tính mỗi scan có Enable. Không lọc nhiễu hoặc phát hiện lỗi bám giá trị; mất Enable giữ trạng thái và lỗi. Warm restart, sai số ADC, điện trở shunt, cấu hình kênh và điều kiện an toàn máy cần xác minh trên phần cứng.

## Ánh xạ sang hãng thật

- FX3U: đọc kênh đã cấu hình của FX3U-4AD/4AD-ADP bằng lệnh/tham số đúng manual, rồi dùng FLT/EDIV/DEMUL/DEADD và DECMP tương đương trên dữ liệu REAL. Xác minh kiểu float và vùng D đôi.
- FX5: analog board 4-20 mA 0..3200 trong cấu hình đã giả định. GX Works3 có thể dùng chuyển kiểu, DIV/MUL/ADD và giới hạn số thực hoặc các khối scaling tương đương.
- S7-1200: cấu hình dải raw thực của AI, dùng `NORM_X` rồi `SCALE_X` và chặn dải, kết hợp diagnostic channel. Không chép hằng raw của FX5 sang S7-1200.
- CODESYS: `INT_TO_REAL`, phép toán REAL, hai phép so sánh và phép gán có điều kiện như `program.st`. Kiểm thử phiên bản thư viện và liên kết I/O khi triển khai.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn; `testcases.json` là kiểm thử. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` do công cụ xuất tự động.

`python tools/ladder_ir.py export 30_templates/G04_analog/scale_4_20ma/program.ladder.json --out 30_templates/G04_analog/scale_4_20ma`

## Kiểm thử

Test kiểm biên 0/3200, giữa dải, âm, vượt max, giữ kết quả khi lỗi và EN FALSE, phục hồi sau lỗi. REAL dùng dung sai tuyệt đối. `python tools/evaluate_templates.py --group G04_analog --only scale_4_20ma --no-report`. XSD PLCopen TC6 2.01 và kiểm thử đột biến ghi trong `tracking/s37_review_sample.json`. Xác nhận `software_checked`, chưa build bằng IDE hoặc chạy PLC.

## Nguồn (doc_id và trang PDF 1-based đã đọc)

- `6ea6d6739f2f` trang 787: FX5 analog board dòng 4-20 mA, raw danh định 0..3200 và hiện tượng kẹp.
- `42ccf0ec3a21` trang 280: DIV; trang 519: chuyển REAL sang số nguyên (đối chiếu giới hạn kiểu).
- `2858fe1bb0a9` trang 268: NORM_X/SCALE_X.

Các ngưỡng lỗi và cách giữ giá trị là thiết kế ứng dụng nội bộ.

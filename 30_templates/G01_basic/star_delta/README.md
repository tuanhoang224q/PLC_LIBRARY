# Khởi động sao-tam giác có khoảng hở chuyển mạch

`star_delta` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Giảm dòng khởi động động cơ không đồng bộ ba pha công suất vừa (động cơ đấu tam giác khi chạy).

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE khi nút Stop (NC) không bị nhấn |
| OverloadOK | BOOL | Input | X002 | TRUE khi rơ-le nhiệt chưa tác động |
| KM_Main | BOOL | Output | Y000 |  |
| KM_Star | BOOL | Output | Y001 |  |
| KM_Delta | BOOL | Output | Y002 |  |
| Run | BOOL | Nội bộ | M0 |  |
| StarTimer | TON | Timer | T0 |  |
| GapTimer | TON | Timer | T1 |  |

## Hoạt động
- StartPB tạo lệnh Run (tự giữ). KM_Main và KM_Star hút, động cơ chạy sao.
- Sau StarTimer 5 s, KM_Star nhả. GapTimer tạo khoảng hở 200 ms rồi KM_Delta hút.
- Khoá chéo trong chương trình: KM_Star chỉ hút khi KM_Delta nhả và ngược lại. Mỗi lần dừng rồi chạy lại đều bắt đầu từ sao.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT Run | `(StopOK AND OverloadOK AND (StartPB OR Run))` | Lệnh chạy tự giữ; StopOK/OverloadOK ưu tiên. |
| r2 | TON StarTimer 5000 ms | `Run` | Thời gian chạy sao 5 s. |
| r3 | TON GapTimer 200 ms | `StarTimer.Q` | Khoảng hở 200 ms sau khi nhả sao, trước khi đóng tam giác. |
| r4 | OUT KM_Star | `(Run AND NOT StarTimer.Q AND NOT KM_Delta)` | Sao: chỉ khi chưa hết thời gian sao và tam giác đang nhả. |
| r5 | OUT KM_Delta | `(Run AND GapTimer.Q AND NOT KM_Star)` | Tam giác: sau khoảng hở và khi sao đã nhả (KM_Star đã cập nhật ở r4). |
| r6 | OUT KM_Main | `Run` | Contactor nguồn đóng suốt thời gian chạy. |

## Đấu nối và an toàn
- BẮT BUỘC khoá chéo cứng giữa KM_Star và KM_Delta (tiếp điểm phụ NC chéo).
- Đây là chuyển mạch hở (open transition): trong khoảng hở động cơ mất nguồn và có thể có xung dòng khi đóng tam giác. Chỉnh thời gian sao theo tốc độ thực tế.
- Khoảng hở 200 ms là bội số 100 ms nhỏ nhất hợp lý của T0–T191. Muốn 50–100 ms thì phải dùng timer 10 ms, nằm ngoài profile core_scan_v1.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- Thiết kế nội bộ: kho chưa có tài liệu mạch sao-tam giác; chỉ trích nguồn cho timer/tiếp điểm và yêu cầu khoá chéo cứng.
- BẮT BUỘC khoá chéo cứng giữa KM_Star và KM_Delta (tiếp điểm phụ NC chéo), giống mạch đảo chiều.
- Khoảng hở 200 ms là bội số 100 ms nhỏ nhất hợp lý của T0–T191; nếu cần 50–100 ms phải dùng timer 10 ms (ngoài profile core_scan_v1).
- Thời gian sao 5 s là ví dụ; chỉnh theo tải. Mẫu chuyển mạch hở (open transition), không có giám sát dòng/tốc độ.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/star_delta/program.ladder.json --out 30_templates/G01_basic/star_delta`

## Kiểm thử

3 kịch bản; bất biến kiểm tra mọi scan: `NOT (KM_Star AND KM_Delta)`, `NOT (KM_Star AND NOT KM_Main)`, `NOT (KM_Delta AND NOT KM_Main)`.
- trình tự sao → hở → tam giác
- dừng giữa chừng rồi khởi động lại bắt đầu từ sao
- quá tải trong pha sao

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

> Thiết kế nội bộ: kho chưa có tài liệu mạch sao-tam giác. Nguồn trích chỉ cho timer, tiếp điểm và yêu cầu khoá chéo. Kiểm thử đột biến: bỏ tiếp điểm KM_Star ở rung tam giác không làm test fail, vì GapTimer chỉ chạy sau khi sao đã nhả. Khoá chéo vẫn được giữ làm lớp bảo vệ thứ hai.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 16bc81d5945a FX3G User's Manual Hardware, tr.187
- 9a2f5b0ba897 FX5 User's Manual Hardware, tr.217

# Khởi động/dừng động cơ tự giữ, có rơ-le nhiệt và đèn báo

`motor_start_stop` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Bơm, quạt, băng tải chạy một chiều, điều khiển bằng nút Start/Stop tại chỗ.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE khi nút Stop (NC) không bị nhấn |
| OverloadOK | BOOL | Input | X002 | TRUE khi rơ-le nhiệt chưa tác động |
| KM | BOOL | Output | Y000 |  |
| RunLamp | BOOL | Output | Y001 |  |
| TripLamp | BOOL | Output | Y002 |  |

## Hoạt động
- Nhấn StartPB: KM hút và tự giữ qua tiếp điểm KM.
- StopOK hoặc OverloadOK về FALSE (nhấn Stop, đứt dây, rơ-le nhiệt tác động) thì KM nhả ngay. Dừng luôn ưu tiên hơn Start.
- TripLamp sáng khi rơ-le nhiệt tác động. Sau khi reset rơ-le, động cơ không tự chạy lại.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT KM | `(StopOK AND OverloadOK AND (StartPB OR KM))` | Tự giữ: StartPB hoặc tiếp điểm KM duy trì; mất StopOK/OverloadOK ưu tiên ngắt. |
| r2 | OUT RunLamp | `KM` | Đèn chạy theo lệnh contactor (nên dùng tiếp điểm phụ KM nếu cần phản hồi thật). |
| r3 | OUT TripLamp | `NOT OverloadOK` | Đèn báo quá tải khi rơ-le nhiệt tác động. |

## Đấu nối và an toàn
- Nút Stop dùng tiếp điểm NC → X001 (StopOK). Tiếp điểm rơ-le nhiệt 95-96 (NC) → X002 (OverloadOK).
- Nên nối thêm tiếp điểm rơ-le nhiệt nối tiếp cuộn KM ngoài PLC để ngắt kể cả khi PLC lỗi.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- Sau khi rơ-le nhiệt reset, động cơ KHÔNG tự chạy lại; phải nhấn StartPB.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/motor_start_stop/program.ladder.json --out 30_templates/G01_basic/motor_start_stop`

## Kiểm thử

3 kịch bản; bất biến kiểm tra mọi scan: `NOT (KM AND NOT StopOK)`, `NOT (KM AND NOT OverloadOK)`.
- khởi động và tự giữ
- dừng ưu tiên khi nhấn đồng thời
- quá tải ngắt và không tự chạy lại

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193

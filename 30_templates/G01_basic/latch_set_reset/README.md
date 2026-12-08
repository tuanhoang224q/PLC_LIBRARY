# Tự giữ bằng SET/RST, reset ưu tiên

`latch_set_reset` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Tự giữ bằng lệnh SET/RST thay cho mạch tự giữ OUT, ví dụ bơm, van, cờ trạng thái.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 |  |
| StopOK | BOOL | Input | X001 | TRUE khi nút Stop (NC) không bị nhấn |
| FaultOK | BOOL | Input | X002 | TRUE khi không có lỗi |
| Pump | BOOL | Output | Y000 |  |

## Hoạt động
- StartPB → SET Pump. Pump giữ ON sau khi nhả nút.
- StopOK hoặc FaultOK về FALSE → RST Pump.
- RST đặt sau SET nên reset ưu tiên: nhấn Start và Stop cùng lúc thì Pump vẫn OFF. Đảo thứ tự hai rung sẽ thành set ưu tiên (không an toàn).

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | SET Pump | `StartPB` | SET khi nhấn StartPB. |
| r2 | RST Pump | `(NOT StopOK OR NOT FaultOK)` | RST đặt SAU SET nên reset thắng khi cùng lúc. |

## Đấu nối và an toàn
- Không ghi Pump bằng OUT ở chỗ khác (duplicate coil). Không dùng vùng có lưu (FX3U M500 trở lên mặc định có lưu) cho lệnh chạy.
- So với motor_start_stop: SET/RST dễ đọc khi điều kiện set/reset phức tạp hoặc nằm ở nhiều nơi, nhưng phải giữ đúng thứ tự rung.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- Thứ tự rung quyết định ưu tiên: RST ở sau SET nên reset ưu tiên. Đảo thứ tự sẽ thành set ưu tiên.
- Không dùng vùng M/Y có lưu (FX3U M500 trở đi mặc định có lưu): sau mất điện Pump phải về OFF.
- Không ghi Pump bằng OUT ở nơi khác (duplicate coil).

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/latch_set_reset/program.ladder.json --out 30_templates/G01_basic/latch_set_reset`

## Kiểm thử

2 kịch bản; bất biến kiểm tra mọi scan: `NOT (Pump AND NOT StopOK)`, `NOT (Pump AND NOT FaultOK)`.
- set giữ sau khi nhả nút
- reset ưu tiên khi nhấn đồng thời

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.216–217

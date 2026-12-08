# Chạy nhấp (jog) và chạy liên tục

`jog_run` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Chỉnh vị trí băng tải, máy cắt, máy cuốn: cần chạy nhấp khi căn chỉnh và chạy liên tục khi sản xuất.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| JogPB | BOOL | Input | X000 |  |
| StartPB | BOOL | Input | X001 |  |
| StopOK | BOOL | Input | X002 | TRUE khi nút Stop (NC) không bị nhấn |
| OverloadOK | BOOL | Input | X003 | TRUE khi rơ-le nhiệt chưa tác động |
| KM | BOOL | Output | Y000 |  |
| RunLatch | BOOL | Nội bộ | M0 |  |

## Hoạt động
- Giữ JogPB: động cơ chạy, nhả thì dừng. Jog không tự giữ.
- Nhấn StartPB: RunLatch tự giữ và động cơ chạy liên tục.
- Nhấn JogPB khi đang chạy liên tục sẽ huỷ tự giữ: động cơ chạy theo nút jog rồi dừng khi nhả.
- StopOK/OverloadOK ưu tiên cả jog lẫn chạy liên tục.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT RunLatch | `(StopOK AND OverloadOK AND NOT JogPB AND (StartPB OR RunLatch))` | Chạy liên tục tự giữ; nhấn JogPB huỷ tự giữ. |
| r2 | OUT KM | `(StopOK AND OverloadOK AND (RunLatch OR JogPB))` | Động cơ chạy khi tự giữ hoặc khi đang giữ JogPB. |

## Đấu nối và an toàn
- Nếu jog để căn chỉnh máy có vùng nguy hiểm, cân nhắc thêm công tắc chọn chế độ có khoá và tốc độ jog thấp (biến tần). Phần này ngoài phạm vi mẫu.

## Giả định
- StopOK và OverloadOK là TRUE khi mạch khoẻ (nút Stop NC không bị nhấn, rơ-le nhiệt chưa tác động). Đứt dây đọc thành FALSE nên máy dừng.
- Mạch dừng khẩn cấp (E-Stop) phải là mạch cứng/relay an toàn ngoài PLC; mẫu này không thay thế chức năng an toàn.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Kiểm tra module I/O thực tế trước khi dùng.
- Nhấn JogPB khi đang chạy liên tục sẽ huỷ tự giữ: động cơ chạy theo nút jog rồi dừng khi nhả.
- Trong PLC không có hiện tượng "đua tiếp điểm" của mạch relay jog cổ điển vì tự giữ được tính lại mỗi scan.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/jog_run/program.ladder.json --out 30_templates/G01_basic/jog_run`

## Kiểm thử

3 kịch bản; bất biến kiểm tra mọi scan: `NOT (KM AND NOT StopOK)`, `NOT (RunLatch AND JogPB)`.
- jog chỉ chạy khi giữ nút
- chạy liên tục và jog huỷ tự giữ
- stop thắng jog

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.185–193

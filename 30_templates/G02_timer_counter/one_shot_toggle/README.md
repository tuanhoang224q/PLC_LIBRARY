# Một nút nhấn đảo trạng thái đèn (one-shot toggle)

`one_shot_toggle` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Đèn chiếu sáng, đèn báo hoặc tải không nguy hiểm điều khiển bằng một nút nhấn.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| PushPB | BOOL | Input | X000 | Nút nhấn NO |
| Pulse | BOOL | Nội bộ | M0 | Xung một scan ở cạnh lên |
| InPrev | BOOL | Nội bộ | M1 | Giá trị input đã quan sát |
| Light | BOOL | Output | Y000 | Lệnh đèn |

## Hoạt động
- Cạnh FALSE → TRUE tạo Pulse đúng một scan trước khi cập nhật InPrev.
- Pulse TRUE → đảo Light; Pulse FALSE → giữ trạng thái. Nhả nút chỉ cho phép nhận cạnh mới, không đảo Light.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT Pulse | `(PushPB AND NOT InPrev)` | Phát hiện cạnh lên bằng input hiện tại và bit nhớ scan trước. |
| r2 | OUT InPrev | `PushPB` | Cập nhật bộ nhớ sau khi tính Pulse. |
| r3 | OUT Light | `((Pulse AND NOT Light) OR (NOT Pulse AND Light))` | Đảo Light nếu Pulse; giữ Light nếu không có Pulse. |

## Đấu nối và an toàn
- Nút nhấn NO → X000; Y000 cấp đèn qua phần tử đóng cắt phù hợp điện áp và dòng.
- Không dùng mẫu toggle làm chức năng E-Stop hoặc cho phép tự khởi động máy nguy hiểm. E-Stop phải dùng mạch cứng an toàn độc lập.

## Giả định
- Thiết kế nội bộ dựa trên ví dụ ALT và bit phụ trong manual FX3.
- Cold start Light, InPrev và Pulse đều FALSE. Nếu nút đã giữ ở scan đầu, coi là một lần nhấn.
- Profile không có lệnh cạnh độc lập hoặc XOR; dùng bit nhớ và hai nhánh series/parallel, một coil normal duy nhất cho Light.
- Không lọc dội tiếp điểm. Cạnh phải được PLC quan sát; xung ngắn giữa hai scan có thể bị bỏ qua. Dùng lọc input hoặc debounce thích hợp khi triển khai.
- Không dùng timer/counter, trạng thái không lưu qua mất nguồn.

### Lệnh riêng trên PLC đích
- FX3U: dùng ALTP Y000 trực tiếp trên cạnh lên X000 hoặc PLS M0 rồi ALT Y000 với M0 là điều kiện. ALT liên tục sẽ đảo mỗi scan nếu giữ nút (42ccf0ec3a21 tr.213–214, 413–414). FX5 hỗ trợ PLS và ALTP (31932c6bc71b tr.158–159, 163–164).
- IEC/CODESYS dùng R_TRIG(CLK := PushPB), rồi đảo Light khi Q TRUE; Siemens dùng R_TRIG với instance DB riêng (63b123cc9026 tr.38–39; 2858fe1bb0a9 tr.199–200). Gọi mỗi scan, kiểm tra khởi tạo/retention.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0; sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/one_shot_toggle/program.ladder.json --out 30_templates/G02_timer_counter/one_shot_toggle`

## Kiểm thử

3 kịch bản, 83 scan; bất biến mỗi scan: `NOT (Pulse AND NOT PushPB)`, `NOT (PushPB AND NOT InPrev)`, `NOT (InPrev AND NOT PushPB)`.
- giữ nút 20 scan chỉ đổi một lần, nhả rồi nhấn lại
- cold start không nhấn và ba cạnh liên tiếp
- cold start lần mới khi nút giữ, nhả không đảo

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only one_shot_toggle --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21, tr.185–193: Tiếp điểm NO/NC và coil OUT.
- 42ccf0ec3a21, tr.213–214: PLS phát xung một scan ở cạnh lên.
- 42ccf0ec3a21, tr.413–414: ALT/ALTP và ví dụ đảo trạng thái bằng bit M, nút nhấn.
- 63b123cc9026, tr.38–39: IEC R_TRIG với Q := CLK AND NOT M, sau đó M := CLK.
- 2858fe1bb0a9, tr.199–200: Siemens R_TRIG, bộ nhớ cạnh trong DB.
- 31932c6bc71b, tr.158–159: FX5 PLS.
- 31932c6bc71b, tr.163–164: FX5 ALT/ALTP.

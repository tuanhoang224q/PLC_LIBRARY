# Đèn giao thông ngã tư hai hướng A/B có toàn đỏ

`traffic_crossroad` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Mô phỏng, đào tạo Ladder và PLC thí nghiệm/sa bàn. Logic ứng dụng là thiết kế nội bộ; nguồn tài liệu chỉ xác nhận lệnh và cấu trúc lập trình theo bước.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| Run | BOOL | Input | X000 | Công tắc duy trì |
| AGreen | BOOL | Output | Y000 |  |
| AYellow | BOOL | Output | Y001 |  |
| ARed | BOOL | Output | Y002 |  |
| BGreen | BOOL | Output | Y003 |  |
| BYellow | BOOL | Output | Y004 |  |
| BRed | BOOL | Output | Y005 |  |
| CycleDone | BOOL | Nội bộ | M0 | Bit reset vòng ở scan sau |
| AGreenTimer | TON | Timer | T0 | 10000 ms |
| AYellowTimer | TON | Timer | T1 | 3000 ms |
| ClearABTimer | TON | Timer | T2 | 1000 ms |
| BGreenTimer | TON | Timer | T3 | 10000 ms |
| BYellowTimer | TON | Timer | T4 | 3000 ms |
| ClearBATimer | TON | Timer | T5 | 1000 ms |

## Hoạt động
- Run ON: A xanh 10 s → A vàng 3 s → toàn đỏ 1 s → B xanh 10 s → B vàng 3 s → toàn đỏ 1 s → lặp.
- Mỗi hướng có đúng một đèn sáng. Hướng B xanh/vàng còn có tiếp điểm khoá chéo A; mỗi hướng đỏ khi đèn xanh/vàng của nó tắt.
- Run OFF lập tức toàn đỏ, reset chuỗi TON; Run ON lại từ A xanh. Đây là lệnh mô phỏng khi CPU và nguồn còn hoạt động.
- Ở mô hình 100 ms, khoảng toàn đỏ A→B dài 10 scan (1,0 s); B→A dài 11 scan (1,1 s). A xanh vòng đầu 10,0 s, sau reset 10,1 s. Các pha khác đúng preset.
- Night/FlashYellow đồng thời hai hướng không được thêm vì vi phạm bất biến bắt buộc cấm hai hướng cùng xanh/vàng ở mọi scan.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON AGreenTimer 10000 ms | `(Run AND NOT CycleDone)` | Pha A xanh 10 s. |
| r2 | TON AYellowTimer 3000 ms | `AGreenTimer.Q` | Pha A vàng 3 s. |
| r3 | TON ClearABTimer 1000 ms | `AYellowTimer.Q` | Khoảng toàn đỏ trước khi chuyển A sang B: 1 s. |
| r4 | TON BGreenTimer 10000 ms | `ClearABTimer.Q` | Pha B xanh 10 s. |
| r5 | TON BYellowTimer 3000 ms | `BGreenTimer.Q` | Pha B vàng 3 s. |
| r6 | TON ClearBATimer 1000 ms | `BYellowTimer.Q` | Khoảng toàn đỏ trước khi chuyển B sang A: 1 s. |
| r7 | OUT CycleDone | `ClearBATimer.Q` | Kết thúc chu kỳ; reset chuỗi TON ở scan sau. |
| r8 | OUT AGreen | `(Run AND NOT AGreenTimer.Q)` | A xanh đầu chu kỳ. |
| r9 | OUT AYellow | `(Run AND AGreenTimer.Q AND NOT AYellowTimer.Q)` | A vàng trước khoảng toàn đỏ. |
| r10 | OUT ARed | `(NOT AGreen AND NOT AYellow)` | A đỏ nếu A không xanh/vàng, kể cả Run OFF. |
| r11 | OUT BGreen | `(Run AND ClearABTimer.Q AND NOT BGreenTimer.Q AND NOT AGreen AND NOT AYellow)` | B xanh sau toàn đỏ và khi A không xanh/vàng. |
| r12 | OUT BYellow | `(Run AND BGreenTimer.Q AND NOT BYellowTimer.Q AND NOT AGreen AND NOT AYellow)` | B vàng và khoá chéo với A. |
| r13 | OUT BRed | `(NOT BGreen AND NOT BYellow)` | B đỏ nếu B không xanh/vàng, kể cả Run OFF. |

## Đấu nối và an toàn
- Công tắc Run → X000, các Y → đèn thử điện áp phù hợp; kiểm tra module, nguồn và dòng tải.
- Điều khiển giao thông thật phải dùng bộ điều khiển tín hiệu giao thông chuyên dụng đạt quy chuẩn địa phương, có giám sát xung đột xanh-xanh độc lập (conflict monitor). Mẫu này không thay thế thiết bị đó.
- Tải có nguy hiểm khi đóng đồng thời phải có khoá chéo cứng ngoài PLC. E-Stop của sa bàn phải là mạch an toàn cứng ngoài PLC; mẫu không đảm nhiệm E-Stop.
- FX3U có thể biểu diễn chuỗi pha bằng STL với state relay S (42ccf0ec3a21 tr.97–98). FX5 có SFC (51d7829ad405 tr.7) và FB TON/TON_10 (31932c6bc71b tr.1393). Siemens S7-1500 có GRAPH, S7-1200 dùng LAD với IEC TON và instance DB riêng (fed04eaddbee tr.11; 2858fe1bb0a9 tr.201). Đây là lựa chọn triển khai tuần tự cho sa bàn; phải kiểm tra thời gian và ánh xạ trên CPU đích.

## Giả định
- Chỉ dùng học tập, mô phỏng hoặc PLC thí nghiệm/sa bàn; thiết kế nội bộ.
- Điều khiển giao thông thật phải dùng bộ điều khiển tín hiệu giao thông chuyên dụng đạt quy chuẩn địa phương, có giám sát xung đột xanh-xanh độc lập (conflict monitor). Mẫu này không thay thế thiết bị đó.
- Tải có nguy hiểm khi đóng đồng thời phải có khoá chéo cứng ngoài PLC. E-Stop của sa bàn phải là mạch an toàn cứng ngoài PLC; mẫu không đảm nhiệm E-Stop.
- Run là công tắc duy trì cho phép mô phỏng. Địa chỉ X/Y bát phân chỉ là ví dụ; các biến không lưu. Nếu bổ sung tín hiệu StopOK hoặc bảo vệ …OK thì TRUE khi khoẻ.
- Preset cố định, bội 100 ms; chỉ đọc Q sau rung gọi timer, không dùng ET/CV, không đổi preset khi chạy.
- Mô hình 100 ms: scan TRUE đầu tiên của TON có ET=0, Q lên ở scan thứ P/100+1 (đếm từ 1). Chu kỳ reset timer thêm tối đa 1 scan vào từng pha liền kề; thời gian thực phụ thuộc CPU, scan và cập nhật I/O.
- Run OFF: cả hai hướng đỏ trong mô hình có nguồn; khi bật lại khởi đầu A xanh. Mất nguồn không bảo đảm đỏ; không có thời gian toàn đỏ khởi động riêng.
- Night nhấp nháy đồng thời hai đèn vàng không được triển khai vì vi phạm bất biến vô điều kiện cấm A xanh/vàng cùng lúc B xanh/vàng.
- Mô hình 100 ms: A xanh đầu 100 scan, sau reset 101 scan; A vàng 30; toàn đỏ A→B 10; B xanh 100; B vàng 30; toàn đỏ B→A 11 scan. Sai lệch +1 scan ở hai pha liền kề reset vòng.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0; sửa tại đây và export lại. |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U để nhập vào GX Works |
| program.plcopen.xml | PLCopen LD TC6 2.01 |
| siemens_lad.md | Mô tả network LAD TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/traffic_crossroad/program.ladder.json --out 30_templates/G02_timer_counter/traffic_crossroad`

## Kiểm thử

4 kịch bản, 1525 scan trên mỗi mô hình; 10 bất biến kiểm tra mọi scan.
- hai chu kỳ, kiểm tra đủ khoảng toàn đỏ
- dừng giữa B xanh và khởi động lại
- dừng đúng scan trước khi hết toàn đỏ A→B
- cold start toàn đỏ và dừng khi vừa hết chu kỳ

Bất biến: `NOT (AGreen AND AYellow)`, `NOT (AGreen AND ARed)`, `NOT (AYellow AND ARed)`, `NOT (BGreen AND BYellow)`, `NOT (BGreen AND BRed)`, `NOT (BYellow AND BRed)`, `NOT ((AGreen OR AYellow) AND (BGreen OR BYellow))`, `AGreen OR AYellow OR ARed`, `BGreen OR BYellow OR BRed`, `Run OR (ARed AND BRed)`.

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only traffic_crossroad --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 tr.97–98 — State relay và STL/SFC cho điều khiển theo bước; ví dụ chuyển bước.
- 42ccf0ec3a21 tr.100 — Timer FX3U cơ sở 100 ms, vùng T0–T199; timer thường reset khi mất điều kiện.
- 42ccf0ec3a21 tr.102 — Preset K, ví dụ 10 giây và độ chính xác phụ thuộc chu kỳ thực thi coil.
- 42ccf0ec3a21 tr.185–188 — LD/LDI và OUT cho Y, M, T; preset K của timer.
- 42ccf0ec3a21 tr.190–193 — AND/ANI nối tiếp, OR/ORI song song.
- 51d7829ad405 tr.7 — FX5 hỗ trợ SFC, biểu diễn chuỗi bước và điều kiện thực thi.
- 31932c6bc71b tr.1393 — FX5 TON(_E), TON_10(_E), FB trễ đóng.
- 2858fe1bb0a9 tr.201 — S7-1200 TON IEC, IN/PT/Q/ET và instance DB.
- fed04eaddbee tr.11 — GRAPH có trên S7-1500, không có trên S7-1200.
- Các mốc trang là trang PDF 1-based. Kho text không có ví dụ Ladder điều khiển đèn giao thông được tìm thấy bằng từ khoá traffic light/traffic signal; tài liệu 22256a8f4e25 tr.2674 chỉ đề cập bảo trì đèn, không dùng làm nguồn logic.

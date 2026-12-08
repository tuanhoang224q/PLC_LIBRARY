# Đèn giao thông một hướng theo chu kỳ

`traffic_light` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Mô phỏng, đào tạo Ladder và PLC thí nghiệm/sa bàn. Logic ứng dụng là thiết kế nội bộ; nguồn tài liệu chỉ xác nhận lệnh và cấu trúc lập trình theo bước.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| Run | BOOL | Input | X000 | Công tắc duy trì |
| Green | BOOL | Output | Y000 |  |
| Yellow | BOOL | Output | Y001 |  |
| Red | BOOL | Output | Y002 |  |
| CycleDone | BOOL | Nội bộ | M0 | Bit reset vòng ở scan sau |
| GreenTimer | TON | Timer | T0 | 10000 ms |
| YellowTimer | TON | Timer | T1 | 3000 ms |
| RedTimer | TON | Timer | T2 | 10000 ms |

## Hoạt động
- Run ON → xanh 10 s → vàng 3 s → đỏ 10 s → lặp; các timer nối tiếp bằng Q, CycleDone reset toàn chuỗi ở scan sau.
- Mọi scan đang Run có đúng một đèn sáng. Run OFF tắt cả ba và reset timer; khi bật lại, bắt đầu xanh.
- Preset danh định 10/3/10 s; trong mô hình, xanh đầu 10,0 s, các vòng sau 10,1 s; vàng 3,0 s; đỏ 10,1 s. Không có scan tối khi Run ON.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON GreenTimer 10000 ms | `(Run AND NOT CycleDone)` | Đếm pha xanh 10 s. |
| r2 | TON YellowTimer 3000 ms | `GreenTimer.Q` | Đếm pha vàng 3 s sau khi xanh kết thúc. |
| r3 | TON RedTimer 10000 ms | `YellowTimer.Q` | Đếm pha đỏ 10 s sau khi vàng kết thúc. |
| r4 | OUT CycleDone | `RedTimer.Q` | Kết thúc chu kỳ; reset chuỗi TON ở scan sau. |
| r5 | OUT Green | `(Run AND NOT GreenTimer.Q)` | Xanh trước khi hết timer xanh. |
| r6 | OUT Yellow | `(Run AND GreenTimer.Q AND NOT YellowTimer.Q)` | Vàng sau xanh, trước khi hết timer vàng. |
| r7 | OUT Red | `(Run AND NOT Green AND NOT Yellow)` | Đỏ khi Run và hai đèn còn lại tắt. |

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
- Run OFF tắt tất cả đèn ngay; Run ON lại khởi đầu xanh từ đầu.
- Ở scan reset chuỗi, xanh đã sáng và GreenTimer chưa đếm; scan Q cuối của RedTimer vẫn đỏ. Xanh đầu 100 scan, xanh các vòng sau 101 scan; vàng 30 scan, đỏ 101 scan tại mô hình 100 ms.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0; sửa tại đây và export lại. |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U để nhập vào GX Works |
| program.plcopen.xml | PLCopen LD TC6 2.01 |
| siemens_lad.md | Mô tả network LAD TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/traffic_light/program.ladder.json --out 30_templates/G02_timer_counter/traffic_light`

## Kiểm thử

4 kịch bản, 1222 scan trên mỗi mô hình; 5 bất biến kiểm tra mọi scan.
- hai chu kỳ và biên TON
- dừng ngay trước hết xanh và khởi động lại
- dừng giữa vàng
- cold start tắt và dừng khi chu kỳ vừa xong

Bất biến: `NOT (Green AND Yellow)`, `NOT (Green AND Red)`, `NOT (Yellow AND Red)`, `NOT Run OR (Green OR Yellow OR Red)`, `Run OR NOT (Green OR Yellow OR Red)`.

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only traffic_light --no-report`.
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

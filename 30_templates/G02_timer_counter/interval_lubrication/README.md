# Bôi trơn định kỳ 60 s chờ / 5 s bơm

`interval_lubrication` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Bơm bôi trơn định kỳ cho máy có tín hiệu chạy và áp suất cho phép.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| MachineRun | BOOL | Input | X000 | Lệnh máy chạy |
| LubeTestPB | BOOL | Input | X001 | Nút thử khi máy dừng |
| PressureOK | BOOL | Input | X002 | TRUE khi áp suất cho phép |
| LubePump | BOOL | Output | Y000 | Lệnh bơm dầu |
| CycleDone | BOOL | Nội bộ | M0 | Hết pha bơm scan trước |
| IntervalTimer | TON | Timer | T0 | 60 s |
| PumpTimer | TON | Timer | T1 | 5 s |

## Hoạt động
- MachineRun và PressureOK TRUE: chờ 60 s, bơm 5 s, rồi lặp.
- CycleDone lưu hết pha bơm để reset timer chờ ở scan sau.
- MachineRun FALSE reset hai timer; giữ LubeTestPB chạy tay khi dừng và PressureOK TRUE. Mất PressureOK ngắt bơm ngay.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON IntervalTimer 60000 ms | `(MachineRun AND PressureOK AND NOT CycleDone)` | Chờ 60 s; CycleDone scan trước reset vòng. |
| r2 | TON PumpTimer 5000 ms | `IntervalTimer.Q` | Đo thời gian bơm. |
| r3 | OUT CycleDone | `PumpTimer.Q` | Hết pha bơm; reset vòng ở scan sau. |
| r4 | OUT LubePump | `(PressureOK AND ((MachineRun AND IntervalTimer.Q) OR (NOT MachineRun AND LubeTestPB)))` | Bơm tự động hoặc thử tay khi dừng. |

## Đấu nối và an toàn
- Dùng bảo vệ động cơ và liên động áp suất cứng phù hợp; E-Stop ngoài PLC.
- Xác nhận PressureOK cho phép chạy ngay trước khi bơm khởi động.

## Giả định
- Thiết kế nội bộ; 60 s là pha chờ, sau đó bơm 5 s. Khoảng cách bật liên tiếp khoảng 65 s.
- PressureOK TRUE khi cho phép khởi động và duy trì bơm; mất áp suất ngắt cả tự động và tay, reset timer; khi hồi phục chờ lại đủ 60 s.
- LubeTestPB là nút giữ để chạy khi máy dừng. Giữ nút khi máy dừng hoặc PressureOK phục hồi sẽ chạy tay.
- Preset cố định 60000/5000 ms. Scan 100 ms lấy quan sát TRUE đầu tiên làm t=0: Q timer chờ ở quan sát thứ 601, bơm bật 51 scan, khoảng cách bật 652 scan (65,2 s).
- Nếu PressureOK chỉ xuất hiện sau khi bơm chạy thì cần thiết kế liên động khác. E-Stop và bảo vệ bơm dùng mạch cứng.
- X/Y bát phân, M/T thập phân; kiểm tra cấu hình I/O và vùng nhớ CPU. Profile chỉ hỗ trợ preset cố định, không đọc ET/CV; sai số scan và tick timer thực tế.
- FX3U có STMR (FNC 65) hoặc ALT cho flicker (42ccf0ec3a21 trang PDF 103). FX5 có TP/TON (31932c6bc71b trang PDF 1391–1394); Siemens có TP/TON và timer tự reset (2858fe1bb0a9 trang PDF 201–204, 206). Nếu dùng TP, vẫn khoá đầu ra và xác nhận reset khi mất điều kiện.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn; sửa rồi export lại. |
| program.st | ST CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U cho GX Works |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | Network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/interval_lubrication/program.ladder.json --out 30_templates/G02_timer_counter/interval_lubrication`

## Kiểm thử

4 kịch bản, 4640 scan mỗi mô hình; bất biến mỗi scan: `NOT (LubePump AND NOT PressureOK)`, `NOT (LubePump AND NOT MachineRun AND NOT LubeTestPB)`.
- hai vòng và biên timer
- mất áp suất giữa bơm và hồi phục
- dừng giữa chờ và bơm
- chạy tay khi dừng và áp suất khoẻ

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only interval_lubrication --no-report`.
Chưa nhập/biên dịch GX Works, CODESYS, TIA Portal và chưa chạy PLC thật.

## Nguồn
- Logic ứng dụng là thiết kế nội bộ; chưa tìm thấy ví dụ tương ứng trong kho.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 100–100 – Timer thường FX3U 100 ms, reset khi mất điều kiện.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 102–102 – Preset K và độ chính xác timer.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 185–193 – LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 202–203 – ORB và ANB.
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), trang PDF 103–103 – Ví dụ flicker hai pha và STMR/ALT.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, trang PDF 206–206 – Ví dụ timer tự reset định kỳ.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), trang PDF 1391–1392 – FX5 TP phát xung có độ rộng đặt trước.
- 31932c6bc71b FX5 Programming Manual (Instructions, Standard Functions/Function Blocks), trang PDF 1393–1394 – FX5 TON và TON_10.
- 2858fe1bb0a9 S7-1200 System Manual V4.6, trang PDF 201–204 – Siemens IEC TON và TP.

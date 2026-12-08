# Đếm 6 sản phẩm/thùng và 4 thùng/pallet

`box_pallet_counter` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Đóng gói 6 sản phẩm/thùng, 4 thùng/pallet; phát xung báo đổi thùng.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| PartSensor | BOOL | Input | X000 | TRUE khi phát hiện sản phẩm |
| ResetPB | BOOL | Input | X001 | Xóa cả hai cấp |
| BoxFull | BOOL | Output | Y000 | Xung một scan khi đủ 6 |
| PalletFull | BOOL | Output | Y001 | Giữ TRUE khi đủ 4 thùng |
| PartPulse | BOOL | Nội bộ | M0 | Xung cạnh lên cảm biến |
| PartPrev | BOOL | Nội bộ | M1 | Cảm biến scan trước |
| BoxCount | CTU | Counter | C0 | CTU K6 |
| PalletCount | CTU | Counter | C1 | CTU K4 |

## Hoạt động
- Mỗi cạnh lên PartSensor tăng BoxCount; cạnh thứ 6 phát BoxFull đúng một scan và tăng PalletCount.
- Scan kế tiếp dùng BoxFull cũ để reset C0; vì sensor ở scan trước đã TRUE nên chưa thể có cạnh lên hợp lệ mới.
- Thùng thứ 4 (sản phẩm thứ 24) làm PalletFull ON; chặn đếm tiếp cho tới ResetPB.
- ResetPB xóa hai cấp, cả khi trùng cạnh sensor hoặc đang đầy pallet.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT PartPulse | `(PartSensor AND NOT PartPrev)` | Tạo xung cạnh lên từ ảnh input. |
| r2 | OUT PartPrev | `PartSensor` | Nhớ input mọi scan, kể cả khi reset hoặc đầy pallet. |
| r3 | CTU BoxCount K6 | CU: `(PartPulse AND NOT BoxFull AND NOT PalletFull AND NOT ResetPB)`; RESET: `(ResetPB OR BoxFull)` | BoxFull của scan trước tự reset C0; khóa đếm khi pallet đầy. |
| r4 | OUT BoxFull | `BoxCount.Q` | Xung đổi thùng tại scan sản phẩm thứ 6. |
| r5 | CTU PalletCount K4 | CU: `(BoxFull AND NOT ResetPB)`; RESET: `ResetPB` | Đếm cạnh BoxFull cùng scan; reset cả pallet khi ResetPB. |
| r6 | OUT PalletFull | `PalletCount.Q` | Giữ báo đầy đến ResetPB. |

## Đấu nối và an toàn
- BoxFull là tín hiệu logic một scan, không trực tiếp điều khiển cơ cấu đổi thùng; phải có handshake, xác nhận vị trí và khóa liên động nếu dùng máy thật.
- PalletFull phải được dùng để ngừng cấp sản phẩm bằng mạch điều khiển bên ngoài; mẫu không điều khiển cơ cấu.
- E-Stop phải là mạch cứng/relay an toàn ngoài PLC. Nếu bổ sung tải loại trừ nhau, phải khóa chéo cứng.
- Cần kiểm tra tín hiệu thực, lọc nhiễu, thời gian đáp ứng và độ rộng xung tối thiểu trước khi chạy máy.

## Giả định
- BoxFull là xung một scan, cần cơ cấu nhận xung/handshake riêng. PalletFull giữ đến ResetPB.
- C0 tự reset scan ngay sau BoxFull. Vì sensor vừa lên cạnh ở scan đầy, scan kế tiếp không thể có cạnh lên mới; cạnh sớm nhất là scan kế sau nữa nên không mất cạnh quan sát được.
- Khi pallet đầy bỏ qua sản phẩm; ResetPB ưu tiên và không đếm sensor giữ TRUE qua lúc nhả reset.
- Cold start không lưu; preset cố định; profile không đọc CV, không dùng cạnh độc lập hay số học.
- Cảm biến phải ổn định ON/OFF đủ lâu để PLC lấy mẫu; xung ngắn hơn scan có thể mất, nhiễu có thể đếm thừa.
- Địa chỉ minh họa; X/Y bát phân. Kiểm tra vùng không lưu và cấu hình I/O thật.
- Scan kiểm thử 100 ms lý tưởng; quan sát cạnh theo chu kỳ scan, trễ đến một scan và có thể bỏ sót xung ngắn.
- FX3U: OUT Cn Kpreset và RST Cn; nếu xung nhanh, chọn high-speed counter đúng CPU (42ccf0ec3a21 tr.108, 217).
- FX5: có thể dùng R_TRIG (gọi mỗi scan) và CTU chân CU/R/PV/Q/CV (31932c6bc71b tr.1378, 1382–1383).
- Siemens S7-1200: dùng CTU IEC và instance DB riêng, không lưu; nếu cần bão hoà tại PV, khóa CU sau khi Q đầy, giữ reset ưu tiên; dùng HSC nếu scan không bắt đủ cạnh (2858fe1bb0a9 tr.210–211). Kiểm tra hành vi reset và kiểu dữ liệu trên CPU đích.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0; sửa rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U để nhập GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/box_pallet_counter/program.ladder.json --out 30_templates/G02_timer_counter/box_pallet_counter`

## Kiểm thử

5 kịch bản / 381 scan; bất biến mọi scan: `NOT (BoxFull AND ResetPB)`, `NOT (PalletFull AND ResetPB)`, `NOT (BoxFull AND NOT PartPulse)`.
- 24 sản phẩm ở tốc độ cạnh tối đa, bốn xung BoxFull
- Giữ sensor tại sản phẩm thứ 6, tự reset, không đếm lại
- Reset ưu tiên tại cạnh thứ 6 và xóa số đếm từng phần
- Reset tại cạnh thứ 24, xóa cả hai cấp
- Reset sau pallet đầy và khóa đếm khi chưa reset

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only box_pallet_counter --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy PLC thật.

## Nguồn
Logic ứng dụng là thiết kế nội bộ; tìm cụm từ đếm sản phẩm/thùng/pallet trong kho text chưa thấy ví dụ ứng dụng trùng khớp. Tài liệu dưới đây xác nhận ngữ nghĩa lệnh và giới hạn phần cứng (trang PDF 1-based).
- 42ccf0ec3a21, tr.105–108: Counter 16-bit C0–C99, đếm cạnh, bão hoà, tốc độ scan; ví dụ K10.
- 42ccf0ec3a21, tr.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21, tr.216–217: RST counter, ví dụ C0 K10.
- 31932c6bc71b, tr.1378: FX5 R_TRIG phát xung một scan.
- 31932c6bc71b, tr.1382–1383: FX5 CTU, CU/R/PV/Q/CV.
- 2858fe1bb0a9, tr.210–211: S7-1200 CTU, giới hạn tốc độ scan, instance và lưu trạng thái.

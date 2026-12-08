# Đếm sản phẩm theo lô 10 và dừng băng tải

`product_counter` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Băng tải đếm sản phẩm theo lô 10, báo hoàn thành và dừng cấp.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Nút Start |
| StopOK | BOOL | Input | X001 | TRUE khi mạch Stop khỏe |
| PartSensor | BOOL | Input | X002 | TRUE khi phát hiện sản phẩm |
| ResetPB | BOOL | Input | X003 | Xóa lô và dừng |
| ConveyorRun | BOOL | Output | Y000 | Lệnh chạy băng tải |
| BatchDone | BOOL | Output | Y001 | Báo đủ 10 sản phẩm |
| StartPulse | BOOL | Nội bộ | M0 | Xung cạnh lên Start |
| StartPrev | BOOL | Nội bộ | M1 | Start của scan trước |
| PartPulse | BOOL | Nội bộ | M2 | Xung cạnh lên cảm biến |
| PartPrev | BOOL | Nội bộ | M3 | Cảm biến scan trước |
| BatchCount | CTU | Counter | C0 | CTU K10 |

## Hoạt động
- Nhấn Start khi StopOK khỏe để tự giữ chạy; chỉ cạnh sensor trong trạng thái chạy mới được đếm.
- Cạnh thứ 10 làm BatchDone ON và ConveyorRun OFF trong cùng scan.
- ResetPB xóa lô và dừng; cần cạnh Start mới. Stop giữ số đếm, Start không xóa lô.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Bắt cạnh Start trước khi cập nhật nhớ. |
| r2 | OUT StartPrev | `StartPB` | Cập nhật nhớ Start kể cả khi dừng/reset. |
| r3 | OUT PartPulse | `(PartSensor AND NOT PartPrev)` | Bắt cạnh cảm biến độc lập với điều kiện chạy. |
| r4 | OUT PartPrev | `PartSensor` | Cập nhật nhớ cảm biến mọi scan. |
| r5 | CTU BatchCount K10 | CU: `(PartPulse AND ConveyorRun AND StopOK AND NOT ResetPB)`; RESET: `ResetPB` | Chỉ đếm khi đang chạy từ scan trước, StopOK khỏe và không reset. |
| r6 | OUT BatchDone | `BatchCount.Q` | Báo đủ lô ngay scan đếm thứ 10. |
| r7 | OUT ConveyorRun | `(StopOK AND NOT ResetPB AND NOT BatchDone AND (StartPulse OR ConveyorRun))` | Tự giữ, Stop/reset/đủ lô ưu tiên ngắt. |

## Đấu nối và an toàn
- Nút Stop NC → StopOK TRUE khi khỏe; nối bảo vệ quá tải vào mạch điều khiển phù hợp.
- ConveyorRun chỉ là lệnh; cần phản hồi contactor/biến tần và xử lý quán tính băng tải để tránh sản phẩm vượt lô.
- E-Stop phải là mạch cứng/relay an toàn ngoài PLC. Nếu bổ sung tải loại trừ nhau, phải khóa chéo cứng.
- Cần kiểm tra tín hiệu thực, lọc nhiễu, thời gian đáp ứng và độ rộng xung tối thiểu trước khi chạy máy.

## Giả định
- Chỉ ResetPB xóa lô; Start không xóa. Reset dừng băng tải; cần nhả rồi nhấn Start lại.
- Chỉ nhận cạnh cảm biến khi ConveyorRun đã TRUE ở scan trước và StopOK hiện tại TRUE. Cạnh cùng scan Start hoặc Stop/reset bị bỏ qua; giữ sensor qua lúc chạy lại không đếm.
- Stop giữ số đếm đang có; Start mới tiếp tục lô nếu chưa đủ.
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

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/product_counter/program.ladder.json --out 30_templates/G02_timer_counter/product_counter`

## Kiểm thử

5 kịch bản / 194 scan; bất biến mọi scan: `NOT (ConveyorRun AND NOT StopOK)`, `NOT (ConveyorRun AND BatchDone)`, `NOT (ConveyorRun AND ResetPB)`, `NOT (BatchDone AND ResetPB)`.
- Giữ sensor, đúng 10 cạnh, khóa sau đủ lô và Start không xóa
- Reset ưu tiên ngay cạnh thứ 10 và Start đồng thời
- Stop ưu tiên, giữ Start không tự chạy lại và giữ số đếm
- Reset sau đủ lô, cảm biến giữ cao không đếm ảo
- Cạnh sensor cùng scan Start hoặc Stop bị bỏ qua

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only product_counter --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy PLC thật.

## Nguồn
Logic ứng dụng là thiết kế nội bộ; tìm cụm từ đếm sản phẩm/thùng/pallet trong kho text chưa thấy ví dụ ứng dụng trùng khớp. Tài liệu dưới đây xác nhận ngữ nghĩa lệnh và giới hạn phần cứng (trang PDF 1-based).
- 42ccf0ec3a21, tr.105–108: Counter 16-bit C0–C99, đếm cạnh, bão hoà, tốc độ scan; ví dụ K10.
- 42ccf0ec3a21, tr.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 42ccf0ec3a21, tr.216–217: RST counter, ví dụ C0 K10.
- 31932c6bc71b, tr.1378: FX5 R_TRIG phát xung một scan.
- 31932c6bc71b, tr.1382–1383: FX5 CTU, CU/R/PV/Q/CV.
- 2858fe1bb0a9, tr.210–211: S7-1200 CTU, giới hạn tốc độ scan, instance và lưu trạng thái.

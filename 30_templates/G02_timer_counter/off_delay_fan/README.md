# Quạt làm mát trễ tắt 30 giây theo Heater

`off_delay_fan` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Quạt làm mát chạy cùng heater và tiếp tục làm mát sau khi heater tắt.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| Heater | BOOL | Input | X000 | TRUE khi có lệnh hoặc phản hồi heater đang bật |
| FanOverloadOK | BOOL | Input | X001 | TRUE khi rơ-le nhiệt quạt khoẻ |
| Fan | BOOL | Output | Y000 | Lệnh contactor quạt |
| OffTimer | TON | Timer | T0 | 30.000 ms = K300 tại cơ sở 100 ms |

## Hoạt động
- Heater TRUE và FanOverloadOK TRUE → quạt chạy, TON reset.
- Heater FALSE → quạt tự giữ và TON đếm 30 s. Khi Q bật thì quạt tắt; scan sau TON reset vì Fan đã FALSE.
- Heater bật lại trong lúc trễ → TON reset, quạt chạy liên tục. Quá tải ngắt quạt ngay và hủy trễ.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON OffTimer 30000 ms | `(NOT Heater AND Fan AND FanOverloadOK)` | Đếm khi heater tắt, quạt còn chạy từ scan trước và bảo vệ khoẻ. |
| r2 | OUT Fan | `(FanOverloadOK AND (Heater OR (Fan AND NOT OffTimer.Q)))` | Heater bật hoặc tự giữ trong thời gian trễ; quá tải ngắt ưu tiên. |

## Đấu nối và an toàn
- Rơ-le nhiệt NC 95–96 → X001, đấu thêm tiếp điểm bảo vệ nối tiếp cuộn contactor ngoài PLC.
- E-Stop dùng mạch an toàn cứng ngoài PLC. Nếu mất quạt có thể gây quá nhiệt, dùng liên động phần cứng ngắt heater, bảo vệ quá nhiệt độc lập và phản hồi quạt; mẫu chỉ tạo lệnh quạt.
- Xác nhận khởi động lại khi Heater còn bật phù hợp đánh giá rủi ro; nếu cần reset tay, bổ sung mạch cho phép riêng.

## Giả định
- Thiết kế nội bộ cho quạt/heater, dựa trên ví dụ off-delay của manual FX3.
- Cold start không lưu; heater tắt thì quạt không chạy và không tự bắt đầu trễ.
- Preset cố định 30.000 ms, không đọc ET. Mô hình ST/IL lấy scan TRUE đầu tiên là t=0: Q bật ở scan thứ 301 (sau 300 khoảng scan 100 ms). CPU thực có sai lệch theo tick và chu kỳ scan.
- Khi quá tải, mất thời gian trễ đang chạy. Nếu bảo vệ hồi phục khi Heater vẫn TRUE, quạt tự chạy theo yêu cầu làm mát; nếu Heater FALSE, quạt vẫn tắt. Cần duyệt chính sách khởi động lại.
- Địa chỉ chỉ là ví dụ; xác nhận cấu hình timer và module I/O.

### Lệnh riêng trên PLC đích
- FX3U có STMR/FNC65 (42ccf0ec3a21 tr.103), dành riêng timer và nhóm bit của STMR; hoặc dùng TON như mẫu.
- CODESYS Standard: gọi instance TOF mỗi scan với IN = Heater AND FanOverloadOK, PT = T#30s; Siemens S7-1200 dùng TOF với instance DB và tag Q (IEC 63b123cc9026 tr.40–41; Siemens 2858fe1bb0a9 tr.201–206). FX5 có TOF/TOF_10 (31932c6bc71b tr.1395–1396). Để giữ đúng chính sách hủy trễ khi quá tải, thêm bit cho phép tự giữ được set khi heater và bảo vệ khoẻ, reset khi bảo vệ mất hoặc TOF.Q FALSE; gate quạt bằng bit này, TOF.Q và bảo vệ. Không chỉ gate Q bằng bảo vệ vì hồi phục giữa trễ có thể bật lại quạt khi heater đã tắt.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0; sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/off_delay_fan/program.ladder.json --out 30_templates/G02_timer_counter/off_delay_fan`

## Kiểm thử

4 kịch bản, 1359 scan; bất biến mỗi scan: `NOT (Fan AND NOT FanOverloadOK)`, `NOT (Heater AND FanOverloadOK AND NOT Fan)`, `NOT (Fan AND OffTimer.Q)`.
- cold start và biên chính xác 30 s
- heater bật lại ngay trước hết trễ và đếm lại đủ 30 s
- quá tải giữa trễ, hồi phục khi heater tắt
- quá tải ưu tiên khi heater bật đồng thời và hồi phục

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only off_delay_fan --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21, tr.100–102: FX3 timer, cơ sở thời gian và độ chính xác.
- 42ccf0ec3a21, tr.103–103: Ví dụ off-delay timer và STMR.
- 42ccf0ec3a21, tr.185–193: LD/LDI, OUT, AND/ANI, OR/ORI.
- 63b123cc9026, tr.40–41: IEC 61131-3 (1996), TOF và biểu đồ thời gian.
- 2858fe1bb0a9, tr.201–206: S7-1200 TOF, instance DB, thời điểm cập nhật.
- 31932c6bc71b, tr.1395–1396: FX5 TOF và TOF_10.

# Khởi động tuần tự ba động cơ băng tải

`sequential_start` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Dây chuyền ba băng tải nối tiếp, chiều chuyển hàng Motor1 → Motor2 → Motor3.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Nút Start NO |
| StopOK | BOOL | Input | X001 | TRUE khi dừng nhanh NC khoẻ |
| Overload1OK | BOOL | Input | X002 | TRUE khi rơ-le nhiệt khoẻ |
| Overload2OK | BOOL | Input | X003 | TRUE khi rơ-le nhiệt khoẻ |
| Overload3OK | BOOL | Input | X004 | TRUE khi rơ-le nhiệt khoẻ |
| Motor3 | BOOL | Output | Y000 | Lệnh contactor |
| Motor2 | BOOL | Output | Y001 | Lệnh contactor |
| Motor1 | BOOL | Output | Y002 | Lệnh contactor |
| StartPulse | BOOL | Nội bộ | M0 | Xung một scan |
| StartPrev | BOOL | Nội bộ | M1 | Bit nhớ scan trước |
| Arm2 | BOOL | Nội bộ | M2 | Yêu cầu chạy Motor2 |
| Arm1 | BOOL | Nội bộ | M3 | Yêu cầu chạy Motor1 |
| Start2Timer | TON | Timer | T0 | TON 5000 ms |
| Start1Timer | TON | Timer | T1 | TON 5000 ms |

## Hoạt động
- Nhấn Start: Motor3 chạy trước, Motor2 sau 5 s, Motor1 sau thêm 5 s. Tín hiệu Arm2/Arm1 giữ yêu cầu qua lúc nhả Start.
- StopOK FALSE dừng toàn bộ cùng scan. Quá tải Motor3 dừng cả ba; quá tải Motor2 dừng Motor2/Motor1; quá tải Motor1 chỉ dừng Motor1.
- Sau khi bảo vệ phục hồi, cần một cạnh Start mới để khởi động các động cơ đã dừng; timer của các pha bị huỷ bắt đầu lại.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT StartPulse | `(StartPB AND NOT StartPrev)` | Tạo xung cạnh lên từ bit nhớ scan trước. |
| r2 | OUT StartPrev | `StartPB` | Cập nhật bit nhớ sau khi tạo xung. |
| r3 | OUT Motor3 | `(StopOK AND Overload3OK AND (StartPulse OR Motor3))` | Chạy và tự giữ băng tải cuối dòng. |
| r4 | OUT Arm2 | `(Motor3 AND Overload2OK AND (StartPulse OR Arm2))` | Giữ yêu cầu Motor2; mất Motor3 hoặc quá tải thì huỷ. |
| r5 | TON Start2Timer 5000 ms | `(Motor3 AND Arm2)` | Đợi 5 s sau lệnh Motor3 và yêu cầu Motor2. |
| r6 | OUT Motor2 | `(Motor3 AND Arm2 AND Start2Timer.Q)` | Chỉ chạy khi Motor3 đang được cấp lệnh và timer hết. |
| r7 | OUT Arm1 | `(Motor3 AND Overload2OK AND Overload1OK AND (StartPulse OR Arm1))` | Giữ yêu cầu Motor1; lỗi Motor1/2/3 huỷ yêu cầu. |
| r8 | TON Start1Timer 5000 ms | `(Motor2 AND Arm1)` | Đợi 5 s sau lệnh Motor2 và yêu cầu Motor1. |
| r9 | OUT Motor1 | `(Motor2 AND Arm1 AND Start1Timer.Q)` | Chỉ chạy khi Motor2 đang được cấp lệnh và timer hết. |

## Đấu nối và an toàn
- StopOK và các OverloadOK nối từ tiếp điểm NC; tiếp điểm rơ-le nhiệt phải ngắt cuộn contactor tương ứng bằng mạch cứng. Dùng khoá chéo cứng cho các tải nguy hiểm khi đóng đồng thời.
- E-Stop do mạch an toàn độc lập đảm nhiệm. Dừng nhanh trong mẫu là lệnh ngắt ở scan hiện tại, không bảo đảm thời gian dừng cơ khí.
- Nếu cần bảo đảm băng tải phía sau chạy thật, bổ sung phản hồi contactor/tốc độ và liên động theo đánh giá rủi ro. Không dùng timer cố định để xác nhận đã xả hết hàng nếu tốc độ/tải thay đổi.

## Giả định
- Motor1 là đầu cấp hàng, Motor3 là cuối dòng; các output chỉ là lệnh chạy, không phải phản hồi contactor.
- StopOK và Overload1OK/2OK/3OK TRUE khi khoẻ. Nút StartPB dùng cạnh lên bằng bit nhớ scan trước; khi giữ Start qua lỗi hoặc dừng, phải nhả rồi nhấn lại.
- Cold start không lưu; StartPB đang TRUE ở cold start được xem là cạnh lên. Nếu máy cần chống khởi động khi cấp điện, phải bổ sung mạch cho phép khởi động và xác nhận reset theo đánh giá rủi ro.
- TON preset cố định 5000 ms. Mô hình hiện hành lấy lần TRUE đầu tiên là t=0; Q TRUE ở quan sát thứ 51 (50 khoảng scan 100 ms). Hai mốc cách nhau đúng 5 s trong mô hình; sai số trên FX3U phụ thuộc tick 100 ms và scan (tr.102).
- E-Stop và chức năng an toàn phải dùng mạch cứng/relay an toàn độc lập; địa chỉ FX3U chỉ là ví dụ. Dùng phản hồi chạy thực tế, giám sát kẹt hàng và liên động cứng nếu đánh giá rủi ro yêu cầu.
- Quá tải Motor1 chỉ dừng Motor1; quá tải Motor2 dừng Motor2 và Motor1; quá tải Motor3 dừng toàn bộ. Các băng tải sau khoẻ có thể tiếp tục chạy; Start mới tái lập yêu cầu cho các băng tải đã dừng.
- Nếu lỗi phía trước đã có khi Start, băng tải sau khoẻ vẫn có thể chạy; không cấp hàng vào băng tải lỗi.
- Profile không hỗ trợ ET/CV, cạnh độc lập hay preset động. FX3U có thể dùng SFC/STL cho chuỗi dài (42ccf0ec3a21 tr.97, 782), hoặc preset D (tr.102). FX5 có FB TON/TON_10 (31932c6bc71b tr.1393); Siemens S7-1200 dùng IEC TON với instance riêng (2858fe1bb0a9 tr.204).

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn Ladder-IR 1.0 |
| program.st | ST, CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U |
| program.plcopen.xml | PLCopen XML LD TC6 2.01 |
| siemens_lad.md | Mô tả network TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/sequential_start/program.ladder.json --out 30_templates/G02_timer_counter/sequential_start`

## Kiểm thử

7 kịch bản, 1037 scan mỗi mô hình; bất biến mọi scan: `NOT (Motor1 AND NOT Motor2)`, `NOT (Motor2 AND NOT Motor3)`, `NOT (Motor3 AND NOT StopOK)`, `NOT (Motor3 AND NOT Overload3OK)`, `NOT (Motor2 AND NOT Overload2OK)`, `NOT (Motor1 AND NOT Overload1OK)`.
- Khởi động tuần tự tại đúng mốc 5 s và 10 s
- Quá tải Motor2 khi cả ba đang chạy, giữ Motor3 và yêu cầu Start mới
- Mất Motor3 giữa khi chờ Motor2, giữ Start qua lỗi
- Dừng ưu tiên khi Start đồng thời
- Quá tải Motor1 giữ hai băng tải sau, không tự chạy lại
- Quá tải Motor3 lúc đủ 5 s ngăn khởi động Motor2
- Quá tải Motor3 khi cả ba đang chạy dừng toàn bộ

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only sequential_start --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- Ví dụ ứng dụng SFC khởi động/dừng tuần tự bốn động cơ trong FX3 Programming Manual, 42ccf0ec3a21 tr.782 (trang PDF 1-based). Thứ tự ba băng tải, bảo vệ và logic contact/TON trong mẫu là thiết kế nội bộ.
- FX3 Programming Manual, 42ccf0ec3a21 tr.100, 102, 185–193; tr.97 về state relay/STL.
- FX5 Programming Manual, 31932c6bc71b tr.1393; Siemens S7-1200 System Manual, 2858fe1bb0a9 tr.204.

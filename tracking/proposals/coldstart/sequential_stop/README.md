# Dừng tuần tự ba động cơ băng tải để xả hàng

`sequential_stop` · GĐ 6.2 nhóm timer/counter · profile `core_scan_v1` · trạng thái `software_checked`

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
| StopReqPB | BOOL | Input | X005 | Nút dừng thường NO |
| Motor3 | BOOL | Output | Y000 | Lệnh contactor |
| Motor2 | BOOL | Output | Y001 | Lệnh contactor |
| Motor1 | BOOL | Output | Y002 | Lệnh contactor |
| StartPulse | BOOL | Nội bộ | M0 | Xung một scan |
| StartPrev | BOOL | Nội bộ | M1 | Bit nhớ scan trước |
| Initialized | BOOL | Nội bộ | M5 | FALSE trước scan đầu, bật sau khi lấy mẫu StartPB |
| Healthy | BOOL | Nội bộ | M2 | Tất cả bảo vệ khoẻ |
| Drain | BOOL | Nội bộ | M3 | Pha xả hàng |
| Run | BOOL | Nội bộ | M4 | Yêu cầu chạy |
| Stop2Timer | TON | Timer | T0 | TON 5000 ms |
| Stop3Timer | TON | Timer | T1 | TON 5000 ms |
| Start2Timer | TON | Timer | T2 | TON 5000 ms |
| Start1Timer | TON | Timer | T3 | TON 5000 ms |

## Hoạt động
- Start chạy Motor3 → Motor2 → Motor1, cách nhau 5 s.
- StopReqPB làm Motor1 ngừng ngay; Motor2 ngừng sau 5 s; Motor3 ngừng sau 5 s nữa. Drain tự giữ khi nhả StopReqPB.
- StopOK hoặc bất kỳ OverloadOK nào FALSE ngắt cả ba trong cùng scan, huỷ Run/Drain và reset các timer. Nếu lỗi đã hết, cần cạnh Start mới.
- Nếu dừng giữa khởi động thì các động cơ chưa chạy không được bật trong pha xả.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | OUT StartPulse | (StartPB AND NOT StartPrev AND Initialized) | Chặn cạnh lên giả khi Start đang giữ ở scan đầu. |
| r2 | OUT StartPrev | `StartPB` | Cập nhật bit nhớ sau khi tạo xung. |
| r2_init | OUT Initialized | (StartPB OR NOT StartPB) | TRUE sau r2 của scan đầu, giữ TRUE cho các scan sau; phải không lưu. |
| r3 | OUT Healthy | `(StopOK AND Overload1OK AND Overload2OK AND Overload3OK)` | Bất kỳ bảo vệ nào mất thì ngắt toàn bộ. |
| r4 | OUT Drain | `(Healthy AND Motor3 AND (StopReqPB OR Drain))` | Giữ yêu cầu xả khi Motor3 còn chạy; đọc lệnh Motor3 scan trước. |
| r5 | OUT Run | `(Healthy AND NOT StopReqPB AND NOT Drain AND (Run OR (StartPulse AND NOT Motor3)))` | Dừng thường ưu tiên; chỉ nhận Start khi dây chuyền đã dừng. |
| r6 | TON Stop2Timer 5000 ms | `Drain` | Đợi 5 s kể từ yêu cầu dừng thường. |
| r7 | TON Stop3Timer 5000 ms | `(Drain AND Stop2Timer.Q)` | Đợi thêm 5 s. |
| r8 | OUT Motor3 | `(Healthy AND (Run OR (Drain AND Motor3 AND NOT Stop3Timer.Q)))` | Giữ Motor3 đang chạy đến hết xả; không khởi động trong pha xả. |
| r9 | TON Start2Timer 5000 ms | `(Run AND Motor3)` | Chờ 5 s khởi động Motor2. |
| r10 | OUT Motor2 | `(Healthy AND Motor3 AND ((Run AND Start2Timer.Q) OR (Drain AND Motor2 AND NOT Stop2Timer.Q)))` | Giữ Motor2 đang chạy tối đa 5 s khi xả. |
| r11 | TON Start1Timer 5000 ms | `(Run AND Motor2)` | Chờ thêm 5 s khởi động Motor1. |
| r12 | OUT Motor1 | `(Run AND Motor2 AND Start1Timer.Q)` | Dừng cấp hàng ngay khi mất Run. |

## Đấu nối và an toàn
- StopOK và các OverloadOK nối từ tiếp điểm NC; tiếp điểm rơ-le nhiệt phải ngắt cuộn contactor tương ứng bằng mạch cứng. Dùng khoá chéo cứng cho các tải nguy hiểm khi đóng đồng thời.
- E-Stop do mạch an toàn độc lập đảm nhiệm. Dừng nhanh trong mẫu là lệnh ngắt ở scan hiện tại, không bảo đảm thời gian dừng cơ khí.
- Nếu cần bảo đảm băng tải phía sau chạy thật, bổ sung phản hồi contactor/tốc độ và liên động theo đánh giá rủi ro. Không dùng timer cố định để xác nhận đã xả hết hàng nếu tốc độ/tải thay đổi.

## Giả định
- Motor1 là đầu cấp hàng, Motor3 là cuối dòng; các output chỉ là lệnh chạy, không phải phản hồi contactor.
- StopOK và Overload1OK/2OK/3OK TRUE khi khoẻ. Nút StartPB dùng cạnh lên bằng bit nhớ scan trước; khi giữ Start qua lỗi hoặc dừng, phải nhả rồi nhấn lại.
- Cold start không lưu, Initialized và StartPrev đều FALSE. Scan đầu chỉ lấy mẫu StartPB, không chạy dù StartPB TRUE. Phải nhả rồi nhấn lại để tạo cạnh lên. Xác minh cấu hình nhớ, STOP/RUN và trạng thái output trên PLC đích.
- TON preset cố định 5000 ms. Mô hình hiện hành lấy lần TRUE đầu tiên là t=0; Q TRUE ở quan sát thứ 51 (50 khoảng scan 100 ms). Hai mốc cách nhau đúng 5 s trong mô hình; sai số trên FX3U phụ thuộc tick 100 ms và scan (tr.102).
- E-Stop và chức năng an toàn phải dùng mạch cứng/relay an toàn độc lập; địa chỉ FX3U chỉ là ví dụ. Dùng phản hồi chạy thực tế, giám sát kẹt hàng và liên động cứng nếu đánh giá rủi ro yêu cầu.
- StopReqPB TRUE là dừng thường (NO); StopOK FALSE hoặc bất kỳ quá tải nào dừng nhanh toàn bộ. Dừng nhanh có ưu tiên tuyệt đối.
- Nếu yêu cầu dừng trong khi mới khởi động một phần, chỉ giữ những động cơ đang chạy; Motor3 vẫn xả tối đa 10 s. Start trong pha xả bị bỏ qua, cần cạnh mới sau khi dừng hoàn toàn.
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

Sinh lại: `python tools/ladder_ir.py export 30_templates/G02_timer_counter/sequential_stop/program.ladder.json --out 30_templates/G02_timer_counter/sequential_stop`

## Kiểm thử

9 kịch bản, 1680 scan mỗi mô hình; bất biến mọi scan: `NOT (Motor1 AND NOT Motor2)`, `NOT (Motor2 AND NOT Motor3)`, `NOT (Motor3 AND NOT StopOK)`, `NOT (Motor3 AND NOT Overload3OK)`, `NOT (Motor2 AND NOT Overload2OK)`, `NOT (Motor1 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload1OK)`, `NOT (Motor3 AND NOT Overload2OK)`, `NOT (Motor1 AND Drain)`, `NOT (Run AND Drain)`.
- Khởi động rồi dừng thường đúng mốc 5 s và 10 s
- Dừng nhanh ngay khi đang xả
- Dừng thường giữa khởi động không bật thêm Motor2
- Start và StopReq đồng thời, giữ Start trong lúc nhả StopReq
- Start trong pha xả bị bỏ qua kể cả khi giữ qua lúc dừng
- Quá tải Motor1 ngắt tất cả trong pha xả
- Quá tải Motor2 ngắt tất cả trong pha xả
- Quá tải Motor3 ngắt tất cả trong pha xả
- Dừng nhanh và Start đồng thời tại cold start

Chạy: `python tools/evaluate_templates.py --group G02_timer_counter --only sequential_stop --no-report`.
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- Ví dụ ứng dụng SFC khởi động/dừng tuần tự bốn động cơ trong FX3 Programming Manual, 42ccf0ec3a21 tr.782 (trang PDF 1-based). Thứ tự ba băng tải, bảo vệ và logic contact/TON trong mẫu là thiết kế nội bộ.
- FX3 Programming Manual, 42ccf0ec3a21 tr.100, 102, 185–193; tr.97 về state relay/STL.
- FX5 Programming Manual, 31932c6bc71b tr.1393; Siemens S7-1200 System Manual, 2858fe1bb0a9 tr.204.

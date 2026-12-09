# Trộn hai chất lỏng

`tank_mixing` · GĐ 6.3 · S35 luồng B · `core_scan_v1` · `software_checked`

## Dùng cho
Mẫu học tập, sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng là thiết kế nội bộ, không phải quy trình công nghệ được manual xác nhận.
Nạp A tới Mid → nạp B tới High → khuấy 10 s → xả tới Low FALSE → xả thêm 2 s → Idle hoặc lặp nếu CycleMode.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| ResetPB | BOOL | input | X001 |
| StopOK | BOOL | input | X002 |
| OverloadOK | BOOL | input | X003 |
| HighHighOK | BOOL | input | X004 |
| LevelLow | BOOL | input | X005 |
| LevelMid | BOOL | input | X006 |
| LevelHigh | BOOL | input | X007 |
| CycleMode | BOOL | input | X010 |
| ValveA | BOOL | output | Y000 |
| ValveB | BOOL | output | Y001 |
| Mixer | BOOL | output | Y002 |
| ValveDrain | BOOL | output | Y003 |
| Alarm | BOOL | output | Y004 |
| StartPulse | BOOL | internal | M0 |
| StartPrev | BOOL | internal | M1 |
| Fault | BOOL | internal | M2 |
| Permit | BOOL | internal | M3 |
| Abort | BOOL | internal | M4 |
| Idle | BOOL | internal | M5 |
| FillA | BOOL | internal | M6 |
| FillB | BOOL | internal | M7 |
| Mix | BOOL | internal | M8 |
| Drain | BOOL | internal | M9 |
| Tail | BOOL | internal | M10 |
| Tr0 | BOOL | internal | M11 |
| Tr1 | BOOL | internal | M12 |
| Tr2 | BOOL | internal | M13 |
| Tr3 | BOOL | internal | M14 |
| Tr4 | BOOL | internal | M15 |
| Tr5 | BOOL | internal | M16 |
| Tr6 | BOOL | internal | M17 |
| FillATimer | TON | instance | T0 |
| FillBTimer | TON | instance | T1 |
| MixTimer | TON | instance | T2 |
| DrainTimer | TON | instance | T3 |
| TailTimer | TON | instance | T4 |

StartPB/ResetPB là nút lệnh; các tín hiệu ...OK TRUE khi khoẻ. LevelLow/Mid/High TRUE khi chất lỏng đạt công tắc tương ứng. TempReached là công tắc đạt nhiệt, không phải giá trị analog. Valve*/Heater/Mixer là lệnh chấp hành; Alarm là báo lỗi tự giữ. Tr* là ảnh điều kiện chuyển trước khi cập nhật step, Permit/Abort/Fault là bit điều phối.

## Sơ đồ bước/chuyển tiếp
| Bước | Điều kiện chuyển (kèm Permit) | Bước sau |
|---|---|---|
| Idle | `StartPulse` | FillA |
| FillA | `LevelMid` | FillB |
| FillB | `LevelHigh` | Mix |
| Mix | `MixTimer.Q` | Drain |
| Drain | `NOT LevelLow` | Tail |
| Tail | `(TailTimer.Q AND NOT CycleMode)` | Idle |
| Tail | `(TailTimer.Q AND CycleMode)` | FillA |
| Mọi bước | StopOK FALSE / Alarm / ResetPB | Idle, mọi chấp hành OFF |

Mỗi scan chỉ một chuyển tiếp từ ảnh bước đầu scan. Tất cả Tr* tính trước SET/RST nên không nhảy qua nhiều bước nếu nhiều cảm biến đã TRUE. One-hot là bất biến cuối scan; SET bước sau rồi RST bước trước có trạng thái trung gian không dùng để điều khiển output.

## Rung (Ladder-IR)
| Rung | Hành động | Điều kiện | Ý nghĩa |
|---|---|---|---|
| r1 | set Idle | `(NOT Idle AND NOT FillA AND NOT FillB AND NOT Mix AND NOT Drain AND NOT Tail)` | Khởi tạo Idle khi chưa có bước; cold start mọi bit FALSE. |
| r2 | normal StartPulse | `(StartPB AND NOT StartPrev)` | Tạo cạnh lên Start bằng bit nhớ scan trước. |
| r3 | normal StartPrev | `StartPB` | Lưu Start kể cả khi dừng/lỗi/reset để không tự khởi động lại. |
| r4 | TON FillATimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (FillA AND NOT LevelMid))` | TON FillATimer 30000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r5 | TON FillBTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (FillB AND NOT LevelHigh))` | TON FillBTimer 30000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r6 | TON MixTimer 10000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND Mix)` | TON MixTimer 10000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r7 | TON DrainTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow))` | TON DrainTimer 30000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r8 | TON TailTimer 2000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Tail AND NOT LevelLow))` | TON TailTimer 2000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r9 | normal Fault | `(NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR FillATimer.Q OR FillBTimer.Q OR DrainTimer.Q OR (Mix AND NOT LevelLow))` | Phát hiện bảo vệ, cảm biến mức mâu thuẫn, mất mức khi xử lý và timeout. |
| r10 | normal Alarm | `(Fault OR (Alarm AND NOT ResetPB))` | Alarm tự giữ; lỗi đang tồn tại thắng Reset. |
| r11 | normal Permit | `(StopOK AND NOT Alarm AND NOT ResetPB)` | Cho phép chuỗi; dừng, Alarm và Reset ưu tiên Start. |
| r12 | normal Abort | `(NOT StopOK OR Alarm OR ResetPB)` | Huỷ chuỗi và trở về Idle, không xả tự động. |
| r13 | normal Tr0 | `(Permit AND Idle AND StartPulse)` | Chụp chuyển tiếp Idle → FillA trước mọi cập nhật bước. |
| r14 | normal Tr1 | `(Permit AND FillA AND LevelMid)` | Chụp chuyển tiếp FillA → FillB trước mọi cập nhật bước. |
| r15 | normal Tr2 | `(Permit AND FillB AND LevelHigh)` | Chụp chuyển tiếp FillB → Mix trước mọi cập nhật bước. |
| r16 | normal Tr3 | `(Permit AND Mix AND MixTimer.Q)` | Chụp chuyển tiếp Mix → Drain trước mọi cập nhật bước. |
| r17 | normal Tr4 | `(Permit AND Drain AND NOT LevelLow)` | Chụp chuyển tiếp Drain → Tail trước mọi cập nhật bước. |
| r18 | normal Tr5 | `(Permit AND Tail AND (TailTimer.Q AND NOT CycleMode))` | Chụp chuyển tiếp Tail → Idle trước mọi cập nhật bước. |
| r19 | normal Tr6 | `(Permit AND Tail AND (TailTimer.Q AND CycleMode))` | Chụp chuyển tiếp Tail → FillA trước mọi cập nhật bước. |
| r20 | set FillA | `Tr0` | SET bước sau FillA. |
| r21 | reset Idle | `Tr0` | RST bước cũ Idle; dùng bit chuyển tiếp đã chụp. |
| r22 | set FillB | `Tr1` | SET bước sau FillB. |
| r23 | reset FillA | `Tr1` | RST bước cũ FillA; dùng bit chuyển tiếp đã chụp. |
| r24 | set Mix | `Tr2` | SET bước sau Mix. |
| r25 | reset FillB | `Tr2` | RST bước cũ FillB; dùng bit chuyển tiếp đã chụp. |
| r26 | set Drain | `Tr3` | SET bước sau Drain. |
| r27 | reset Mix | `Tr3` | RST bước cũ Mix; dùng bit chuyển tiếp đã chụp. |
| r28 | set Tail | `Tr4` | SET bước sau Tail. |
| r29 | reset Drain | `Tr4` | RST bước cũ Drain; dùng bit chuyển tiếp đã chụp. |
| r30 | set Idle | `Tr5` | SET bước sau Idle. |
| r31 | reset Tail | `Tr5` | RST bước cũ Tail; dùng bit chuyển tiếp đã chụp. |
| r32 | set FillA | `Tr6` | SET bước sau FillA. |
| r33 | reset Tail | `Tr6` | RST bước cũ Tail; dùng bit chuyển tiếp đã chụp. |
| r34 | reset FillA | `Abort` | Huỷ bước FillA khi dừng/lỗi/reset. |
| r35 | reset FillB | `Abort` | Huỷ bước FillB khi dừng/lỗi/reset. |
| r36 | reset Mix | `Abort` | Huỷ bước Mix khi dừng/lỗi/reset. |
| r37 | reset Drain | `Abort` | Huỷ bước Drain khi dừng/lỗi/reset. |
| r38 | reset Tail | `Abort` | Huỷ bước Tail khi dừng/lỗi/reset. |
| r39 | set Idle | `Abort` | Dừng/lỗi/reset ưu tiên cuối cùng trên trạng thái. |
| r40 | normal ValveA | `(Permit AND FillA AND NOT LevelMid AND NOT ValveB AND NOT ValveDrain)` | Van A khoá chéo B và xả; đóng ở mức giữa. |
| r41 | normal ValveB | `(Permit AND FillB AND NOT LevelHigh AND NOT ValveA AND NOT ValveDrain)` | Van B khoá chéo A và xả; đóng ở mức cao. |
| r42 | normal Mixer | `(Permit AND Mix AND LevelLow)` | Khuấy 10 s; không cho chạy khô. |
| r43 | normal ValveDrain | `(Permit AND (Drain OR Tail) AND NOT ValveA AND NOT ValveB)` | Xả đến hết mức thấp rồi thêm 2 s, khoá chéo hai van nạp. |

## An toàn, giả định và giới hạn
- Thiết kế ứng dụng nội bộ cho học tập/sa bàn; software_checked, chưa IDE/PLC thật.
- StopOK/OverloadOK/HighHighOK/OverTempOK (nếu có) TRUE khi khoẻ. Stop hoặc lỗi đóng mọi van, dừng khuấy/gia nhiệt; không tự xả vì chưa xác nhận đường thu hồi an toàn.
- E-Stop phải là mạch an toàn cứng độc lập; khoá chéo cứng van nạp/xả và bảo vệ nhiệt/mức/contactors theo thiết kế tủ.
- Mức có thứ tự Low <= Mid <= High theo độ cao; High TRUE kéo theo Mid/Low TRUE. Mức mâu thuẫn gây Alarm. Mất mức khi khuấy/gia nhiệt gây Alarm.
- Reset huỷ chuỗi, chỉ xoá Alarm khi nguyên nhân hết; lỗi hiện hữu thắng Reset. Start giữ qua lỗi/reset không tạo cạnh mới. Cold start Start TRUE được coi là cạnh mới; cần quy trình chống tự khởi động ngoài mẫu nếu yêu cầu.
- Mọi biến không lưu. One-hot được kiểm ở cuối scan sau SET/RST, không khẳng định giữa hai rung; không có task/ngắt đọc bước trung gian.
- Timer cố định, scan mô hình 100 ms. Timer gọi trước chuyển bước nên bắt đầu ở scan sau khi vào bước, TRUE đầu tiên ET=0; Q sau P/100 khoảng scan. Cảm biến đích đến đúng hạn ưu tiên thành công vì ngắt timer chờ; Stop/bảo vệ vẫn thắng.
- Timeout nạp và xả 30 s mỗi bước; khuấy 10 s; xả thêm 2 s liên tục khi Low FALSE, Low trở lại TRUE reset TailTimer. Tail chưa có watchdog tổng riêng.
- Output chỉ là lệnh, chưa có phản hồi van/contactor; địa chỉ FX3U ví dụ bát phân. Không chẩn đoán được cảm biến kẹt ở trạng thái hợp lý.
- CycleMode chỉ lặp từ Tail khi hoàn tất bình thường; không cho tự khởi động từ Idle sau Stop/Alarm. Khi lặp, khoá chéo ảnh van xả cũ gây một scan đóng hết trước nạp A.

Stop không cho xả: đóng kín bồn để tránh đưa chất lỏng nóng/hỗn hợp chưa xử lý vào đường xả chưa được xác nhận. Việc thu hồi bồn sau lỗi cần quy trình riêng; mẫu không có chế độ xả tay. Khóa chéo phần mềm không xác nhận van đã đóng cơ khí.

## Ánh xạ sang SFC/STL thật
- FX3U: ánh xạ Idle sang S0, các bước sang S20 trở đi; khởi tạo S0, dùng STL cho vùng bước và RET kết thúc. Cần thiết kế lại nhánh Stop/Alarm và reset toàn chuỗi. File sinh hiện tại chỉ dùng bit M và SET/RST, không chứa STL/RET. Xem 42ccf0ec3a21 tr.762–765.
- FX5: dựng step, transition và action tương ứng trong SFC/GX Works3 (51d7829ad405 tr.7). Chọn instance timer và cấu hình khởi tạo của dự án, không sao chép địa chỉ FX3U.
- S7-1500: dùng GRAPH với bước khởi đầu Idle và liên động bảo vệ ở action; GRAPH không có trên S7-1200 theo fed04eaddbee tr.11. File siemens_lad.md chỉ hướng dẫn LAD, không phải GRAPH import.
- CODESYS: khi triển khai SFC, ánh xạ mỗi bit bước thành step, Tr* thành transition, đầu ra thành action không lưu; timer reset khi rời step. Đây là hướng dẫn thiết kế nội bộ, cần kiểm tra action qualifier, initial step và thư viện của phiên bản đích, chưa có project SFC đã compile.
Nên dùng SFC gốc khi chuỗi dài, nhiều nhánh/song song, cần giám sát bước hoặc phục hồi thủ công. Không thay SET/RST bằng STL một cách máy móc: phải kiểm chứng lại thời điểm chuyển bước, thứ tự action, ưu tiên bảo vệ và reset timer.

## File và sinh lại
Nguồn chuẩn: program.ladder.json. Bốn file sinh tự động: program.st, program.fx3u.il, program.plcopen.xml, siemens_lad.md. testcases.json chứa kịch bản và bất biến.

`python tools/ladder_ir.py export 30_templates/G03_sequence/tank_mixing/program.ladder.json --out 30_templates/G03_sequence/tank_mixing`

## Kiểm thử
21 case, 2165 scan mỗi mô hình, 23 bất biến kiểm ở mỗi scan. Phủ chu trình, Stop ở mọi bước hoạt động, giữ Start qua dừng/lỗi, Reset, bảo vệ, mâu thuẫn mức và biên timer.
`python tools/evaluate_templates.py --group G03_sequence --only tank_mixing --no-report`

XSD TC6 2.01 kiểm bằng tools/evaluate_ladder_xml.ps1. Hồ sơ kết quả và đột biến ở tracking/s35_review_sample.json. Chỉ mô hình con ST/IL, chưa GX Works/CODESYS/TIA import/compile hoặc PLC thật.

## Nguồn (trang PDF 1-based đã đọc trong 10_processed/text)
- `42ccf0ec3a21` tr.97–98: State relay và chuyển bước; không phải công thức trộn bồn.
- `42ccf0ec3a21` tr.100: Timer thường, cơ sở thời gian FX3U.
- `42ccf0ec3a21` tr.102: Preset K và sai số thời gian theo scan.
- `42ccf0ec3a21` tr.762–765: Gán bước/điều kiện, khởi tạo S0, STL và RET.
- `51d7829ad405` tr.7: FX5 hỗ trợ SFC biểu diễn bước và điều kiện thực thi.
- `fed04eaddbee` tr.11: GRAPH có trên S7-1500, không có trên S7-1200.

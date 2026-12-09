# Gia nhiệt và khuấy bồn

`tank_heat_mix` · GĐ 6.3 · S35 luồng B · `core_scan_v1` · `software_checked`

## Dùng cho
Mẫu học tập, sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng là thiết kế nội bộ, không phải quy trình công nghệ được manual xác nhận.
Nạp tới mức cao → gia nhiệt và khuấy tới TempReached → giữ 15 s (Heater tắt, Mixer chạy) → xả tới Low FALSE → Idle.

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
| OverTempOK | BOOL | input | X010 |
| TempReached | BOOL | input | X011 |
| ValveFill | BOOL | output | Y000 |
| Heater | BOOL | output | Y001 |
| Mixer | BOOL | output | Y002 |
| ValveDrain | BOOL | output | Y003 |
| Alarm | BOOL | output | Y004 |
| StartPulse | BOOL | internal | M0 |
| StartPrev | BOOL | internal | M1 |
| Fault | BOOL | internal | M2 |
| Permit | BOOL | internal | M3 |
| Abort | BOOL | internal | M4 |
| Idle | BOOL | internal | M5 |
| Fill | BOOL | internal | M6 |
| Heat | BOOL | internal | M7 |
| Hold | BOOL | internal | M8 |
| Drain | BOOL | internal | M9 |
| Tr0 | BOOL | internal | M10 |
| Tr1 | BOOL | internal | M11 |
| Tr2 | BOOL | internal | M12 |
| Tr3 | BOOL | internal | M13 |
| Tr4 | BOOL | internal | M14 |
| FillTimer | TON | instance | T0 |
| HeatTimer | TON | instance | T1 |
| HoldTimer | TON | instance | T2 |
| DrainTimer | TON | instance | T3 |

StartPB/ResetPB là nút lệnh; các tín hiệu ...OK TRUE khi khoẻ. LevelLow/Mid/High TRUE khi chất lỏng đạt công tắc tương ứng. TempReached là công tắc đạt nhiệt, không phải giá trị analog. Valve*/Heater/Mixer là lệnh chấp hành; Alarm là báo lỗi tự giữ. Tr* là ảnh điều kiện chuyển trước khi cập nhật step, Permit/Abort/Fault là bit điều phối.

## Sơ đồ bước/chuyển tiếp
| Bước | Điều kiện chuyển (kèm Permit) | Bước sau |
|---|---|---|
| Idle | `StartPulse` | Fill |
| Fill | `LevelHigh` | Heat |
| Heat | `TempReached` | Hold |
| Hold | `HoldTimer.Q` | Drain |
| Drain | `NOT LevelLow` | Idle |
| Mọi bước | StopOK FALSE / Alarm / ResetPB | Idle, mọi chấp hành OFF |

Mỗi scan chỉ một chuyển tiếp từ ảnh bước đầu scan. Tất cả Tr* tính trước SET/RST nên không nhảy qua nhiều bước nếu nhiều cảm biến đã TRUE. One-hot là bất biến cuối scan; SET bước sau rồi RST bước trước có trạng thái trung gian không dùng để điều khiển output.

## Rung (Ladder-IR)
| Rung | Hành động | Điều kiện | Ý nghĩa |
|---|---|---|---|
| r1 | set Idle | `(NOT Idle AND NOT Fill AND NOT Heat AND NOT Hold AND NOT Drain)` | Khởi tạo Idle khi chưa có bước; cold start mọi bit FALSE. |
| r2 | normal StartPulse | `(StartPB AND NOT StartPrev)` | Tạo cạnh lên Start bằng bit nhớ scan trước. |
| r3 | normal StartPrev | `StartPB` | Lưu Start kể cả khi dừng/lỗi/reset để không tự khởi động lại. |
| r4 | TON FillTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Fill AND NOT LevelHigh))` | TON FillTimer 30000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r5 | TON HeatTimer 60000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Heat AND NOT TempReached))` | TON HeatTimer 60000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r6 | TON HoldTimer 15000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND Hold)` | TON HoldTimer 15000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r7 | TON DrainTimer 30000 ms | `(StopOK AND NOT ResetPB AND NOT Alarm AND (Drain AND LevelLow))` | TON DrainTimer 30000 ms; gọi mỗi scan, reset khi không còn điều kiện. |
| r8 | normal Fault | `(NOT HighHighOK OR NOT OverloadOK OR (LevelHigh AND NOT LevelMid) OR (LevelMid AND NOT LevelLow) OR NOT OverTempOK OR FillTimer.Q OR HeatTimer.Q OR DrainTimer.Q OR ((Heat OR Hold) AND NOT LevelMid))` | Phát hiện bảo vệ, cảm biến mức mâu thuẫn, mất mức khi xử lý và timeout. |
| r9 | normal Alarm | `(Fault OR (Alarm AND NOT ResetPB))` | Alarm tự giữ; lỗi đang tồn tại thắng Reset. |
| r10 | normal Permit | `(StopOK AND NOT Alarm AND NOT ResetPB)` | Cho phép chuỗi; dừng, Alarm và Reset ưu tiên Start. |
| r11 | normal Abort | `(NOT StopOK OR Alarm OR ResetPB)` | Huỷ chuỗi và trở về Idle, không xả tự động. |
| r12 | normal Tr0 | `(Permit AND Idle AND StartPulse)` | Chụp chuyển tiếp Idle → Fill trước mọi cập nhật bước. |
| r13 | normal Tr1 | `(Permit AND Fill AND LevelHigh)` | Chụp chuyển tiếp Fill → Heat trước mọi cập nhật bước. |
| r14 | normal Tr2 | `(Permit AND Heat AND TempReached)` | Chụp chuyển tiếp Heat → Hold trước mọi cập nhật bước. |
| r15 | normal Tr3 | `(Permit AND Hold AND HoldTimer.Q)` | Chụp chuyển tiếp Hold → Drain trước mọi cập nhật bước. |
| r16 | normal Tr4 | `(Permit AND Drain AND NOT LevelLow)` | Chụp chuyển tiếp Drain → Idle trước mọi cập nhật bước. |
| r17 | set Fill | `Tr0` | SET bước sau Fill. |
| r18 | reset Idle | `Tr0` | RST bước cũ Idle; dùng bit chuyển tiếp đã chụp. |
| r19 | set Heat | `Tr1` | SET bước sau Heat. |
| r20 | reset Fill | `Tr1` | RST bước cũ Fill; dùng bit chuyển tiếp đã chụp. |
| r21 | set Hold | `Tr2` | SET bước sau Hold. |
| r22 | reset Heat | `Tr2` | RST bước cũ Heat; dùng bit chuyển tiếp đã chụp. |
| r23 | set Drain | `Tr3` | SET bước sau Drain. |
| r24 | reset Hold | `Tr3` | RST bước cũ Hold; dùng bit chuyển tiếp đã chụp. |
| r25 | set Idle | `Tr4` | SET bước sau Idle. |
| r26 | reset Drain | `Tr4` | RST bước cũ Drain; dùng bit chuyển tiếp đã chụp. |
| r27 | reset Fill | `Abort` | Huỷ bước Fill khi dừng/lỗi/reset. |
| r28 | reset Heat | `Abort` | Huỷ bước Heat khi dừng/lỗi/reset. |
| r29 | reset Hold | `Abort` | Huỷ bước Hold khi dừng/lỗi/reset. |
| r30 | reset Drain | `Abort` | Huỷ bước Drain khi dừng/lỗi/reset. |
| r31 | set Idle | `Abort` | Dừng/lỗi/reset ưu tiên cuối cùng trên trạng thái. |
| r32 | normal ValveFill | `(Permit AND Fill AND NOT LevelHigh AND NOT ValveDrain)` | Van nạp khoá chéo van xả, đóng ngay khi đầy. |
| r33 | normal Mixer | `(Permit AND (Heat OR Hold) AND LevelLow)` | Khuấy trong gia nhiệt/giữ nhiệt, chỉ khi có chất lỏng. |
| r34 | normal Heater | `(Permit AND Heat AND NOT TempReached AND LevelMid AND Mixer AND OverTempOK)` | Gia nhiệt có mức chống khô và lệnh khuấy; bảo vệ quá nhiệt. |
| r35 | normal ValveDrain | `(Permit AND Drain AND NOT ValveFill)` | Van xả khoá chéo van nạp. |

## An toàn, giả định và giới hạn
- Thiết kế ứng dụng nội bộ cho học tập/sa bàn; software_checked, chưa IDE/PLC thật.
- StopOK/OverloadOK/HighHighOK/OverTempOK (nếu có) TRUE khi khoẻ. Stop hoặc lỗi đóng mọi van, dừng khuấy/gia nhiệt; không tự xả vì chưa xác nhận đường thu hồi an toàn.
- E-Stop phải là mạch an toàn cứng độc lập; khoá chéo cứng van nạp/xả và bảo vệ nhiệt/mức/contactors theo thiết kế tủ.
- Mức có thứ tự Low <= Mid <= High theo độ cao; High TRUE kéo theo Mid/Low TRUE. Mức mâu thuẫn gây Alarm. Mất mức khi khuấy/gia nhiệt gây Alarm.
- Reset huỷ chuỗi, chỉ xoá Alarm khi nguyên nhân hết; lỗi hiện hữu thắng Reset. Start giữ qua lỗi/reset không tạo cạnh mới. Cold start Start TRUE được coi là cạnh mới; cần quy trình chống tự khởi động ngoài mẫu nếu yêu cầu.
- Mọi biến không lưu. One-hot được kiểm ở cuối scan sau SET/RST, không khẳng định giữa hai rung; không có task/ngắt đọc bước trung gian.
- Timer cố định, scan mô hình 100 ms. Timer gọi trước chuyển bước nên bắt đầu ở scan sau khi vào bước, TRUE đầu tiên ET=0; Q sau P/100 khoảng scan. Cảm biến đích đến đúng hạn ưu tiên thành công vì ngắt timer chờ; Stop/bảo vệ vẫn thắng.
- Timeout nạp và xả 30 s mỗi bước; gia nhiệt 60 s, giữ nhiệt 15 s không điều khiển PID.
- Output chỉ là lệnh, chưa có phản hồi van/contactor; địa chỉ FX3U ví dụ bát phân. Không chẩn đoán được cảm biến kẹt ở trạng thái hợp lý.

Stop không cho xả: đóng kín bồn để tránh đưa chất lỏng nóng/hỗn hợp chưa xử lý vào đường xả chưa được xác nhận. Việc thu hồi bồn sau lỗi cần quy trình riêng; mẫu không có chế độ xả tay. Khóa chéo phần mềm không xác nhận van đã đóng cơ khí.

## Ánh xạ sang SFC/STL thật
- FX3U: ánh xạ Idle sang S0, các bước sang S20 trở đi; khởi tạo S0, dùng STL cho vùng bước và RET kết thúc. Cần thiết kế lại nhánh Stop/Alarm và reset toàn chuỗi. File sinh hiện tại chỉ dùng bit M và SET/RST, không chứa STL/RET. Xem 42ccf0ec3a21 tr.762–765.
- FX5: dựng step, transition và action tương ứng trong SFC/GX Works3 (51d7829ad405 tr.7). Chọn instance timer và cấu hình khởi tạo của dự án, không sao chép địa chỉ FX3U.
- S7-1500: dùng GRAPH với bước khởi đầu Idle và liên động bảo vệ ở action; GRAPH không có trên S7-1200 theo fed04eaddbee tr.11. File siemens_lad.md chỉ hướng dẫn LAD, không phải GRAPH import.
- CODESYS: khi triển khai SFC, ánh xạ mỗi bit bước thành step, Tr* thành transition, đầu ra thành action không lưu; timer reset khi rời step. Đây là hướng dẫn thiết kế nội bộ, cần kiểm tra action qualifier, initial step và thư viện của phiên bản đích, chưa có project SFC đã compile.
Nên dùng SFC gốc khi chuỗi dài, nhiều nhánh/song song, cần giám sát bước hoặc phục hồi thủ công. Không thay SET/RST bằng STL một cách máy móc: phải kiểm chứng lại thời điểm chuyển bước, thứ tự action, ưu tiên bảo vệ và reset timer.

## File và sinh lại
Nguồn chuẩn: program.ladder.json. Bốn file sinh tự động: program.st, program.fx3u.il, program.plcopen.xml, siemens_lad.md. testcases.json chứa kịch bản và bất biến.

`python tools/ladder_ir.py export 30_templates/G03_sequence/tank_heat_mix/program.ladder.json --out 30_templates/G03_sequence/tank_heat_mix`

## Kiểm thử
22 case, 3031 scan mỗi mô hình, 18 bất biến kiểm ở mỗi scan. Phủ chu trình, Stop ở mọi bước hoạt động, giữ Start qua dừng/lỗi, Reset, bảo vệ, mâu thuẫn mức và biên timer.
`python tools/evaluate_templates.py --group G03_sequence --only tank_heat_mix --no-report`

XSD TC6 2.01 kiểm bằng tools/evaluate_ladder_xml.ps1. Hồ sơ kết quả và đột biến ở tracking/s35_review_sample.json. Chỉ mô hình con ST/IL, chưa GX Works/CODESYS/TIA import/compile hoặc PLC thật.

## Nguồn (trang PDF 1-based đã đọc trong 10_processed/text)
- `42ccf0ec3a21` tr.97–98: State relay và chuyển bước; không phải công thức trộn bồn.
- `42ccf0ec3a21` tr.100: Timer thường, cơ sở thời gian FX3U.
- `42ccf0ec3a21` tr.102: Preset K và sai số thời gian theo scan.
- `42ccf0ec3a21` tr.762–765: Gán bước/điều kiện, khởi tạo S0, STL và RET.
- `51d7829ad405` tr.7: FX5 hỗ trợ SFC biểu diễn bước và điều kiện thực thi.
- `fed04eaddbee` tr.11: GRAPH có trên S7-1500, không có trên S7-1200.

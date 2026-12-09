# Máy giặt đơn giản

`washing_machine` · GĐ 6.3 · S35 luồng C · `core_scan_v1` · `software_checked`

## Dùng cho
Mẫu học tập/sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng là thiết kế nội bộ, không phải chương trình máy do hãng công bố.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| StopOK | BOOL | input | X001 |
| OverloadOK | BOOL | input | X002 |
| ResetPB | BOOL | input | X003 |
| DoorClosed | BOOL | input | X004 |
| LevelFull | BOOL | input | X005 |
| LevelEmpty | BOOL | input | X006 |
| FillValve | BOOL | output | Y000 |
| DrainValve | BOOL | output | Y001 |
| MotorFwd | BOOL | output | Y002 |
| MotorRev | BOOL | output | Y003 |
| Spin | BOOL | output | Y004 |
| DoorLock | BOOL | output | Y005 |
| Done | BOOL | output | Y006 |
| Alarm | BOOL | output | Y007 |
| Idle | BOOL | internal | M0 |
| Fill | BOOL | internal | M1 |
| WashFwd | BOOL | internal | M2 |
| PauseFwd | BOOL | internal | M3 |
| WashRev | BOOL | internal | M4 |
| PauseRev | BOOL | internal | M5 |
| Drain | BOOL | internal | M6 |
| Spinning | BOOL | internal | M7 |
| Complete | BOOL | internal | M8 |
| StartPulse | BOOL | internal | M9 |
| StartPrev | BOOL | internal | M10 |
| Active | BOOL | internal | M11 |
| Abort | BOOL | internal | M12 |
| FillTimer | TON | instance | T0 |
| FwdTimer | TON | instance | T1 |
| PauseFwdTimer | TON | instance | T2 |
| RevTimer | TON | instance | T3 |
| PauseRevTimer | TON | instance | T4 |
| DrainTimer | TON | instance | T5 |
| SpinTimer | TON | instance | T6 |
| Go0 | BOOL | internal | M13 |
| Go1 | BOOL | internal | M14 |
| Go2 | BOOL | internal | M15 |
| Go3 | BOOL | internal | M16 |
| Go4 | BOOL | internal | M17 |
| Go5 | BOOL | internal | M18 |
| Go6 | BOOL | internal | M19 |
| Go7 | BOOL | internal | M20 |
| WashCount | CTU | instance | C0 |
| GoStart | BOOL | internal | M21 |

StopOK/OverloadOK = TRUE khi khoẻ. StartPB/ResetPB là nút NO; DoorClosed/CarInPlace và cảm biến hành trình/mức là tín hiệu xác nhận TRUE khi đạt.

## Hoạt động và sơ đồ bước

| Bước | Điều kiện chuyển (khi không Abort) | Bước sau |
|---|---|---|
| Idle | `StartPulse` | Fill |
| Fill | `LevelFull` | WashFwd |
| WashFwd | `FwdTimer.Q` | PauseFwd |
| PauseFwd | `PauseFwdTimer.Q` | WashRev |
| WashRev | `RevTimer.Q` | PauseRev |
| PauseRev | `(PauseRevTimer.Q AND NOT WashCount.Q)` | WashFwd |
| PauseRev | `(PauseRevTimer.Q AND WashCount.Q)` | Drain |
| Drain | `LevelEmpty` | Spinning |
| Spinning | `SpinTimer.Q` | Complete |
| Mọi bước | Stop/bảo vệ/Reset/Alarm | Idle, tắt tải |
| Mọi bit bước OFF | Khởi tạo đầu scan | Idle |

Alarm được giữ khi lỗi; Reset chỉ xoá khi khoẻ và Start đã nhả. Reset không chạy máy. Cần nhấn Start mới sau Reset. Complete là bit bước; Done là đèn đầu ra.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện/đầu vào | Mô tả |
|---|---|---|---|
| r1 | SET Idle | `(NOT Idle AND NOT Fill AND NOT WashFwd AND NOT PauseFwd AND NOT WashRev AND NOT PauseRev AND NOT Drain AND NOT Spinning AND NOT Complete)` | Khởi tạo Idle khi mọi bước đều OFF (cold start). |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Tạo cạnh Start bằng bit scan trước. |
| r3 | NORMAL StartPrev | `StartPB` | Nhớ Start kể cả khi Stop hoặc lỗi; giữ nút không tái khởi động. |
| r4 | NORMAL Active | `(Fill OR WashFwd OR PauseFwd OR WashRev OR PauseRev OR Drain OR Spinning)` | Ảnh chu trình đang chạy trước chuyển bước. |
| r5 | TON FillTimer 30000 | `(Fill AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON FillTimer: 30000 ms; luôn gọi để reset khi điều kiện mất. |
| r6 | TON FwdTimer 5000 | `(WashFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON FwdTimer: 5000 ms; luôn gọi để reset khi điều kiện mất. |
| r7 | TON PauseFwdTimer 1000 | `(PauseFwd AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON PauseFwdTimer: 1000 ms; luôn gọi để reset khi điều kiện mất. |
| r8 | TON RevTimer 5000 | `(WashRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON RevTimer: 5000 ms; luôn gọi để reset khi điều kiện mất. |
| r9 | TON PauseRevTimer 1000 | `(PauseRev AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON PauseRevTimer: 1000 ms; luôn gọi để reset khi điều kiện mất. |
| r10 | TON DrainTimer 30000 | `(Drain AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON DrainTimer: 30000 ms; luôn gọi để reset khi điều kiện mất. |
| r11 | TON SpinTimer 10000 | `(Spinning AND StopOK AND OverloadOK AND DoorClosed AND NOT ResetPB AND NOT Alarm)` | TON SpinTimer: 10000 ms; luôn gọi để reset khi điều kiện mất. |
| r12 | NORMAL Alarm | `(((Active AND (NOT DoorClosed OR NOT OverloadOK)) OR (LevelFull AND LevelEmpty) OR (Fill AND FillTimer.Q AND NOT LevelFull) OR (Drain AND DrainTimer.Q AND NOT LevelEmpty) OR (Spinning AND NOT LevelEmpty)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT DoorClosed)))` | Lỗi ưu tiên Reset. Alarm tự giữ; chỉ xoá khi khoẻ, Reset và Start đã nhả. |
| r13 | NORMAL Abort | `(NOT StopOK OR NOT OverloadOK OR NOT DoorClosed OR ResetPB OR Alarm)` | Dừng/bảo vệ/Reset huỷ chu trình, ưu tiên mọi chuyển bước. |
| r14 | CTU WashCount 3 | `(PauseRev AND PauseRevTimer.Q AND NOT Abort); RESET=(Idle OR Abort)` | Đếm một lần khi hết nghỉ sau nghịch; CTU K3, reset tại Idle/Abort. |
| r15 | NORMAL GoStart | `(Idle AND StartPulse AND NOT Abort)` | Chốt chuyển Idle → Fill; chưa ghi bước. |
| r16 | NORMAL Go0 | `(Fill AND LevelFull AND NOT Abort)` | Chốt chuyển Fill → WashFwd; chưa ghi bước. |
| r17 | NORMAL Go1 | `(WashFwd AND FwdTimer.Q AND NOT Abort)` | Chốt chuyển WashFwd → PauseFwd; chưa ghi bước. |
| r18 | NORMAL Go2 | `(PauseFwd AND PauseFwdTimer.Q AND NOT Abort)` | Chốt chuyển PauseFwd → WashRev; chưa ghi bước. |
| r19 | NORMAL Go3 | `(WashRev AND RevTimer.Q AND NOT Abort)` | Chốt chuyển WashRev → PauseRev; chưa ghi bước. |
| r20 | NORMAL Go4 | `(PauseRev AND (PauseRevTimer.Q AND NOT WashCount.Q) AND NOT Abort)` | Chốt chuyển PauseRev → WashFwd; chưa ghi bước. |
| r21 | NORMAL Go5 | `(PauseRev AND (PauseRevTimer.Q AND WashCount.Q) AND NOT Abort)` | Chốt chuyển PauseRev → Drain; chưa ghi bước. |
| r22 | NORMAL Go6 | `(Drain AND LevelEmpty AND NOT Abort)` | Chốt chuyển Drain → Spinning; chưa ghi bước. |
| r23 | NORMAL Go7 | `(Spinning AND SpinTimer.Q AND NOT Abort)` | Chốt chuyển Spinning → Complete; chưa ghi bước. |
| r24 | SET Fill | `GoStart` | SET bước sau Fill khi GoStart. |
| r25 | RESET Idle | `GoStart` | RST bước trước Idle bằng cùng xung đã chốt. |
| r26 | SET WashFwd | `Go0` | SET bước sau WashFwd khi Go0. |
| r27 | RESET Fill | `Go0` | RST bước trước Fill bằng cùng xung đã chốt. |
| r28 | SET PauseFwd | `Go1` | SET bước sau PauseFwd khi Go1. |
| r29 | RESET WashFwd | `Go1` | RST bước trước WashFwd bằng cùng xung đã chốt. |
| r30 | SET WashRev | `Go2` | SET bước sau WashRev khi Go2. |
| r31 | RESET PauseFwd | `Go2` | RST bước trước PauseFwd bằng cùng xung đã chốt. |
| r32 | SET PauseRev | `Go3` | SET bước sau PauseRev khi Go3. |
| r33 | RESET WashRev | `Go3` | RST bước trước WashRev bằng cùng xung đã chốt. |
| r34 | SET WashFwd | `Go4` | SET bước sau WashFwd khi Go4. |
| r35 | RESET PauseRev | `Go4` | RST bước trước PauseRev bằng cùng xung đã chốt. |
| r36 | SET Drain | `Go5` | SET bước sau Drain khi Go5. |
| r37 | RESET PauseRev | `Go5` | RST bước trước PauseRev bằng cùng xung đã chốt. |
| r38 | SET Spinning | `Go6` | SET bước sau Spinning khi Go6. |
| r39 | RESET Drain | `Go6` | RST bước trước Drain bằng cùng xung đã chốt. |
| r40 | SET Complete | `Go7` | SET bước sau Complete khi Go7. |
| r41 | RESET Spinning | `Go7` | RST bước trước Spinning bằng cùng xung đã chốt. |
| r42 | SET Idle | `Abort` | Abort thắng chuyển bước: Idle về ON. |
| r43 | RESET Fill | `Abort` | Abort thắng chuyển bước: Fill về OFF. |
| r44 | RESET WashFwd | `Abort` | Abort thắng chuyển bước: WashFwd về OFF. |
| r45 | RESET PauseFwd | `Abort` | Abort thắng chuyển bước: PauseFwd về OFF. |
| r46 | RESET WashRev | `Abort` | Abort thắng chuyển bước: WashRev về OFF. |
| r47 | RESET PauseRev | `Abort` | Abort thắng chuyển bước: PauseRev về OFF. |
| r48 | RESET Drain | `Abort` | Abort thắng chuyển bước: Drain về OFF. |
| r49 | RESET Spinning | `Abort` | Abort thắng chuyển bước: Spinning về OFF. |
| r50 | RESET Complete | `Abort` | Abort thắng chuyển bước: Complete về OFF. |
| r51 | NORMAL FillValve | `(Fill AND NOT Abort AND NOT LevelFull AND NOT DrainValve)` | Giải mã đầu ra FillValve sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r52 | NORMAL DrainValve | `(Drain AND NOT Abort AND NOT LevelEmpty AND NOT FillValve)` | Giải mã đầu ra DrainValve sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r53 | NORMAL MotorFwd | `(WashFwd AND NOT Abort AND NOT MotorRev AND NOT Spin)` | Giải mã đầu ra MotorFwd sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r54 | NORMAL MotorRev | `(WashRev AND NOT Abort AND NOT MotorFwd AND NOT Spin)` | Giải mã đầu ra MotorRev sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r55 | NORMAL Spin | `(Spinning AND NOT Abort AND LevelEmpty AND NOT FillValve AND NOT MotorFwd AND NOT MotorRev)` | Giải mã đầu ra Spin sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r56 | NORMAL DoorLock | `(NOT Idle AND NOT Complete AND NOT Abort)` | Giải mã đầu ra DoorLock sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r57 | NORMAL Done | `(Complete AND NOT Abort)` | Giải mã đầu ra Done sau chuyển bước, có cho phép và khoá chéo khi cần. |

## An toàn, giả định và giới hạn
- Thiết kế logic ứng dụng nội bộ cho học tập/sa bàn và điểm khởi đầu kỹ thuật; software_checked, chưa IDE/PLC thật.
- StopOK/OverloadOK TRUE khi khoẻ; Stop ưu tiên Start. Reset huỷ chu trình. Alarm cần Reset khi khoẻ và Start đã nhả, sau đó cạnh Start mới.
- Cold start không lưu, mọi BOOL FALSE; rung đầu tạo Idle. Start đang TRUE lúc cấp nguồn được xem là cạnh lên. Không phục hồi bước sau mất điện.
- One-hot kiểm ở cuối scan; cặp SET bước sau/RST bước trước có khoảng trung gian hai bit ON trong nội bộ scan. Không task/ngắt khác đọc vùng bước.
- Mỗi chuyển tiếp chốt trước SET/RST, tối đa một chuyển tiếp/scan. Timer đọc bước đầu scan, đầu ra đọc bước cuối scan: mỗi pha timer kéo dài preset + 1 scan (100 ms) tính từ lúc vào bước.
- Timer preset cố định; mô hình 100 ms, lần TRUE đầu tiên ET=0. Không dùng ET/CV, số học, so sánh, cạnh chuyên dụng hoặc STL trong IR.
- Địa chỉ FX3U chỉ minh hoạ, X/Y bát phân. Cấu hình M/T/C không lưu; ánh xạ I/O và kiểm chứng trên CPU đích trước sử dụng.
- E-Stop là mạch an toàn cứng độc lập. Liên động điện/cơ cứng cho contactor đảo chiều và van loại trừ nhau; phần mềm không phát hiện contactor hàn dính.
- Cấp/xả timeout 30 s (giả định sa bàn). Cảm biến tới đúng scan timeout thắng timeout; hai cảm biến Full/Empty cùng TRUE báo lỗi.
- Quay thuận 5 s, nghỉ 1 s, nghịch 5 s, nghỉ 1 s; CTU đếm sau nghỉ nghịch, đủ 3 vòng mới xả. Vắt 10 s; mất LevelEmpty khi vắt báo lỗi.
- Mở cửa trong chu trình ngắt mọi tải và giữ Alarm; mở cửa tại Done xoá Done về Idle. DoorLock chỉ là lệnh, không có phản hồi khoá hay xác nhận tốc độ bằng 0.
- Theo quy ước Stop về Idle, DoorLock tắt cả khi dừng/lỗi. Máy thật cần bộ khoá cửa an toàn giữ tới hết quán tính và mức nước an toàn; không dùng mẫu này làm chức năng an toàn cửa.
- Done giữ tới mở cửa/Reset; Stop hoặc mất bảo vệ cũng xoá Done. Không có gia nhiệt, cân bằng tải, kiểm tốc độ hay xả tự động sau lỗi.

## Ánh xạ sang SFC/STL thật
- FX3U: Idle → S0 (khởi tạo khi RUN theo thiết kế dự án), các bước khác → S20 trở đi; hành động dưới STL Sn, chuyển bằng SET bước sau, kết thúc khối bằng RET. STL có ngữ nghĩa chuyển state riêng; không sao chép máy móc cặp SET/RST bit M. Nguồn 42ccf0ec3a21 tr.762–765.
- FX5: dựng step/action/transition trong SFC của GX Works3; giữ liên động đầu ra và giám sát lỗi ngoài phần chuyển bước. Nguồn 51d7829ad405 tr.7.
- S7-1500: GRAPH biểu diễn từng step và transition, có thể tổ chức giám sát theo bước. S7-1200 không có GRAPH theo fed04eaddbee tr.11; dùng LAD/FB phù hợp.
- CODESYS: dựng POU SFC với initial step Idle, action cho tải và transition theo bảng; dùng TON/CTU có instance riêng. Đây là hướng dẫn chuyển thiết kế, chưa kiểm chứng editor/runtime CODESYS; 63b123cc9026 tr.4 chỉ xác nhận mô hình IEC cho phép SFC trong program/FB.
- Nên dùng SFC gốc khi chuỗi dài, có nhánh/hội tụ, cần quan sát bước, chẩn đoán và bảo trì trực quan. Phải kiểm lại thứ tự action/transition, reset timer, bộ đếm và hành vi dừng trên runtime đích; không coi bản LD xuất ra là bản SFC.

## File
- `program.ladder.json`: nguồn chuẩn; chỉ sửa nguồn rồi export.
- `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`: sinh tự động bằng ladder_ir.py.
- `testcases.json`: kịch bản và bất biến cuối mọi scan; input giữ giá trị giữa các step, cold start mỗi case.

Export: `python tools/ladder_ir.py export 30_templates/G03_sequence/washing_machine/program.ladder.json --out 30_templates/G03_sequence/washing_machine`

## Kiểm thử
30 case, 6942 scan mỗi mô hình ST/IL; 69 bất biến.

- Đủ ba vòng CTU; biên 5/1/5/1 s và 10 s; Done tới mở cửa
- Stop tại Fill; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại Fill; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại Fill; lỗi giữ tới Reset, cần Start mới
- Stop tại WashFwd; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại WashFwd; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại WashFwd; lỗi giữ tới Reset, cần Start mới
- Stop tại PauseFwd; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại PauseFwd; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại PauseFwd; lỗi giữ tới Reset, cần Start mới
- Stop tại WashRev; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại WashRev; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại WashRev; lỗi giữ tới Reset, cần Start mới
- Stop tại PauseRev; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại PauseRev; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại PauseRev; lỗi giữ tới Reset, cần Start mới
- Stop tại Drain; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại Drain; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại Drain; lỗi giữ tới Reset, cần Start mới
- Stop tại Spinning; giữ Start qua Stop, nhả rồi chạy lại
- DoorClosed mất tại Spinning; lỗi giữ tới Reset, cần Start mới
- OverloadOK mất tại Spinning; lỗi giữ tới Reset, cần Start mới
- Timeout Fill đúng 30 s; Alarm giữ
- Cảm biến Fill tới đúng biên 30 s thắng timeout
- Timeout Drain đúng 30 s; Alarm giữ
- Cảm biến Drain tới đúng biên 30 s thắng timeout
- Mất xác nhận cạn khi đang vắt
- Hai cảm biến mức cùng TRUE; Reset không che lỗi
- Start đồng thời Stop và Reset ưu tiên
- Reset giữa chu trình, counter được xoá và chu trình mới đủ ba vòng

Chạy: `python tools/evaluate_templates.py --group G03_sequence --only washing_machine --no-report`.
XSD PLCopen được chạy riêng. Chưa import/compile GX Works, CODESYS, TIA Portal hoặc chạy PLC thật.

## Nguồn
Các trang sau đã đọc từ `10_processed/text`, số trang PDF 1-based:
- `42ccf0ec3a21` tr.97–98: State relay S, bước đầu và chuyển bước.
- `42ccf0ec3a21` tr.100–100: Timer thường và cơ sở thời gian FX3U.
- `42ccf0ec3a21` tr.216–217: SET/RST, counter C0 đếm cạnh và bão hoà preset.
- `42ccf0ec3a21` tr.762–765: Gán state/transition, khởi tạo S0, STL và RET.
- `51d7829ad405` tr.7–7: FX5 hỗ trợ ngôn ngữ SFC.
- `fed04eaddbee` tr.11–11: GRAPH trên S7-1500; không có trên S7-1200.
- `63b123cc9026` tr.4–4: IEC: chương trình và FB có thể chứa phần tử SFC; không phải tài liệu API CODESYS.

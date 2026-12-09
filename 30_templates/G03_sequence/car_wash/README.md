# Rửa xe kiểu cổng

`car_wash` · GĐ 6.3 · S35 luồng C · `core_scan_v1` · `software_checked`

## Dùng cho
Mẫu học tập/sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng là thiết kế nội bộ, không phải chương trình máy do hãng công bố.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| StartPB | BOOL | input | X000 |
| StopOK | BOOL | input | X001 |
| OverloadOK | BOOL | input | X002 |
| ResetPB | BOOL | input | X003 |
| CarInPlace | BOOL | input | X004 |
| LimitHome | BOOL | input | X005 |
| LimitEnd | BOOL | input | X006 |
| GantryFwd | BOOL | output | Y000 |
| GantryRev | BOOL | output | Y001 |
| SoapPump | BOOL | output | Y002 |
| RinseWater | BOOL | output | Y003 |
| DryFan | BOOL | output | Y004 |
| Done | BOOL | output | Y005 |
| Alarm | BOOL | output | Y006 |
| Idle | BOOL | internal | M0 |
| SoapFwd | BOOL | internal | M1 |
| Pause1 | BOOL | internal | M2 |
| RinseRev | BOOL | internal | M3 |
| Pause2 | BOOL | internal | M4 |
| DryFwd | BOOL | internal | M5 |
| Pause3 | BOOL | internal | M6 |
| ReturnRev | BOOL | internal | M7 |
| Complete | BOOL | internal | M8 |
| StartPulse | BOOL | internal | M9 |
| StartPrev | BOOL | internal | M10 |
| Active | BOOL | internal | M11 |
| Abort | BOOL | internal | M12 |
| SoapFwdTimer | TON | instance | T0 |
| Pause1Timer | TON | instance | T1 |
| RinseRevTimer | TON | instance | T2 |
| Pause2Timer | TON | instance | T3 |
| DryFwdTimer | TON | instance | T4 |
| Pause3Timer | TON | instance | T5 |
| ReturnRevTimer | TON | instance | T6 |
| Go0 | BOOL | internal | M13 |
| Go1 | BOOL | internal | M14 |
| Go2 | BOOL | internal | M15 |
| Go3 | BOOL | internal | M16 |
| Go4 | BOOL | internal | M17 |
| Go5 | BOOL | internal | M18 |
| Go6 | BOOL | internal | M19 |
| GoStart | BOOL | internal | M20 |

StopOK/OverloadOK = TRUE khi khoẻ. StartPB/ResetPB là nút NO; DoorClosed/CarInPlace và cảm biến hành trình/mức là tín hiệu xác nhận TRUE khi đạt.

## Hoạt động và sơ đồ bước

| Bước | Điều kiện chuyển (khi không Abort) | Bước sau |
|---|---|---|
| Idle | `(StartPulse AND LimitHome AND NOT LimitEnd)` | SoapFwd |
| SoapFwd | `LimitEnd` | Pause1 |
| Pause1 | `Pause1Timer.Q` | RinseRev |
| RinseRev | `LimitHome` | Pause2 |
| Pause2 | `Pause2Timer.Q` | DryFwd |
| DryFwd | `LimitEnd` | Pause3 |
| Pause3 | `Pause3Timer.Q` | ReturnRev |
| ReturnRev | `LimitHome` | Complete |
| Mọi bước | Stop/bảo vệ/Reset/Alarm | Idle, tắt tải |
| Mọi bit bước OFF | Khởi tạo đầu scan | Idle |

Alarm được giữ khi lỗi; Reset chỉ xoá khi khoẻ và Start đã nhả. Reset không chạy máy. Cần nhấn Start mới sau Reset. Complete là bit bước; Done là đèn đầu ra.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện/đầu vào | Mô tả |
|---|---|---|---|
| r1 | SET Idle | `(NOT Idle AND NOT SoapFwd AND NOT Pause1 AND NOT RinseRev AND NOT Pause2 AND NOT DryFwd AND NOT Pause3 AND NOT ReturnRev AND NOT Complete)` | Khởi tạo Idle khi mọi bước đều OFF (cold start). |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Tạo cạnh Start bằng bit scan trước. |
| r3 | NORMAL StartPrev | `StartPB` | Nhớ Start kể cả khi Stop hoặc lỗi; giữ nút không tái khởi động. |
| r4 | NORMAL Active | `(SoapFwd OR Pause1 OR RinseRev OR Pause2 OR DryFwd OR Pause3 OR ReturnRev)` | Ảnh chu trình đang chạy trước chuyển bước. |
| r5 | TON SoapFwdTimer 20000 | `(SoapFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON SoapFwdTimer: 20000 ms; luôn gọi để reset khi điều kiện mất. |
| r6 | TON Pause1Timer 1000 | `(Pause1 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause1Timer: 1000 ms; luôn gọi để reset khi điều kiện mất. |
| r7 | TON RinseRevTimer 20000 | `(RinseRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON RinseRevTimer: 20000 ms; luôn gọi để reset khi điều kiện mất. |
| r8 | TON Pause2Timer 1000 | `(Pause2 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause2Timer: 1000 ms; luôn gọi để reset khi điều kiện mất. |
| r9 | TON DryFwdTimer 20000 | `(DryFwd AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON DryFwdTimer: 20000 ms; luôn gọi để reset khi điều kiện mất. |
| r10 | TON Pause3Timer 1000 | `(Pause3 AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON Pause3Timer: 1000 ms; luôn gọi để reset khi điều kiện mất. |
| r11 | TON ReturnRevTimer 20000 | `(ReturnRev AND StopOK AND OverloadOK AND CarInPlace AND NOT ResetPB AND NOT Alarm)` | TON ReturnRevTimer: 20000 ms; luôn gọi để reset khi điều kiện mất. |
| r12 | NORMAL Alarm | `(((Active AND (NOT CarInPlace OR NOT OverloadOK)) OR (LimitHome AND LimitEnd) OR (SoapFwd AND SoapFwdTimer.Q AND NOT LimitEnd) OR (RinseRev AND RinseRevTimer.Q AND NOT LimitHome) OR (DryFwd AND DryFwdTimer.Q AND NOT LimitEnd) OR (ReturnRev AND ReturnRevTimer.Q AND NOT LimitHome)) OR (Alarm AND (NOT ResetPB OR StartPB OR NOT StopOK OR NOT OverloadOK OR NOT CarInPlace)))` | Lỗi ưu tiên Reset. Alarm tự giữ; chỉ xoá khi khoẻ, Reset và Start đã nhả. |
| r13 | NORMAL Abort | `(NOT StopOK OR NOT OverloadOK OR NOT CarInPlace OR ResetPB OR Alarm)` | Dừng/bảo vệ/Reset huỷ chu trình, ưu tiên mọi chuyển bước. |
| r14 | NORMAL GoStart | `(Idle AND (StartPulse AND LimitHome AND NOT LimitEnd) AND NOT Abort)` | Chốt chuyển Idle → SoapFwd; chưa ghi bước. |
| r15 | NORMAL Go0 | `(SoapFwd AND LimitEnd AND NOT Abort)` | Chốt chuyển SoapFwd → Pause1; chưa ghi bước. |
| r16 | NORMAL Go1 | `(Pause1 AND Pause1Timer.Q AND NOT Abort)` | Chốt chuyển Pause1 → RinseRev; chưa ghi bước. |
| r17 | NORMAL Go2 | `(RinseRev AND LimitHome AND NOT Abort)` | Chốt chuyển RinseRev → Pause2; chưa ghi bước. |
| r18 | NORMAL Go3 | `(Pause2 AND Pause2Timer.Q AND NOT Abort)` | Chốt chuyển Pause2 → DryFwd; chưa ghi bước. |
| r19 | NORMAL Go4 | `(DryFwd AND LimitEnd AND NOT Abort)` | Chốt chuyển DryFwd → Pause3; chưa ghi bước. |
| r20 | NORMAL Go5 | `(Pause3 AND Pause3Timer.Q AND NOT Abort)` | Chốt chuyển Pause3 → ReturnRev; chưa ghi bước. |
| r21 | NORMAL Go6 | `(ReturnRev AND LimitHome AND NOT Abort)` | Chốt chuyển ReturnRev → Complete; chưa ghi bước. |
| r22 | SET SoapFwd | `GoStart` | SET bước sau SoapFwd khi GoStart. |
| r23 | RESET Idle | `GoStart` | RST bước trước Idle bằng cùng xung đã chốt. |
| r24 | SET Pause1 | `Go0` | SET bước sau Pause1 khi Go0. |
| r25 | RESET SoapFwd | `Go0` | RST bước trước SoapFwd bằng cùng xung đã chốt. |
| r26 | SET RinseRev | `Go1` | SET bước sau RinseRev khi Go1. |
| r27 | RESET Pause1 | `Go1` | RST bước trước Pause1 bằng cùng xung đã chốt. |
| r28 | SET Pause2 | `Go2` | SET bước sau Pause2 khi Go2. |
| r29 | RESET RinseRev | `Go2` | RST bước trước RinseRev bằng cùng xung đã chốt. |
| r30 | SET DryFwd | `Go3` | SET bước sau DryFwd khi Go3. |
| r31 | RESET Pause2 | `Go3` | RST bước trước Pause2 bằng cùng xung đã chốt. |
| r32 | SET Pause3 | `Go4` | SET bước sau Pause3 khi Go4. |
| r33 | RESET DryFwd | `Go4` | RST bước trước DryFwd bằng cùng xung đã chốt. |
| r34 | SET ReturnRev | `Go5` | SET bước sau ReturnRev khi Go5. |
| r35 | RESET Pause3 | `Go5` | RST bước trước Pause3 bằng cùng xung đã chốt. |
| r36 | SET Complete | `Go6` | SET bước sau Complete khi Go6. |
| r37 | RESET ReturnRev | `Go6` | RST bước trước ReturnRev bằng cùng xung đã chốt. |
| r38 | SET Idle | `Abort` | Abort thắng chuyển bước: Idle về ON. |
| r39 | RESET SoapFwd | `Abort` | Abort thắng chuyển bước: SoapFwd về OFF. |
| r40 | RESET Pause1 | `Abort` | Abort thắng chuyển bước: Pause1 về OFF. |
| r41 | RESET RinseRev | `Abort` | Abort thắng chuyển bước: RinseRev về OFF. |
| r42 | RESET Pause2 | `Abort` | Abort thắng chuyển bước: Pause2 về OFF. |
| r43 | RESET DryFwd | `Abort` | Abort thắng chuyển bước: DryFwd về OFF. |
| r44 | RESET Pause3 | `Abort` | Abort thắng chuyển bước: Pause3 về OFF. |
| r45 | RESET ReturnRev | `Abort` | Abort thắng chuyển bước: ReturnRev về OFF. |
| r46 | RESET Complete | `Abort` | Abort thắng chuyển bước: Complete về OFF. |
| r47 | NORMAL GantryFwd | `((SoapFwd OR DryFwd) AND NOT Abort AND NOT LimitEnd AND NOT GantryRev)` | Giải mã đầu ra GantryFwd sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r48 | NORMAL GantryRev | `((RinseRev OR ReturnRev) AND NOT Abort AND NOT LimitHome AND NOT GantryFwd)` | Giải mã đầu ra GantryRev sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r49 | NORMAL SoapPump | `(SoapFwd AND GantryFwd AND NOT RinseWater)` | Giải mã đầu ra SoapPump sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r50 | NORMAL RinseWater | `(RinseRev AND GantryRev AND NOT SoapPump)` | Giải mã đầu ra RinseWater sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r51 | NORMAL DryFan | `(DryFwd AND GantryFwd)` | Giải mã đầu ra DryFan sau chuyển bước, có cho phép và khoá chéo khi cần. |
| r52 | NORMAL Done | `(Complete AND NOT Abort)` | Giải mã đầu ra Done sau chuyển bước, có cho phép và khoá chéo khi cần. |

## An toàn, giả định và giới hạn
- Thiết kế logic ứng dụng nội bộ cho học tập/sa bàn và điểm khởi đầu kỹ thuật; software_checked, chưa IDE/PLC thật.
- StopOK/OverloadOK TRUE khi khoẻ; Stop ưu tiên Start. Reset huỷ chu trình. Alarm cần Reset khi khoẻ và Start đã nhả, sau đó cạnh Start mới.
- Cold start không lưu, mọi BOOL FALSE; rung đầu tạo Idle. Start đang TRUE lúc cấp nguồn được xem là cạnh lên. Không phục hồi bước sau mất điện.
- One-hot kiểm ở cuối scan; cặp SET bước sau/RST bước trước có khoảng trung gian hai bit ON trong nội bộ scan. Không task/ngắt khác đọc vùng bước.
- Mỗi chuyển tiếp chốt trước SET/RST, tối đa một chuyển tiếp/scan. Timer đọc bước đầu scan, đầu ra đọc bước cuối scan: mỗi pha timer kéo dài preset + 1 scan (100 ms) tính từ lúc vào bước.
- Timer preset cố định; mô hình 100 ms, lần TRUE đầu tiên ET=0. Không dùng ET/CV, số học, so sánh, cạnh chuyên dụng hoặc STL trong IR.
- Địa chỉ FX3U chỉ minh hoạ, X/Y bát phân. Cấu hình M/T/C không lưu; ánh xạ I/O và kiểm chứng trên CPU đích trước sử dụng.
- E-Stop là mạch an toàn cứng độc lập. Liên động điện/cơ cứng cho contactor đảo chiều và van loại trừ nhau; phần mềm không phát hiện contactor hàn dính.
- Start chỉ được nhận ở Home, CarInPlace TRUE và End FALSE; cổng ngoài Home cần quy trình đưa về bằng tay riêng, mẫu không tự homing.
- Mỗi hành trình timeout 20 s; chạm đích đúng scan timeout thắng timeout. Hai hành trình cùng TRUE báo Alarm; cảm biến đích kẹt TRUE đơn lẻ chưa được chẩn đoán đầy đủ.
- Bổ sung ba bước nghỉ 1 s giữa đảo chiều (thực tế mô hình 1,1 s). Bơm/xả nước/quạt chỉ ON khi có lệnh chuyển động tương ứng.
- CarInPlace mất trong cả bước nghỉ cũng giữ Alarm, tắt toàn bộ tải và về Idle. Khôi phục xe không tự chạy; Reset rồi cạnh Start mới tại Home.
- Done giữ đến Reset, Stop hoặc xe rời vị trí. Không có bàn chải, phát hiện người, chống va chạm, phản hồi contactor hay xác nhận tốc độ dừng.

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

Export: `python tools/ladder_ir.py export 30_templates/G03_sequence/car_wash/program.ladder.json --out 30_templates/G03_sequence/car_wash`

## Kiểm thử
34 case, 2710 scan mỗi mô hình ST/IL; 65 bất biến.

- Đủ bốn hành trình, ba khoảng nghỉ và Done giữ tới Reset
- Stop tại SoapFwd; giữ Start không chạy lại
- CarInPlace mất tại SoapFwd; phục hồi phải Reset/Start
- OverloadOK mất tại SoapFwd; phục hồi phải Reset/Start
- Stop tại Pause1; giữ Start không chạy lại
- CarInPlace mất tại Pause1; phục hồi phải Reset/Start
- OverloadOK mất tại Pause1; phục hồi phải Reset/Start
- Stop tại RinseRev; giữ Start không chạy lại
- CarInPlace mất tại RinseRev; phục hồi phải Reset/Start
- OverloadOK mất tại RinseRev; phục hồi phải Reset/Start
- Stop tại Pause2; giữ Start không chạy lại
- CarInPlace mất tại Pause2; phục hồi phải Reset/Start
- OverloadOK mất tại Pause2; phục hồi phải Reset/Start
- Stop tại DryFwd; giữ Start không chạy lại
- CarInPlace mất tại DryFwd; phục hồi phải Reset/Start
- OverloadOK mất tại DryFwd; phục hồi phải Reset/Start
- Stop tại Pause3; giữ Start không chạy lại
- CarInPlace mất tại Pause3; phục hồi phải Reset/Start
- OverloadOK mất tại Pause3; phục hồi phải Reset/Start
- Stop tại ReturnRev; giữ Start không chạy lại
- CarInPlace mất tại ReturnRev; phục hồi phải Reset/Start
- OverloadOK mất tại ReturnRev; phục hồi phải Reset/Start
- Kẹt SoapFwd; biên timeout 20 s
- Đích SoapFwd tới đúng biên timeout
- Kẹt RinseRev; biên timeout 20 s
- Đích RinseRev tới đúng biên timeout
- Kẹt DryFwd; biên timeout 20 s
- Đích DryFwd tới đúng biên timeout
- Kẹt ReturnRev; biên timeout 20 s
- Đích ReturnRev tới đúng biên timeout
- Không Start ngoài Home hoặc không có xe
- Hai limit cùng TRUE; lỗi thắng Reset
- Start cùng Stop hoặc Reset không chạy
- Done xoá khi xe rời vị trí, không báo lỗi mới

Chạy: `python tools/evaluate_templates.py --group G03_sequence --only car_wash --no-report`.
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

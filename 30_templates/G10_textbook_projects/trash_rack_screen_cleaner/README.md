# Bộ làm sạch lưới chắn rác

trash_rack_screen_cleaner · GĐ 6.10 · core_scan_v1 · software_checked

## Dùng cho

Sa bàn xử lý nước thải, điều khiển một bộ cào lưới chắn rác và băng tải chuyển rác. Dựa trên ví dụ trash rack trong Lessons In Industrial Instrumentation, PLC Handbook và các mẫu jam_watchdog, auto_manual_mode, motor_dol_fault_hmi, pump_station_pid_vfd.

## Biến và ánh xạ FX3U + S7-1200

Địa chỉ đề xuất cho sa bàn, cần đối chiếu CPU, module và vùng nhớ đang sử dụng.

| Biến | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Dừng khẩn khỏe |
| StopOK | X001 | I0.1 | Stop khỏe |
| BeltOverloadOK | X002 | I0.2 | Quá tải băng tải khỏe |
| RakeOverloadOK | X003 | I0.3 | Quá tải cào khỏe |
| SelHand | X004 | I0.4 | Chọn Hand |
| SelAuto | X005 | I0.5 | Chọn Auto |
| ResetPB | X006 | I0.6 | Nút Reset |
| DiffHigh | X007 | I0.7 | Chênh mức hoặc áp cao |
| BeltFB | X010 | I1.0 | Phản hồi băng tải chạy |
| StrokeSensor | X011 | I1.1 | Xung hành trình cào |
| HandBelt | X012 | I1.2 | Nút giữ chạy băng tải |
| HandRake | X013 | I1.3 | Nút giữ chạy cào |
| BeltCmd | Y000 | Q0.0 | Lệnh contactor băng tải |
| RakeCmd | Y001 | Q0.1 | Lệnh contactor cào |
| Horn | Y002 | Q0.2 | Còi lỗi |
| FaultLamp | Y003 | Q0.3 | Đèn lỗi |
| ClogAlarm | Y004 | Q0.4 | Đèn lưới nghẽn |
| AutoLamp | Y005 | Q0.5 | Đèn chọn Auto |
| HandLamp | Y006 | Q0.6 | Đèn chọn Hand |
| HandMode | M0 | M0.0 | Hand hợp lệ |
| AutoMode | M1 | M0.1 | Auto hợp lệ |
| Healthy | M2 | M0.2 | Tổng bảo vệ khỏe |
| ResetRise | M3 | M0.3 | Cạnh Reset |
| PrevReset | M4 | M0.4 | Nhớ Reset |
| StrokeRise | M5 | M0.5 | Cạnh hành trình |
| PrevStroke | M6 | M0.6 | Nhớ hành trình |
| FaultCause | M7 | M0.7 | Nguyên nhân lỗi |
| ResetAllowed | M8 | M1.0 | Điều kiện xóa lỗi |
| Fault | M9 | M1.1 | Lỗi tự giữ |
| MasterEnable | M10 | M1.2 | Cho phép tải logic |
| Finish | M11 | M1.3 | Xung kết thúc chu kỳ |
| Clogged | M12 | M1.4 | Chốt nghẽn |
| AutoPermit | M13 | M1.5 | Cho phép Auto |
| StartCycle | M14 | M1.6 | Xung bắt đầu chu kỳ |
| ToRake | M15 | M1.7 | Điều kiện sang cào |
| ToPost | M16 | M2.0 | Điều kiện sang xả |
| PrePhase | M17 | M2.1 | Bước chạy băng tải trước |
| RakePhase | M18 | M2.2 | Bước cào |
| PostPhase | M19 | M2.3 | Bước chạy xả |
| HandArmed | M20 | M2.4 | Đã nhả nút Hand |
| PickupTimer | T0 | instance TON | Giám sát phản hồi 5 s |
| NoPulseTimer | T1 | instance TON | Giám sát thiếu xung 20 s |
| RakeTimeout | T2 | instance TON | Timeout cào Auto 30 s |
| PreTimer | T3 | instance TON | Trễ trước 3 s |
| PostTimer | T4 | instance TON | Chạy xả 10 s |
| DiffTimer | T5 | instance TON | Lọc chênh mức 5 s |
| IntervalTimer | T6 | instance TON | Hẹn giờ 30 s sa bàn |
| StrokeCount | C0 | instance CTU | Bộ đếm hành trình PV=2 |
| ClogCount | C1 | instance CTU | Bộ đếm chu kỳ nghẽn PV=4 |

## Hoạt động

- Off khi cả hai selector OFF. Hai selector cùng ON cũng khóa tải. Đèn Auto và Hand hiển thị chế độ hợp lệ.
- Auto khởi động khi DiffHigh liên tục 5 s hoặc hẹn giờ lúc rảnh đạt 30 s sa bàn. Hẹn giờ thực tế 30 phút, hệ số rút ngắn 60; các timer khác giữ nguyên. Hẹn giờ bắt đầu lại khi rảnh sau chu kỳ hoặc khi mất điều kiện Auto.
- Chạy băng tải trước, đợi BeltFB liên tục 3 s rồi chạy cào. Không có phản hồi sau 5 s kể từ khi có lệnh băng tải gây Fault.
- CTU đếm hai cạnh lên StrokeSensor trong bước cào Auto. Cảm biến giữ ON hoặc đã ON trước khi cào không tạo thêm lượt đếm. Đủ N=2 thì dừng cào, băng tải chạy xả 10 s rồi dừng.
- Thiếu cạnh hành trình 20 s khi cào có lệnh, tổng thời gian cào Auto đạt 30 s, quá tải, mất EStopOK hoặc mất BeltFB khi cào đang chạy đều chốt Fault. Timeout ưu tiên khi trùng cạnh hoàn thành. Fault bật còi và đèn lỗi, cắt hai tải. StopOK mất cắt tải mà không chốt Fault riêng.
- Khi chu kỳ kết thúc thành công mà DiffHigh còn ON, bộ đếm nghẽn tăng. Sau một chu kỳ đầu và ba lần chạy lại (PV=4), ClogAlarm tự giữ và khóa Auto. Bộ đếm reset khi DiffHigh OFF, ra Auto hoặc mất MasterEnable. Cảnh báo nghẽn riêng với Fault, không bật còi lỗi.
- Hand cần nhả cả hai nút trong trạng thái khỏe trước khi được phép chạy tay. Giữ HandBelt chạy băng tải, giữ thêm HandRake và có BeltFB thì chạy cào. Nhả HandBelt cắt cả lệnh cào. Hand được phép khi chỉ có cảnh báo nghẽn; mọi bảo vệ khác vẫn có hiệu lực.
- Reset theo cạnh lên, chỉ khi cả hai selector OFF, EStopOK, StopOK và hai OverloadOK khỏe, BeltFB OFF. Reset nghẽn yêu cầu thêm DiffHigh OFF. Giữ Reset khóa MasterEnable. Sau Stop, Auto có thể khởi động chu kỳ mới khi đủ điều kiện thời gian.

## Trình tự/trạng thái

| Rung | Chức năng |
|---|---|
| r1-r7 | Chọn chế độ, bảo vệ khỏe, cạnh Reset và hành trình |
| r8-r14 | Giám sát lệnh scan trước, chốt Fault, Reset và MCR |
| r15-r20 | Timer trước/sau, đếm hành trình, kết thúc, đếm và chốt nghẽn |
| r21-r26 | Cho phép Auto, định thời yêu cầu, chuyển bước |
| r27-r29 | PrePhase, RakePhase, PostPhase loại trừ nhau; cả ba OFF là Idle |
| r30-r37 | Cho phép Hand, xuất lệnh và hiển thị |

## An toàn

MasterEnable là cổng MCR logic. Dừng khẩn, ngắt năng lượng, bảo vệ quá tải và bảo vệ cơ khí phải có mạch cứng độc lập theo đánh giá rủi ro. PLC thường và phản hồi contactor chỉ phục vụ học tập, điều khiển và giám sát. Dừng ưu tiên, cào yêu cầu cả lệnh và phản hồi băng tải. Hai động cơ cần chạy đồng thời trong bước cào; ba bước Auto loại trừ nhau. Mất điều kiện chạy hoặc đổi chế độ hủy chu kỳ hiện tại.

## Phần thiết kế thêm ngoài sách

Sách mô tả PLC điều khiển trình tự lưới tự làm sạch, động cơ, cảm biến mức/áp, ghi đè tay, timer/counter/sequencer; PLC Handbook trình bày khởi động động cơ và bảo vệ quá tải. Sách không cung cấp Ladder đầy đủ cho mẫu này. Toàn bộ cấu trúc rung, chế độ Off/Hand/Auto, preset 5/3/10/20/30 s, hẹn giờ rút ngắn, N=2, ba lần chạy lại, khóa phản hồi, điều kiện Reset, lỗi tự giữ, cảnh báo nghẽn và đèn là thiết kế bổ sung theo đề bài và giả định sa bàn.

## Giả định

- DiffHigh là tín hiệu công tắc hoặc bộ so sánh chênh mức/áp độc lập. Ngưỡng vật lý do người thiết kế xác định.
- Các tín hiệu OK TRUE khi khỏe. BeltFB phản ánh trạng thái chạy độc lập với lệnh. StrokeSensor cần ON và OFF đủ lâu để PLC nhận cạnh; không thay thế bộ đếm tốc độ cao.
- Cold start không retentive. Thiếu tín hiệu bảo vệ lúc khởi động lạnh có thể chốt Fault. Khi selector vật lý vẫn ở Auto, yêu cầu tự động có thể khởi động sau thời gian định trước; bố trí chống tái khởi động ngoài PLC nếu đánh giá rủi ro yêu cầu.
- Scan test 100 ms. TON tính t=0 tại scan IN TRUE đầu tiên. Timer giám sát đọc lệnh/bước scan trước, có thể trễ một scan khi bắt đầu hoặc chuyển bước. PreTimer tính từ lúc PrePhase có BeltFB.
- N=2 và PV=4 là hằng trong IR. Khi đổi N cần đánh giá timeout và kiểm thử lại. Timeout tổng Auto 30 s độc lập watchdog 20 s; Hand dùng watchdog thiếu xung, không giới hạn tổng thời gian giữ nút.

## Kiểm thử

Kết quả thực tế trên mô hình thư viện, scan 100 ms:

| Lệnh | Kết quả |
|---|---|
| `python tools/ladder_ir.py validate 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json --out 30_templates/G10_textbook_projects/trash_rack_screen_cleaner` | EXPORTED; tái xuất sau chuẩn hóa LF, SHA-256 cả bốn file không đổi |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only trash_rack_screen_cleaner --no-report` | 42 checks đạt, 1 mẫu |
| `python tools/plc_validate.py --template trash_rack_screen_cleaner` | valid=true, ok=true, 21/21 ca đạt |
| `python tools/plc_lint.py 30_templates/G10_textbook_projects/trash_rack_screen_cleaner/program.ladder.json` | 0 error, 0 warning, 7 info L011 |
| `python tools/mutate_templates.py --group G10_textbook_projects --only trash_rack_screen_cleaner --all --targets ".*"` | 35/40 mutant bị diệt, 5 tương đương |

31 invariant; 21 ca bao phủ chế độ, ngưỡng và thời gian, đếm cạnh, quá tải, mất phản hồi, timeout, dừng khẩn, Reset, cảnh báo nghẽn và đổi chế độ sát biên.

7 info L011 đều có chủ đích: r4 đọc PrevReset trước r5; r6 đọc PrevStroke trước r7 để phát hiện cạnh; r8 đọc BeltCmd trước r31; r9 đọc RakeCmd trước r32 để giám sát lệnh scan trước; r10 đọc RakePhase trước r28; r15 đọc PrePhase trước r27; r16 đọc PostPhase trước r29 để định thời và chuyển bước theo trạng thái scan trước.

Năm mutant còn lại tương đương theo thứ tự scan (tool dùng chỉ số 0-based):

| Mutant | Lý do |
|---|---|
| 17 Finish -PostPhase (r18) | PostTimer.Q từ r16 chỉ TRUE khi PostPhase đang TRUE; chưa có rung nào ghi lại PostPhase trước r18. |
| 23 StartCycle -AutoPermit (r24) | DiffTimer.Q và IntervalTimer.Q vừa được cập nhật ở r22-r23 với IN phụ thuộc AutoPermit; khi mất AutoPermit, cả hai Q FALSE trước r24. |
| 24 ToRake -PrePhase (r25) | PreTimer.Q ở r15 đòi hỏi PrePhase TRUE; PrePhase chưa được ghi lại trước r25. |
| 24 ToRake -BeltFB (r25) | PreTimer.Q ở r15 cũng đòi hỏi BeltFB TRUE trong cùng scan. |
| 31 RakeCmd -MasterEnable (r32) | BeltCmd đã được cập nhật ở r31 và chỉ TRUE nếu MasterEnable TRUE. |

Công cụ mutation chỉ xét các điều kiện nhiều nhánh/tiếp điểm có thể bỏ hợp lệ trong phạm vi triển khai của nó; kết quả 35/40 không đại diện cho mọi dạng lỗi chương trình.

## Nguồn

- 22256a8f4e25, trang PDF 795-796, mục 12.1; trang 851-853, 856-857, mục 12.4. Lessons In Industrial Instrumentation v2.33, Kuphaldt, CC BY.
- 6a68d631c972, trang PDF 43-45. PLC Handbook, AutomationDirect.
- 42ccf0ec3a21, trang PDF 90-109, 185-204. FX3U thiết bị, timer, counter và lệnh logic.
- 2858fe1bb0a9, trang PDF 81-91, 201-211. S7-1200 vùng nhớ, TON, CTU.
- 31932c6bc71b, trang PDF 1382-1383, 1393-1394. FX5 CTU và TON.
- 63b123cc9026, trang PDF 39-41. IEC CTU và TON.

## Giới hạn

Mẫu chỉ được kiểm tra bằng mô hình ST-subset và FX3U IL-subset của thư viện. Chưa import/compile trong IDE hãng, chưa chạy PLC thật hoặc thử động cơ, dòng nước, cảm biến và độ trễ contactor. Trước khi dùng trên sa bàn, xác minh địa chỉ, thời gian, cấu hình không lưu và mạch bảo vệ độc lập.

# Máy trạng thái bốn bước tuần tự

`step_sequence` · GĐ 6.3 · S35 · `core_scan_v1` · `software_checked`

## Dùng cho

Idle → S1 (Done1) → S2 (3 s) → S3 (Done3) → S4 (2 s). CycleMode TRUE về S1; FALSE về Idle. S1/S3 có timeout riêng 10 s, đặt Alarm tự giữ.

Khung học tập, sa bàn và điểm khởi đầu cho kỹ sư nhân bản. Logic ứng dụng, thời gian đặt và cách xử lý lỗi là thiết kế nội bộ; không phải chương trình máy được hãng chứng nhận.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ | Ý nghĩa |
|---|---|---|---|---|
| StartPB | BOOL | input | X000 | Nút Start, cạnh lên bằng bit nhớ |
| StopOK | BOOL | input | X001 | TRUE khi tiếp điểm dừng NC khoẻ |
| OverloadOK | BOOL | input | X002 | TRUE khi bảo vệ tải khoẻ; FALSE giữ Alarm |
| ResetPB | BOOL | input | X003 | Cạnh xác nhận lỗi; mức TRUE cũng huỷ chu trình |
| CycleMode | BOOL | input | X004 | TRUE liên tục, FALSE một chu trình; đọc cuối S4 |
| Done1 | BOOL | input | X005 | Mức hoàn thành S1 |
| Done3 | BOOL | input | X006 | Mức hoàn thành S3 |
| Out1 | BOOL | output | Y000 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| Out2 | BOOL | output | Y001 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| Out3 | BOOL | output | Y002 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| Out4 | BOOL | output | Y003 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| Running | BOOL | output | Y004 | Đèn báo bước làm việc active |
| Alarm | BOOL | output | Y005 | Lỗi tự giữ, không lưu qua mất điện |
| Idle | BOOL | internal | M0 | Bước chờ/khởi tạo |
| S1 | BOOL | internal | M1 | Bit bước one-hot tại cuối scan |
| S2 | BOOL | internal | M2 | Bit bước one-hot tại cuối scan |
| S3 | BOOL | internal | M3 | Bit bước one-hot tại cuối scan |
| S4 | BOOL | internal | M4 | Bit bước one-hot tại cuối scan |
| StartPulse | BOOL | internal | M5 | Xung cạnh lên một scan |
| StartPrev | BOOL | internal | M6 | Nhớ mức nút từ scan trước |
| ResetPulse | BOOL | internal | M7 | Xung cạnh lên một scan |
| ResetPrev | BOOL | internal | M8 | Nhớ mức nút từ scan trước |
| Permit | BOOL | internal | M9 | Cho phép sau kiểm tra Stop, bảo vệ, Alarm và Reset |
| Abort | BOOL | internal | M10 | Huỷ chu trình khi không Permit |
| GoStart | BOOL | internal | M11 | Bit chuyển tiếp chụp trước SET/RST |
| Go12 | BOOL | internal | M12 | Bit chuyển tiếp chụp trước SET/RST |
| Go23 | BOOL | internal | M13 | Bit chuyển tiếp chụp trước SET/RST |
| Go34 | BOOL | internal | M14 | Bit chuyển tiếp chụp trước SET/RST |
| Go41 | BOOL | internal | M15 | Bit chuyển tiếp chụp trước SET/RST |
| Go40 | BOOL | internal | M16 | Bit chuyển tiếp chụp trước SET/RST |
| S2Timer | TON | instance | T0 | TON 3000 ms |
| S4Timer | TON | instance | T1 | TON 2000 ms |
| Wait1Timeout | TON | instance | T2 | TON 10000 ms |
| Wait3Timeout | TON | instance | T3 | TON 10000 ms |

## Sơ đồ bước và chuyển tiếp

Mọi chuyển tiếp yêu cầu Permit. Stop, bảo vệ lỗi hoặc Reset đưa mọi bước về Idle và tắt các lệnh tải cùng scan. Alarm vẫn sáng để báo lỗi; đây là ngoại lệ có chủ đích đối với đầu ra báo trạng thái.

| Bước | Điều kiện chuyển | Bước sau |
|---|---|---|
| Idle | `StartPulse` | S1 |
| S1 | `Done1` | S2 |
| S2 | `S2Timer.Q` | S3 |
| S3 | `Done3` | S4 |
| S4 | `(S4Timer.Q AND CycleMode)` | S1 |
| S4 | `(S4Timer.Q AND NOT CycleMode)` | Idle |

## Hoạt động theo scan

Tất cả TON được gọi trước khi chụp các điều kiện chuyển. Sau đó SET bước đích và RST bước nguồn bằng cùng bit chuyển tiếp. Vì mọi điều kiện được chụp trước, không có chuyển dây chuyền qua nhiều bước trong một scan. Đầu ra chỉ được tính sau toàn bộ SET/RST và xử lý Abort.

Bất biến one-hot là tại ranh giới scan/ảnh output: trong khoảng giữa SET bước sau và RST bước trước có hai bit bước TRUE tạm thời. Không đặt lệnh output hay task khác đọc các bit bước giữa các rung này. Cold start ban đầu mọi bit FALSE, rung khởi tạo đặt Idle ở scan đầu.

Mốc timer: scan vào bước chưa bắt đầu TON; scan kế tiếp là t=0. Vì vậy từ scan vào S2 đến scan rời S2 là 31 khoảng 100 ms với preset 3 s; S4 là 21 khoảng. Đây là độ trễ mô hình do thứ tự rung, không phải cam kết thời gian PLC thật. Timeout 10 s đạt tại lần gọi TRUE thứ 101, tức 10,1 s sau scan vào bước.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện | Mô tả |
|---|---|---|---|
| r1 | NORMAL StartPulse | `(StartPB AND NOT StartPrev)` | Tạo cạnh lên từ bit nhớ scan trước. |
| r2 | NORMAL StartPrev | `StartPB` | Cập nhật nhớ cạnh, kể cả khi dừng/lỗi. |
| r3 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev)` | Tạo cạnh lên từ bit nhớ scan trước. |
| r4 | NORMAL ResetPrev | `ResetPB` | Cập nhật nhớ cạnh, kể cả khi dừng/lỗi. |
| r5 | SET Idle | `(NOT Idle AND NOT S1 AND NOT S2 AND NOT S3 AND NOT S4)` | Khởi tạo Idle khi không có bước nào active. |
| r6 | RESET Alarm | `(ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB)` | Xác nhận lỗi khi đã Idle và Start nhả. |
| r7 | TON S2Timer 3000 ms | `(S2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S2: 3000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r8 | TON S4Timer 2000 ms | `(S4 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S4: 2000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r9 | TON Wait1Timeout 10000 ms | `(S1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S1: 10000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r10 | TON Wait3Timeout 10000 ms | `(S3 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON S3: 10000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r11 | SET Alarm | `(NOT OverloadOK OR Wait1Timeout.Q OR Wait3Timeout.Q)` | Lỗi ưu tiên sau reset; tự giữ đến cạnh Reset hợp lệ. |
| r12 | NORMAL Permit | `(StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | Cho phép chuyển bước và đầu ra. |
| r13 | NORMAL Abort | `NOT Permit` | Huỷ chu trình khi dừng, lỗi hoặc Reset. |
| r14 | NORMAL GoStart | `(Permit AND Idle AND StartPulse)` | Chụp điều kiện Idle -> S1 trước khi ghi bất kỳ bước nào. |
| r15 | NORMAL Go12 | `(Permit AND S1 AND Done1)` | Chụp điều kiện S1 -> S2 trước khi ghi bất kỳ bước nào. |
| r16 | NORMAL Go23 | `(Permit AND S2 AND S2Timer.Q)` | Chụp điều kiện S2 -> S3 trước khi ghi bất kỳ bước nào. |
| r17 | NORMAL Go34 | `(Permit AND S3 AND Done3)` | Chụp điều kiện S3 -> S4 trước khi ghi bất kỳ bước nào. |
| r18 | NORMAL Go41 | `(Permit AND S4 AND (S4Timer.Q AND CycleMode))` | Chụp điều kiện S4 -> S1 trước khi ghi bất kỳ bước nào. |
| r19 | NORMAL Go40 | `(Permit AND S4 AND (S4Timer.Q AND NOT CycleMode))` | Chụp điều kiện S4 -> Idle trước khi ghi bất kỳ bước nào. |
| r20 | SET S1 | `GoStart` | SET bước sau S1 bằng GoStart. |
| r21 | RESET Idle | `GoStart` | RST bước trước Idle bằng cùng bit chuyển tiếp GoStart. |
| r22 | SET S2 | `Go12` | SET bước sau S2 bằng Go12. |
| r23 | RESET S1 | `Go12` | RST bước trước S1 bằng cùng bit chuyển tiếp Go12. |
| r24 | SET S3 | `Go23` | SET bước sau S3 bằng Go23. |
| r25 | RESET S2 | `Go23` | RST bước trước S2 bằng cùng bit chuyển tiếp Go23. |
| r26 | SET S4 | `Go34` | SET bước sau S4 bằng Go34. |
| r27 | RESET S3 | `Go34` | RST bước trước S3 bằng cùng bit chuyển tiếp Go34. |
| r28 | SET S1 | `Go41` | SET bước sau S1 bằng Go41. |
| r29 | RESET S4 | `Go41` | RST bước trước S4 bằng cùng bit chuyển tiếp Go41. |
| r30 | SET Idle | `Go40` | SET bước sau Idle bằng Go40. |
| r31 | RESET S4 | `Go40` | RST bước trước S4 bằng cùng bit chuyển tiếp Go40. |
| r32 | RESET S1 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r33 | RESET S2 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r34 | RESET S3 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r35 | RESET S4 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r36 | SET Idle | `Abort` | Dừng/bảo vệ đưa về Idle trong cùng scan. |
| r37 | NORMAL Out1 | `(Permit AND S1 AND NOT Idle AND NOT S2 AND NOT S3 AND NOT S4)` | Lệnh S1; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r38 | NORMAL Out2 | `(Permit AND S2 AND NOT Idle AND NOT S1 AND NOT S3 AND NOT S4)` | Lệnh S2; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r39 | NORMAL Out3 | `(Permit AND S3 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S4)` | Lệnh S3; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r40 | NORMAL Out4 | `(Permit AND S4 AND NOT Idle AND NOT S1 AND NOT S2 AND NOT S3)` | Lệnh S4; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r41 | NORMAL Running | `(Permit AND (S1 OR S2 OR S3 OR S4))` | Đèn báo có bước làm việc active. |

## Đấu nối, an toàn và giới hạn

- Thiết kế ứng dụng nội bộ cho học tập và sa bàn; software_checked, chưa IDE/PLC thật.
- Cold start không lưu. Start TRUE khi cấp điện được coi là cạnh lên. Alarm không lưu qua mất điện.
- StopOK/OverloadOK TRUE khi khoẻ. Stop, lỗi hoặc Reset đưa về Idle; giữ Start không tự chạy lại.
- Reset chỉ xoá Alarm bằng cạnh lên khi đầu scan đã Idle, bảo vệ khoẻ và Start nhả; sau đó nhả Reset và nhấn Start mới.
- Chụp tất cả chuyển tiếp trước SET/RST: tối đa một chuyển mỗi scan. One-hot kiểm tại cuối scan; SET bước sau rồi RST bước trước tạo chồng bit nội bộ tạm thời giữa hai rung, chưa cập nhật đầu ra.
- Timer chạy trước chuyển tiếp nên bắt đầu ở scan sau scan vào bước. Q đạt sau P/100+1 lần gọi TRUE, scan mô hình 100 ms.
- E-Stop là mạch an toàn cứng độc lập. Đầu ra có khoá chéo bằng các bit bước khác; tải loại trừ nhau cần khoá chéo cứng và thời gian nhả cơ khí phù hợp.
- Done1/Done3 là mức, không phải cạnh; cảm biến kẹt TRUE sẽ chuyển ở scan kế sau khi vào bước. Timeout thắng Done ở cùng biên 10 s. CycleMode đọc tại lúc kết thúc S4.

Các tiếp điểm NC của các bước khác tạo khoá chéo logic cho từng đầu ra. Không có thời gian chết giữa hai lệnh liên tiếp: nếu nhân bản thành van hai cuộn hoặc đảo chiều, phải bổ sung bước trung gian và xác nhận thời gian nhả thực tế. Giữ khoá chéo điện/cơ độc lập. E-Stop phải dùng mạch an toàn cứng; StopOK chỉ là lệnh điều khiển thông thường.

Reset giữa chu trình huỷ bước nhưng không tự khởi động. Reset giữ trước lúc có lỗi không tự xác nhận lỗi: cần nhả rồi nhấn lại trong Idle. OverloadOK FALSE đặt Alarm cả khi Idle; khi phục hồi vẫn cần Reset rồi Start mới.

## Ánh xạ sang SFC/STL thật

| Nền tảng | Cách dựng tương ứng |
|---|---|
| FX3U STL/RET | Gán Idle cho S0, các bước làm việc cho S20 trở đi; khởi tạo S0 bằng mạch khởi tạo dự án. Dùng STL Sx cho thân bước, điều kiện và SET bước kế; kết thúc vùng bằng RET. Với nhảy/lặp về bước trước, dùng quy tắc OUT state của manual tr.791, không thay máy móc mọi SET/RST M thành SET/RST S. |
| FX5 SFC | Tạo initial step Idle, action cho đầu ra và transition theo bảng; rẽ chọn lọc bằng RecipeA/NOT RecipeA, hợp hai đường vào Finish. FX5 có SFC theo 51d7829ad405 tr.7. |
| S7-1500 GRAPH | Dựng initial step, actions, transitions và nhánh chọn lọc trong GRAPH. Hỗ trợ ngôn ngữ được xác nhận ở fed04eaddbee tr.11; cấu hình giám sát/lỗi/reset phải được kiểm thử theo phiên bản TIA. |
| CODESYS SFC | Ánh xạ đề xuất: initial step Idle, action không lưu cho lệnh tải, alternative branch với RecipeA và NOT RecipeA, hai đường hợp trước Finish. Phần này là hướng dẫn thiết kế, chưa kiểm chứng cú pháp/import hay thứ tự thực thi của runtime CODESYS đích. |

Dùng SFC gốc khi chuỗi có nhiều bước, cần giám sát trực quan hoặc bảo trì transition/action. Khi chuyển đổi phải kiểm lại thứ tự action/transition, nhiều chuyển trong một scan, reset timer, lưu bước và phục hồi lỗi. File FX3U hiện tại dùng M với SET/RST, không chứa STL/RET; file PLCopen là LD, không phải SFC. Nhánh chọn lọc chỉ một đường chạy; không dùng parallel split/join để thay thế.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ được sinh bằng exporter. `testcases.json` là kịch bản độc lập.

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py export 30_templates/G03_sequence/step_sequence/program.ladder.json --out 30_templates/G03_sequence/step_sequence
python tools/ladder_ir.py validate 30_templates/G03_sequence/step_sequence/program.ladder.json
python tools/evaluate_templates.py --group G03_sequence --only step_sequence --no-report
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\step_sequence -Expected 1 -ReportPath tracking\template_xml_validation_one.json
```

## Kiểm thử

23 case, 1251 scan mỗi mô hình, 28 invariant kiểm từng scan; ST/IL đối chiếu mọi biến. Schema/ngữ nghĩa, export ổn định, liên kết XML và XSD được kiểm riêng. Đột biến 3/3 bị bắt: timer sớm 100 ms, bỏ StopOK khỏi Permit, bỏ RST bước nguồn. Không dùng đột biến bỏ khoá chéo dư thừa làm bằng chứng test mạnh.

- Chu trình đơn; giữ Start không tự lặp
- Chu trình liên tục rồi đổi một chu trình
- Timeout S1; Done tại biên=False; reset và chạy lại
- Timeout S1; Done tại biên=True; reset và chạy lại
- Done S1 trước timeout một scan
- Timeout S3; Done tại biên=False; reset và chạy lại
- Timeout S3; Done tại biên=True; reset và chạy lại
- Done S3 trước timeout một scan
- Cảm biến TRUE từ đầu không bỏ qua nhiều bước một scan
- StopOK tại S1; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại S1; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại S1; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại S2; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại S2; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại S2; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại S3; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại S3; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại S3; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại S4; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại S4; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại S4; giữ Start qua phục hồi rồi khởi động mới
- Stop thắng Start; không tự chạy khi phục hồi
- Bảo vệ lỗi; Reset giữ qua phục hồi không xoá; Start cùng Reset bị chặn

Chưa nhập/biên dịch trên GX Works, TIA Portal, CODESYS hay chạy PLC thật. Không nâng mức quá software_checked.

## Nguồn

Đã đọc các trang sau trong `10_processed/text/<group>/<doc_id>.md` có dấu `<!-- page: n -->`; toàn bộ số trang là PDF 1-based. Không đọc library.db.
- `42ccf0ec3a21` tr.97: State relay S, STL và SFC.
- `42ccf0ec3a21` tr.100: Timer thường và cơ sở thời gian FX3U.
- `42ccf0ec3a21` tr.102: Preset K và sai số timer theo scan.
- `42ccf0ec3a21` tr.216–217: SET/RST giữ và xoá bit theo thứ tự thực thi.
- `42ccf0ec3a21` tr.762: Gán bước ban đầu S0-S9, bước sau và điều kiện chuyển.
- `42ccf0ec3a21` tr.766: Khoá chéo trong chương trình và ngoài PLC; timer ở bước kề nhau.
- `42ccf0ec3a21` tr.773–774: Selective branch và selective recombination khác nhánh song song.
- `42ccf0ec3a21` tr.790–791: STL/RET, chuyển trạng thái và OUT cho jump/repeat.
- `51d7829ad405` tr.7: FX5 hỗ trợ SFC theo bước và điều kiện thực thi.
- `fed04eaddbee` tr.11: GRAPH được hỗ trợ trên S7-1500, không trên S7-1200.

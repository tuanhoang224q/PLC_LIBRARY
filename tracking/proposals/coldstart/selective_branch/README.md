# Rẽ nhánh chọn lọc và hợp nhánh

`selective_branch` · GĐ 6.3 · S35 · `core_scan_v1` · `software_checked`

## Dùng cho

Idle → StartStep 1 s → chọn A1 2 s → A2 2 s hoặc B1 4 s → Finish 1 s → Idle. RecipeA TRUE chọn A, FALSE chọn B. Đổi Recipe trước thời điểm chuyển StartStep có hiệu lực; sau đó không đổi nhánh.

Khung học tập, sa bàn và điểm khởi đầu cho kỹ sư nhân bản. Logic ứng dụng, thời gian đặt và cách xử lý lỗi là thiết kế nội bộ; không phải chương trình máy được hãng chứng nhận.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ | Ý nghĩa |
|---|---|---|---|---|
| StartPB | BOOL | input | X000 | Nút Start, cạnh lên bằng bit nhớ |
| StopOK | BOOL | input | X001 | TRUE khi tiếp điểm dừng NC khoẻ |
| OverloadOK | BOOL | input | X002 | TRUE khi bảo vệ tải khoẻ; FALSE giữ Alarm |
| ResetPB | BOOL | input | X003 | Cạnh xác nhận lỗi; mức TRUE cũng huỷ chu trình |
| RecipeA | BOOL | input | X004 | Công tắc recipe, chốt bằng bước nhánh khi rời StartStep |
| OutStart | BOOL | output | Y000 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| OutA1 | BOOL | output | Y001 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| OutA2 | BOOL | output | Y002 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| OutB1 | BOOL | output | Y003 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| OutFinish | BOOL | output | Y004 | Lệnh đầu ra cho bước tương ứng, không phải phản hồi tải |
| Running | BOOL | output | Y005 | Đèn báo bước làm việc active |
| Alarm | BOOL | output | Y006 | Lỗi tự giữ, không lưu qua mất điện |
| Idle | BOOL | internal | M0 | Bước chờ/khởi tạo |
| StartStep | BOOL | internal | M1 | Bit bước one-hot tại cuối scan |
| A1 | BOOL | internal | M2 | Bit bước one-hot tại cuối scan |
| A2 | BOOL | internal | M3 | Bit bước one-hot tại cuối scan |
| B1 | BOOL | internal | M4 | Bit bước one-hot tại cuối scan |
| Finish | BOOL | internal | M5 | Bit bước one-hot tại cuối scan |
| StartPulse | BOOL | internal | M6 | Xung cạnh lên một scan |
| StartPrev | BOOL | internal | M7 | Nhớ mức nút từ scan trước |
| ResetPulse | BOOL | internal | M8 | Xung cạnh lên một scan |
| ResetPrev | BOOL | internal | M9 | Nhớ mức nút từ scan trước |
| Permit | BOOL | internal | M10 | Cho phép sau kiểm tra Stop, bảo vệ, Alarm và Reset |
| Abort | BOOL | internal | M11 | Huỷ chu trình khi không Permit |
| GoStart | BOOL | internal | M12 | Bit chuyển tiếp chụp trước SET/RST |
| ChooseA | BOOL | internal | M13 | Bit chuyển tiếp chụp trước SET/RST |
| ChooseB | BOOL | internal | M14 | Bit chuyển tiếp chụp trước SET/RST |
| GoA2 | BOOL | internal | M15 | Bit chuyển tiếp chụp trước SET/RST |
| AJoin | BOOL | internal | M16 | Bit chuyển tiếp chụp trước SET/RST |
| BJoin | BOOL | internal | M17 | Bit chuyển tiếp chụp trước SET/RST |
| GoIdle | BOOL | internal | M18 | Bit chuyển tiếp chụp trước SET/RST |
| Initialized | BOOL | internal | M19 | TRUE sau scan đầu, không lưu |
| StartTimer | TON | instance | T0 | TON 1000 ms |
| A1Timer | TON | instance | T1 | TON 2000 ms |
| A2Timer | TON | instance | T2 | TON 2000 ms |
| B1Timer | TON | instance | T3 | TON 4000 ms |
| FinishTimer | TON | instance | T4 | TON 1000 ms |

## Sơ đồ bước và chuyển tiếp

Mọi chuyển tiếp yêu cầu Permit. Stop, bảo vệ lỗi hoặc Reset đưa mọi bước về Idle và tắt các lệnh tải cùng scan. Alarm vẫn sáng để báo lỗi; đây là ngoại lệ có chủ đích đối với đầu ra báo trạng thái.

| Bước | Điều kiện chuyển | Bước sau |
|---|---|---|
| Idle | `StartPulse` | StartStep |
| StartStep | `(StartTimer.Q AND RecipeA)` | A1 |
| StartStep | `(StartTimer.Q AND NOT RecipeA)` | B1 |
| A1 | `A1Timer.Q` | A2 |
| A2 | `A2Timer.Q` | Finish |
| B1 | `B1Timer.Q` | Finish |
| Finish | `FinishTimer.Q` | Idle |

## Hoạt động theo scan

Tất cả TON được gọi trước khi chụp các điều kiện chuyển. Sau đó SET bước đích và RST bước nguồn bằng cùng bit chuyển tiếp. Vì mọi điều kiện được chụp trước, không có chuyển dây chuyền qua nhiều bước trong một scan. Đầu ra chỉ được tính sau toàn bộ SET/RST và xử lý Abort.

Bất biến one-hot là tại ranh giới scan/ảnh output: trong khoảng giữa SET bước sau và RST bước trước có hai bit bước TRUE tạm thời. Không đặt lệnh output hay task khác đọc các bit bước giữa các rung này. Cold start ban đầu mọi bit FALSE, rung khởi tạo đặt Idle ở scan đầu. Initialized chỉ SET ở rung cuối; StartPB giữ TRUE ở scan đầu không tạo StartPulse, StartPrev vẫn lấy mẫu.

Mốc timer: scan vào bước chưa bắt đầu TON; scan kế tiếp là t=0. StartStep/Finish dài 11 khoảng 100 ms từ scan vào đến scan rời bước; A1/A2 dài 21 khoảng, B1 dài 41 khoảng. Đây là độ trễ mô hình do thứ tự rung, không phải cam kết thời gian PLC thật.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện | Mô tả |
|---|---|---|---|
| r1 | NORMAL StartPulse | `(Initialized AND StartPB AND NOT StartPrev)` | Chặn cạnh Start ở scan đầu. |
| r2 | NORMAL StartPrev | `StartPB` | Cập nhật nhớ cạnh, kể cả khi dừng/lỗi. |
| r3 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev)` | Tạo cạnh lên từ bit nhớ scan trước. |
| r4 | NORMAL ResetPrev | `ResetPB` | Cập nhật nhớ cạnh, kể cả khi dừng/lỗi. |
| r5 | SET Idle | `(NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | Khởi tạo Idle khi không có bước nào active. |
| r6 | RESET Alarm | `(ResetPulse AND Idle AND StopOK AND OverloadOK AND NOT StartPB)` | Xác nhận lỗi khi đã Idle và Start nhả. |
| r7 | TON StartTimer 1000 ms | `(StartStep AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON StartStep: 1000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r8 | TON A1Timer 2000 ms | `(A1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A1: 2000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r9 | TON A2Timer 2000 ms | `(A2 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON A2: 2000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r10 | TON B1Timer 4000 ms | `(B1 AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON B1: 4000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r11 | TON FinishTimer 1000 ms | `(Finish AND StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | TON Finish: 1000 ms; luôn gọi mỗi scan để reset khi IN FALSE. |
| r12 | SET Alarm | `NOT OverloadOK` | Lỗi ưu tiên sau reset; tự giữ đến cạnh Reset hợp lệ. |
| r13 | NORMAL Permit | `(StopOK AND OverloadOK AND NOT Alarm AND NOT ResetPB)` | Cho phép chuyển bước và đầu ra. |
| r14 | NORMAL Abort | `NOT Permit` | Huỷ chu trình khi dừng, lỗi hoặc Reset. |
| r15 | NORMAL GoStart | `(Permit AND Idle AND StartPulse)` | Chụp điều kiện Idle -> StartStep trước khi ghi bất kỳ bước nào. |
| r16 | NORMAL ChooseA | `(Permit AND StartStep AND (StartTimer.Q AND RecipeA))` | Chụp điều kiện StartStep -> A1 trước khi ghi bất kỳ bước nào. |
| r17 | NORMAL ChooseB | `(Permit AND StartStep AND (StartTimer.Q AND NOT RecipeA))` | Chụp điều kiện StartStep -> B1 trước khi ghi bất kỳ bước nào. |
| r18 | NORMAL GoA2 | `(Permit AND A1 AND A1Timer.Q)` | Chụp điều kiện A1 -> A2 trước khi ghi bất kỳ bước nào. |
| r19 | NORMAL AJoin | `(Permit AND A2 AND A2Timer.Q)` | Chụp điều kiện A2 -> Finish trước khi ghi bất kỳ bước nào. |
| r20 | NORMAL BJoin | `(Permit AND B1 AND B1Timer.Q)` | Chụp điều kiện B1 -> Finish trước khi ghi bất kỳ bước nào. |
| r21 | NORMAL GoIdle | `(Permit AND Finish AND FinishTimer.Q)` | Chụp điều kiện Finish -> Idle trước khi ghi bất kỳ bước nào. |
| r22 | SET StartStep | `GoStart` | SET bước sau StartStep bằng GoStart. |
| r23 | RESET Idle | `GoStart` | RST bước trước Idle bằng cùng bit chuyển tiếp GoStart. |
| r24 | SET A1 | `ChooseA` | SET bước sau A1 bằng ChooseA. |
| r25 | RESET StartStep | `ChooseA` | RST bước trước StartStep bằng cùng bit chuyển tiếp ChooseA. |
| r26 | SET B1 | `ChooseB` | SET bước sau B1 bằng ChooseB. |
| r27 | RESET StartStep | `ChooseB` | RST bước trước StartStep bằng cùng bit chuyển tiếp ChooseB. |
| r28 | SET A2 | `GoA2` | SET bước sau A2 bằng GoA2. |
| r29 | RESET A1 | `GoA2` | RST bước trước A1 bằng cùng bit chuyển tiếp GoA2. |
| r30 | SET Finish | `AJoin` | SET bước sau Finish bằng AJoin. |
| r31 | RESET A2 | `AJoin` | RST bước trước A2 bằng cùng bit chuyển tiếp AJoin. |
| r32 | SET Finish | `BJoin` | SET bước sau Finish bằng BJoin. |
| r33 | RESET B1 | `BJoin` | RST bước trước B1 bằng cùng bit chuyển tiếp BJoin. |
| r34 | SET Idle | `GoIdle` | SET bước sau Idle bằng GoIdle. |
| r35 | RESET Finish | `GoIdle` | RST bước trước Finish bằng cùng bit chuyển tiếp GoIdle. |
| r36 | RESET StartStep | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r37 | RESET A1 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r38 | RESET A2 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r39 | RESET B1 | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r40 | RESET Finish | `Abort` | Dừng/bảo vệ ưu tiên, xoá bước đang chạy. |
| r41 | SET Idle | `Abort` | Dừng/bảo vệ đưa về Idle trong cùng scan. |
| r42 | NORMAL OutStart | `(Permit AND StartStep AND NOT Idle AND NOT A1 AND NOT A2 AND NOT B1 AND NOT Finish)` | Lệnh StartStep; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r43 | NORMAL OutA1 | `(Permit AND A1 AND NOT Idle AND NOT StartStep AND NOT A2 AND NOT B1 AND NOT Finish)` | Lệnh A1; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r44 | NORMAL OutA2 | `(Permit AND A2 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT B1 AND NOT Finish)` | Lệnh A2; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r45 | NORMAL OutB1 | `(Permit AND B1 AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT Finish)` | Lệnh B1; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r46 | NORMAL OutFinish | `(Permit AND Finish AND NOT Idle AND NOT StartStep AND NOT A1 AND NOT A2 AND NOT B1)` | Lệnh Finish; khoá chéo mọi bước còn lại, sau toàn bộ chuyển bước. |
| r47 | NORMAL Running | `(Permit AND (StartStep OR A1 OR A2 OR B1 OR Finish))` | Đèn báo có bước làm việc active. |
| r48 | SET Initialized | `NOT Initialized` | Đánh dấu kết thúc scan khởi tạo. |

## Đấu nối, an toàn và giới hạn

- Thiết kế ứng dụng nội bộ cho học tập và sa bàn; software_checked, chưa IDE/PLC thật.
- Cold start không lưu. Start TRUE trong scan đầu bị bỏ qua; phải nhả và nhấn lại để khởi động. Alarm không lưu qua mất điện.
- StopOK/OverloadOK TRUE khi khoẻ. Stop, lỗi hoặc Reset đưa về Idle; giữ Start không tự chạy lại.
- Reset chỉ xoá Alarm bằng cạnh lên khi đầu scan đã Idle, bảo vệ khoẻ và Start nhả; sau đó nhả Reset và nhấn Start mới.
- Chụp tất cả chuyển tiếp trước SET/RST: tối đa một chuyển mỗi scan. One-hot kiểm tại cuối scan; SET bước sau rồi RST bước trước tạo chồng bit nội bộ tạm thời giữa hai rung, chưa cập nhật đầu ra.
- Timer chạy trước chuyển tiếp nên bắt đầu ở scan sau scan vào bước. Q đạt sau P/100+1 lần gọi TRUE, scan mô hình 100 ms.
- E-Stop là mạch an toàn cứng độc lập. Đầu ra có khoá chéo bằng các bit bước khác; tải loại trừ nhau cần khoá chéo cứng và thời gian nhả cơ khí phù hợp.
- Start 1 s; A1/A2 mỗi bước 2 s; B1 4 s; Finish 1 s. Recipe chỉ đọc tại chuyển khỏi StartStep. Không có bước chờ cảm biến nên không thêm watchdog timer; OverloadOK tạo Alarm giữ.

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
python tools/ladder_ir.py export tracking/proposals/coldstart/selective_branch/program.ladder.json --out tracking/proposals/coldstart/selective_branch
python tools/ladder_ir.py validate tracking/proposals/coldstart/selective_branch/program.ladder.json
python tools/plc_validate.py tracking/proposals/coldstart/selective_branch/program.ladder.json --testcases tracking/proposals/coldstart/selective_branch/testcases.json
```

## Kiểm thử

19 case, 604 scan mỗi mô hình, 40 invariant kiểm từng scan; ST/IL đối chiếu mọi biến. Schema/ngữ nghĩa, export ổn định, liên kết XML và XSD được kiểm riêng. Đột biến 3/3 bị bắt: timer sớm 100 ms, bỏ StopOK khỏi Permit, bỏ RST bước nguồn. Không dùng đột biến bỏ khoá chéo dư thừa làm bằng chứng test mạnh.

- Nhánh A: đổi Recipe trước/sau chọn; biên mọi timer; restart
- Nhánh B: đổi Recipe trước/sau chọn; biên mọi timer; restart
- StopOK tại StartStep; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại StartStep; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại StartStep; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại A1; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại A1; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại A1; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại A2; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại A2; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại A2; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại B1; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại B1; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại B1; giữ Start qua phục hồi rồi khởi động mới
- StopOK tại Finish; giữ Start qua phục hồi rồi khởi động mới
- OverloadOK tại Finish; giữ Start qua phục hồi rồi khởi động mới
- ResetPB tại Finish; giữ Start qua phục hồi rồi khởi động mới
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

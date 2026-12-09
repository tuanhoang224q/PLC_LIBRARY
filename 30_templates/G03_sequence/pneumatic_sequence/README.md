# Chuỗi hai xi lanh A+ B+ B− A−

`pneumatic_sequence` · GĐ 6.3 · S35 luồng D · `core_scan_v1` · `software_checked`

## Dùng cho

Hai xi lanh thực hiện A+ → B+ → B− → A−. Start chỉ nhận tại a0 AND b0; CycleMode lặp ở cuối chu trình, không tự chạy từ Idle.

Mẫu học tập, sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng, xử lý Stop và phục hồi là thiết kế nội bộ; nguồn chỉ xác nhận lệnh và phương pháp lập trình.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ | Ý nghĩa |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Nút Start, dùng cạnh lên sau scan khởi tạo |
| ResetPB | BOOL | Input | X001 | Xác nhận lỗi bằng cạnh lên; không chạy máy |
| StopOK | BOOL | Input | X002 | TRUE khi mạch dừng khoẻ |
| PressureOK | BOOL | Input | X003 | TRUE khi áp suất cho phép khoẻ |
| CycleMode | BOOL | Input | X004 | TRUE lặp chu kỳ, xét tại cuối A− |
| a0 | BOOL | Input | X005 | Xi lanh A ở gốc |
| a1 | BOOL | Input | X006 | Xi lanh A ra hết |
| b0 | BOOL | Input | X007 | Xi lanh B ở gốc |
| b1 | BOOL | Input | X010 | Xi lanh B ra hết |
| A_Ext | BOOL | Output | Y000 | Cuộn van A ra |
| A_Ret | BOOL | Output | Y001 | Cuộn van A vào |
| B_Ext | BOOL | Output | Y002 | Cuộn van B ra |
| B_Ret | BOOL | Output | Y003 | Cuộn van B vào |
| Alarm | BOOL | Output | Y004 | Lỗi tự giữ, reset có điều kiện |
| Idle | BOOL | Nội bộ | M0 | Bước khởi tạo/chờ Start; không đồng nghĩa cơ khí đã ở gốc |
| StepAExt | BOOL | Nội bộ | M1 | Bit bước one-hot |
| StepBExt | BOOL | Nội bộ | M2 | Bit bước one-hot |
| StepBRet | BOOL | Nội bộ | M3 | Bit bước one-hot |
| StepARet | BOOL | Nội bộ | M4 | Bit bước one-hot |
| StartPulse | BOOL | Nội bộ | M5 | Xem rung ghi biến bên dưới |
| StartPrev | BOOL | Nội bộ | M6 | Xem rung ghi biến bên dưới |
| ResetPulse | BOOL | Nội bộ | M7 | Xem rung ghi biến bên dưới |
| ResetPrev | BOOL | Nội bộ | M8 | Xem rung ghi biến bên dưới |
| Healthy | BOOL | Nội bộ | M9 | Xem rung ghi biến bên dưới |
| StepAExtTimer | TON | FB | T0 | 5000 ms |
| StepBExtTimer | TON | FB | T1 | 5000 ms |
| StepBRetTimer | TON | FB | T2 | 5000 ms |
| StepARetTimer | TON | FB | T3 | 5000 ms |
| SensorFault | BOOL | Nội bộ | M10 | Xem rung ghi biến bên dưới |
| Timeout | BOOL | Nội bộ | M11 | Xem rung ghi biến bên dưới |
| Enabled | BOOL | Nội bộ | M12 | Xem rung ghi biến bên dưới |
| Go1 | BOOL | Nội bộ | M13 | Xem rung ghi biến bên dưới |
| Go2 | BOOL | Nội bộ | M14 | Xem rung ghi biến bên dưới |
| Go3 | BOOL | Nội bộ | M15 | Xem rung ghi biến bên dưới |
| Go4 | BOOL | Nội bộ | M16 | Xem rung ghi biến bên dưới |
| Go5 | BOOL | Nội bộ | M17 | Xem rung ghi biến bên dưới |
| Go6 | BOOL | Nội bộ | M18 | Xem rung ghi biến bên dưới |
| Abort | BOOL | Nội bộ | M19 | Xem rung ghi biến bên dưới |
| Initialized | BOOL | Nội bộ | M20 | Xem rung ghi biến bên dưới |

X/Y là bát phân; M/T/C là thập phân. Địa chỉ chỉ là ví dụ, hai mẫu dùng độc lập, không ghép nguyên xi vì trùng địa chỉ. Tất cả biến không lưu.

## Bước và chuyển tiếp

Mọi chuyển thường cần Enabled = Healthy AND NOT Alarm. Reset chỉ chặn khởi động (Go1); giữ Reset khi đang chạy không treo bước. Chốt Go trước khi đổi bước; đầu ra tính sau toàn bộ chuyển/huỷ bước.

| Bước | Điều kiện chuyển bổ sung | Bước sau |
|---|---|---|
| Idle | `(StartPulse AND a0 AND b0)` | StepAExt |
| StepAExt | `a1` | StepBExt |
| StepBExt | `b1` | StepBRet |
| StepBRet | `b0` | StepARet |
| StepARet | `(a0 AND b0 AND CycleMode)` | StepAExt |
| StepARet | `(a0 AND b0 AND NOT CycleMode)` | Idle |
| Mọi bước | Stop/bảo vệ không khoẻ hoặc lỗi ngắt chuỗi (xem Abort) | Idle |

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Mô tả |
|---|---|---|---|
| r1 | SET Idle | `NOT Initialized` | Khởi tạo bước Idle ở cold start. |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev AND Initialized)` | Chốt cạnh lên Start bằng bit nhớ scan trước. |
| r3 | NORMAL StartPrev | `StartPB` | Cập nhật bộ nhớ Start sau khi lấy cạnh. |
| r4 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev AND Initialized)` | Chốt cạnh lên Reset bằng bit nhớ scan trước. |
| r5 | NORMAL ResetPrev | `ResetPB` | Cập nhật bộ nhớ Reset sau khi lấy cạnh. |
| r6 | NORMAL Healthy | `(StopOK AND PressureOK)` | Cho phép khi dừng và bảo vệ đều khoẻ. |
| r7 | TON StepAExtTimer 5000 ms | `(StepAExt AND Healthy)` | TON StepAExtTimer giám sát StepAExt; gọi mỗi scan, kể cả FALSE. |
| r8 | TON StepBExtTimer 5000 ms | `(StepBExt AND Healthy)` | TON StepBExtTimer giám sát StepBExt; gọi mỗi scan, kể cả FALSE. |
| r9 | TON StepBRetTimer 5000 ms | `(StepBRet AND Healthy)` | TON StepBRetTimer giám sát StepBRet; gọi mỗi scan, kể cả FALSE. |
| r10 | TON StepARetTimer 5000 ms | `(StepARet AND Healthy)` | TON StepARetTimer giám sát StepARet; gọi mỗi scan, kể cả FALSE. |
| r11 | NORMAL SensorFault | `((a0 AND a1) OR (b0 AND b1))` | Hai cảm biến đối đầu cùng TRUE là lỗi. |
| r12 | NORMAL Timeout | `(StepAExtTimer.Q OR StepBExtTimer.Q OR StepBRetTimer.Q OR StepARetTimer.Q)` | Gộp timeout 5 s mỗi bước. |
| r13 | RESET Alarm | `(ResetPulse AND Idle AND Healthy AND a0 AND b0 AND NOT SensorFault AND NOT StartPB)` | Reset lỗi khi đã xác nhận gốc và nhả Start. |
| r14 | SET Alarm | `(Timeout OR SensorFault OR NOT PressureOK)` | Giữ Alarm, lỗi ưu tiên hơn Reset. |
| r15 | NORMAL Enabled | `(Healthy AND NOT Alarm)` | Cho phép chuyển bước khi khoẻ và không có lỗi (Reset giữ khi đang chạy không treo bước). |
| r16 | NORMAL Go1 | `(Idle AND Enabled AND (StartPulse AND a0 AND b0) AND NOT ResetPB)` | Chốt chuyển Idle → StepAExt. Reset đang nhấn thì không khởi động. |
| r17 | NORMAL Go2 | `(StepAExt AND Enabled AND a1)` | Chốt chuyển StepAExt → StepBExt. |
| r18 | NORMAL Go3 | `(StepBExt AND Enabled AND b1)` | Chốt chuyển StepBExt → StepBRet. |
| r19 | NORMAL Go4 | `(StepBRet AND Enabled AND b0)` | Chốt chuyển StepBRet → StepARet. |
| r20 | NORMAL Go5 | `(StepARet AND Enabled AND (a0 AND b0 AND CycleMode))` | Chốt chuyển StepARet → StepAExt. |
| r21 | NORMAL Go6 | `(StepARet AND Enabled AND (a0 AND b0 AND NOT CycleMode))` | Chốt chuyển StepARet → Idle. |
| r22 | SET StepAExt | `Go1` | SET bước sau StepAExt. |
| r23 | RESET Idle | `Go1` | RST bước trước Idle. |
| r24 | SET StepBExt | `Go2` | SET bước sau StepBExt. |
| r25 | RESET StepAExt | `Go2` | RST bước trước StepAExt. |
| r26 | SET StepBRet | `Go3` | SET bước sau StepBRet. |
| r27 | RESET StepBExt | `Go3` | RST bước trước StepBExt. |
| r28 | SET StepARet | `Go4` | SET bước sau StepARet. |
| r29 | RESET StepBRet | `Go4` | RST bước trước StepBRet. |
| r30 | SET StepAExt | `Go5` | SET bước sau StepAExt. |
| r31 | RESET StepARet | `Go5` | RST bước trước StepARet. |
| r32 | SET Idle | `Go6` | SET bước sau Idle. |
| r33 | RESET StepARet | `Go6` | RST bước trước StepARet. |
| r34 | NORMAL Abort | `(NOT Healthy OR Alarm)` | Dừng/lỗi ưu tiên sau mọi chuyển bước. |
| r35 | SET Idle | `Abort` | Trở về Idle khi Abort. |
| r36 | RESET StepAExt | `Abort` | Huỷ bước StepAExt khi Abort. |
| r37 | RESET StepBExt | `Abort` | Huỷ bước StepBExt khi Abort. |
| r38 | RESET StepBRet | `Abort` | Huỷ bước StepBRet khi Abort. |
| r39 | RESET StepARet | `Abort` | Huỷ bước StepARet khi Abort. |
| r40 | NORMAL A_Ext | `(Healthy AND NOT Alarm AND StepAExt AND NOT A_Ret)` | Lệnh A_Ext với NC khoá chéo A_Ret. |
| r41 | NORMAL A_Ret | `(Healthy AND NOT Alarm AND StepARet AND NOT A_Ext)` | Lệnh A_Ret với NC khoá chéo A_Ext. |
| r42 | NORMAL B_Ext | `(Healthy AND NOT Alarm AND StepBExt AND NOT B_Ret)` | Lệnh B_Ext với NC khoá chéo B_Ret. |
| r43 | NORMAL B_Ret | `(Healthy AND NOT Alarm AND StepBRet AND NOT B_Ext)` | Lệnh B_Ret với NC khoá chéo B_Ext. |
| r44 | NORMAL Initialized | `(Initialized OR NOT Initialized)` | Đánh dấu đã qua scan khởi tạo. |

## Đấu nối, an toàn và giới hạn

- Thiết kế ứng dụng nội bộ cho học tập và sa bàn; software_checked, chưa IDE/PLC thật.
- StopOK và tín hiệu bảo vệ OK TRUE khi khoẻ. Stop ngắt mọi lệnh và về Idle trong scan hiện tại.
- Cold start không lưu; scan đầu không nhận Start. Phải nhả rồi nhấn Start nếu giữ nút khi cấp nguồn.
- Cạnh Start/Reset dựng bằng bit nhớ scan trước. Reset chỉ ở Idle, Start nhả và cảm biến gốc hợp lệ.
- Chốt tất cả điều kiện chuyển trước khi SET/RST: tối đa một chuyển bình thường mỗi scan. One-hot được kiểm ở cuối scan, không phải giữa hai rung SET/RST.
- Timer được gọi trước chuyển bước: bắt đầu ở scan sau khi vào bước. Quan sát TRUE đầu là t=0, timeout thắng cảm biến nếu cùng scan Q.
- E-Stop là mạch an toàn cứng độc lập. Khoá chéo cứng và xác minh trạng thái cơ khí bắt buộc khi tích hợp tải thực.
- Van hai cuộn phải có trạng thái trung tính phù hợp khi cả hai OFF. Van 5/2 bistable có thể tiếp tục chuyển động khi mất điện cuộn; OFF không chứng minh dừng hoặc về gốc.
- Stop chọn dừng ngay, không hoàn tất chu trình và không tự thu xi lanh. Đưa về a0/b0 bằng quy trình phục hồi riêng rồi Start mới; không dùng mẫu này làm chức năng homing an toàn.
- CycleMode chỉ được xét ở cuối A−, không khởi động từ Idle. Cảm biến đích dạng mức; không phát hiện mọi lỗi stuck-ON đơn lẻ.
- Khoá chéo đọc output scan trước có thể tạo một scan OFF trước đảo chiều, không bảo đảm thời gian nhả van cơ khí.
- Khoá chéo phần mềm dùng tiếp điểm NC cuộn đối diện. Cần khoá chéo cứng độc lập cho các cuộn đối nghịch; một scan OFF không phải thời gian an toàn được xác nhận.
- Khi Stop và Start đồng thời, Stop thắng. Sau Stop phải nhả/nhấn Start; sau Alarm cần cạnh Reset hợp lệ rồi cạnh Start mới. Reset cùng Start không xoá lỗi. Reset đang giữ không tự xác nhận lỗi mới.
- Profile không có cạnh độc lập, so sánh, số học, MOV hoặc STL. Timer preset cố định; scan mô hình 100 ms. Giới hạn không lưu cũng áp dụng Alarm và bộ đếm.
- One-hot chỉ được bảo đảm trong mô hình một task với trạng thái khởi tạo đúng; không chống lỗi RAM, force bit từ HMI hoặc nhiều task cùng ghi.

## Ánh xạ sang SFC/STL thật

| Nền tảng | Cách ánh xạ đề xuất |
|---|---|
| FX3U STL/RET | Idle → S0 (initial S0–S9); bước làm việc → S20 trở lên; SET bước sau, STL mỗi bước, RET kết thúc. Khởi tạo riêng khi vào RUN; đối chiếu 42ccf0ec3a21 tr.762, 764. Không sao chép cơ chế tự reset STL sang các bit M của mẫu. |
| FX5 SFC | Tạo step/action và transition tương ứng bảng; tách liên động và Alarm ngoài chuỗi. FX5 có SFC theo 51d7829ad405 tr.7; kiểm hành vi chuyển và khởi tạo trong GX Works3 đích. |
| S7-1500 GRAPH | Đổi từng bước thành GRAPH step, mỗi Go thành transition; tạo giám sát/interlock, giữ xử lý Stop và Alarm có ưu tiên. fed04eaddbee tr.11 xác nhận GRAPH trên S7-1500, không phải S7-1200. |
| CODESYS SFC | Đề xuất tạo Initial step Idle, action không lưu cho lệnh tải, transition theo bảng và nhánh phục hồi riêng. IEC 63b123cc9026 tr.4 xác nhận mô hình SFC trong program/FB; đây không phải nguồn xác nhận cú pháp/qualifier cụ thể của CODESYS. Cần kiểm help và runtime phiên bản dự án. |

Nên dùng SFC gốc khi chuỗi dài, cần nhánh lựa chọn/song song, chẩn đoán bước online hoặc bảo trì trực quan. Chuyển đổi cần kiểm lại thứ tự scan, action qualifier, reset timer và ưu tiên phục hồi; không coi SET/RST M tương đương hoàn toàn với runtime SFC. Các file xuất ở đây vẫn là ST/LD/mnemonic tuyến tính, chưa phải project SFC của hãng.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn; `testcases.json` là oracle kiểm thử. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được sinh bằng exporter, không sửa tay. Siemens là hướng dẫn network, không phải TIA XML import.

`python tools/ladder_ir.py export 30_templates/G03_sequence/pneumatic_sequence/program.ladder.json --out 30_templates/G03_sequence/pneumatic_sequence`

## Kiểm thử

18 case, 410 scan mỗi mô hình, 17 invariant mỗi scan. ST và IL so mọi BOOL/Q. One-hot gồm ít nhất một bước và không có bất kỳ cặp bước cùng TRUE.

- Chu trình đơn A+ B+ B− A−, hai cuộn B không cùng bật khi đảo
- Liên tục hai vòng rồi bỏ CycleMode ở cuối chu trình
- Stop ở bước StepAExt và giữ Start qua phục hồi
- Timeout 5 s StepAExt ngay biên 4.9/5.0 s
- Stop ở bước StepBExt và giữ Start qua phục hồi
- Timeout 5 s StepBExt ngay biên 4.9/5.0 s
- Stop ở bước StepBRet và giữ Start qua phục hồi
- Timeout 5 s StepBRet ngay biên 4.9/5.0 s
- Stop ở bước StepARet và giữ Start qua phục hồi
- Timeout 5 s StepARet ngay biên 4.9/5.0 s
- Cold start giữ Start không chạy, Stop thắng Start
- Start thiếu gốc bị chặn và CycleMode không tự khởi động
- Cảm biến mâu thuẫn a1 và Reset khi lỗi còn
- Cảm biến mâu thuẫn b1 và Reset khi lỗi còn
- Mất áp giữa B+; giữ Reset trước lỗi không tự xoá
- Giữ Reset khi đang chạy không treo chuỗi; Reset+Start ở Idle không khởi động (bổ sung S35 sau rà soát)
- Cảm biến đích đến đúng scan timeout: lỗi thắng
- Stop trùng cảm biến chuyển bước

`python tools/evaluate_templates.py --group G03_sequence --only pneumatic_sequence --no-report`

`powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\pneumatic_sequence -Expected 1 -ReportPath tracking\template_xml_validation_one.json`

XSD và kiểm thử đột biến được ghi trong `tracking/s35_review_sample.json`. Chưa nhập/biên dịch GX Works, CODESYS, TIA Portal hoặc chạy PLC thật. Bộ chấm chung chỉ so BOOL/Q; kiểm tra bổ sung CV và số đếm nằm trong script kiểm tra riêng của luồng D.

## Nguồn

Đã đọc văn bản có dấu trang trong `10_processed/text/<group>/<doc_id>.md`; mọi số dưới đây là trang PDF 1-based.
- `42ccf0ec3a21` tr.97: State relay S và lập trình bước STL/SFC.
- `42ccf0ec3a21` tr.100: Timer FX3U 100 ms và reset timer thường.
- `42ccf0ec3a21` tr.216–217: SET/RST và đếm cạnh lên, bão hoà của counter.
- `42ccf0ec3a21` tr.760–762: Chuyển bước, ánh xạ bước/điều kiện/tải, khởi tạo.
- `42ccf0ec3a21` tr.764: Initial state S0–S9, khởi tạo và RET cuối chuỗi.
- `51d7829ad405` tr.7: FX5 hỗ trợ SFC: chuỗi bước và điều kiện thực thi.
- `fed04eaddbee` tr.11: GRAPH có trên S7-1500; không có trên S7-1200.
- `63b123cc9026` tr.4: Mô hình IEC cho phép phần tử SFC trong program/FB; không phải manual CODESYS.

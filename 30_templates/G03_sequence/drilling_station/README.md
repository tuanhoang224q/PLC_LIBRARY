# Trạm khoan kẹp – khoan – dwell – nâng – nhả – đếm

`drilling_station` · GĐ 6.3 · S35 luồng D · `core_scan_v1` · `software_checked`

## Dùng cho

Có chi tiết và Start tại vị trí đỉnh, kẹp đang nhả: kẹp → khoan xuống → dwell 1 s → nâng → tắt motor/nhả kẹp → đếm sản phẩm → Done. Lấy chi tiết ra mới về Idle.

Mẫu học tập, sa bàn và điểm khởi đầu cho kỹ sư. Logic ứng dụng, xử lý Stop và phục hồi là thiết kế nội bộ; nguồn chỉ xác nhận lệnh và phương pháp lập trình.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U ví dụ | Ý nghĩa |
|---|---|---|---|---|
| StartPB | BOOL | Input | X000 | Nút Start, dùng cạnh lên sau scan khởi tạo |
| ResetPB | BOOL | Input | X001 | Xác nhận lỗi bằng cạnh lên; không chạy máy |
| StopOK | BOOL | Input | X002 | TRUE khi mạch dừng khoẻ |
| OverloadOK | BOOL | Input | X003 | TRUE khi bảo vệ motor khoẻ |
| PartPresent | BOOL | Input | X004 | TRUE khi có chi tiết |
| ClampedSensor | BOOL | Input | X005 | Phản hồi kẹp đạt |
| DepthReached | BOOL | Input | X006 | Đã đạt chiều sâu |
| TopPosition | BOOL | Input | X007 | Mũi khoan ở đỉnh |
| CountResetPB | BOOL | Input | X010 | Reset bộ đếm riêng, chỉ Idle/Done và Start nhả |
| Clamp | BOOL | Output | Y000 | Lệnh giữ kẹp; không thay phản hồi ClampedSensor |
| DrillMotor | BOOL | Output | Y001 | Lệnh motor trục khoan |
| DrillDown | BOOL | Output | Y002 | Lệnh hạ tiến dao |
| DrillUp | BOOL | Output | Y003 | Lệnh nâng |
| Alarm | BOOL | Output | Y004 | Lỗi tự giữ, reset có điều kiện |
| Done | BOOL | Output | Y005 | Hoàn tất một sản phẩm, giữ đến lấy chi tiết |
| BatchFull | BOOL | Output | Y006 | ProductCount.Q, đạt lô thử 3 sản phẩm |
| Idle | BOOL | Nội bộ | M0 | Bước khởi tạo/chờ Start; không đồng nghĩa cơ khí đã ở gốc |
| StepClamp | BOOL | Nội bộ | M1 | Bit bước one-hot |
| StepDown | BOOL | Nội bộ | M2 | Bit bước one-hot |
| StepDwell | BOOL | Nội bộ | M3 | Bit bước one-hot |
| StepUp | BOOL | Nội bộ | M4 | Bit bước one-hot |
| StepRelease | BOOL | Nội bộ | M5 | Bit bước one-hot |
| StepDone | BOOL | Nội bộ | M6 | Bit bước one-hot |
| StepRecover | BOOL | Nội bộ | M7 | Bit bước one-hot |
| StartPulse | BOOL | Nội bộ | M8 | Xem rung ghi biến bên dưới |
| StartPrev | BOOL | Nội bộ | M9 | Xem rung ghi biến bên dưới |
| ResetPulse | BOOL | Nội bộ | M10 | Xem rung ghi biến bên dưới |
| ResetPrev | BOOL | Nội bộ | M11 | Xem rung ghi biến bên dưới |
| Healthy | BOOL | Nội bộ | M12 | Xem rung ghi biến bên dưới |
| StepClampTimer | TON | FB | T0 | 8000 ms |
| StepDownTimer | TON | FB | T1 | 8000 ms |
| StepUpTimer | TON | FB | T2 | 8000 ms |
| StepReleaseTimer | TON | FB | T3 | 8000 ms |
| StepRecoverTimer | TON | FB | T4 | 8000 ms |
| DwellTimer | TON | FB | T5 | 1000 ms |
| Timeout | BOOL | Nội bộ | M13 | Xem rung ghi biến bên dưới |
| LostClamp | BOOL | Nội bộ | M14 | Xem rung ghi biến bên dưới |
| SensorFault | BOOL | Nội bộ | M15 | Xem rung ghi biến bên dưới |
| EnterRecovery | BOOL | Nội bộ | M16 | Xem rung ghi biến bên dưới |
| Enabled | BOOL | Nội bộ | M17 | Xem rung ghi biến bên dưới |
| Go1 | BOOL | Nội bộ | M18 | Xem rung ghi biến bên dưới |
| Go2 | BOOL | Nội bộ | M19 | Xem rung ghi biến bên dưới |
| Go3 | BOOL | Nội bộ | M20 | Xem rung ghi biến bên dưới |
| Go4 | BOOL | Nội bộ | M21 | Xem rung ghi biến bên dưới |
| Go5 | BOOL | Nội bộ | M22 | Xem rung ghi biến bên dưới |
| Go6 | BOOL | Nội bộ | M23 | Xem rung ghi biến bên dưới |
| Go7 | BOOL | Nội bộ | M24 | Xem rung ghi biến bên dưới |
| Go8 | BOOL | Nội bộ | M25 | Xem rung ghi biến bên dưới |
| CountPulse | BOOL | Nội bộ | M26 | Xem rung ghi biến bên dưới |
| ProductCount | CTU | FB | C0 | CTU K3, bão hoà; không khoá chu trình |
| Abort | BOOL | Nội bộ | M27 | Xem rung ghi biến bên dưới |
| Initialized | BOOL | Nội bộ | M28 | Xem rung ghi biến bên dưới |

X/Y là bát phân; M/T/C là thập phân. Địa chỉ chỉ là ví dụ, hai mẫu dùng độc lập, không ghép nguyên xi vì trùng địa chỉ. Tất cả biến không lưu.

## Bước và chuyển tiếp

Mọi chuyển thường cần Enabled = Healthy AND NOT Alarm. Reset chỉ chặn khởi động (Go1); giữ Reset khi đang chạy không treo bước. Chốt Go trước khi đổi bước; đầu ra tính sau toàn bộ chuyển/huỷ bước.

| Bước | Điều kiện chuyển bổ sung | Bước sau |
|---|---|---|
| Idle | `(StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached)` | StepClamp |
| StepClamp | `(ClampedSensor AND PartPresent)` | StepDown |
| StepDown | `DepthReached` | StepDwell |
| StepDwell | `DwellTimer.Q` | StepUp |
| StepUp | `TopPosition` | StepRelease |
| StepRelease | `NOT ClampedSensor` | StepDone |
| StepDone | `NOT PartPresent` | Idle |
| StepDown / StepDwell / StepUp | Mất ClampedSensor; còn PartPresent, Healthy, chưa lỗi/timeout/mâu thuẫn cảm biến | StepRecover, SET Alarm |
| StepRecover | Healthy AND TopPosition; không cần Enabled, không phụ thuộc Alarm/ResetPB; Abort vẫn ưu tiên (mất chi tiết, quá tải, Stop, cảm biến mâu thuẫn, timeout) | Idle, Alarm vẫn giữ |
| Mọi bước | Stop/bảo vệ không khoẻ hoặc lỗi ngắt chuỗi (xem Abort) | Idle |

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Mô tả |
|---|---|---|---|
| r1 | SET Idle | `NOT Initialized` | Khởi tạo bước Idle ở cold start. |
| r2 | NORMAL StartPulse | `(StartPB AND NOT StartPrev AND Initialized)` | Chốt cạnh lên Start bằng bit nhớ scan trước. |
| r3 | NORMAL StartPrev | `StartPB` | Cập nhật bộ nhớ Start sau khi lấy cạnh. |
| r4 | NORMAL ResetPulse | `(ResetPB AND NOT ResetPrev AND Initialized)` | Chốt cạnh lên Reset bằng bit nhớ scan trước. |
| r5 | NORMAL ResetPrev | `ResetPB` | Cập nhật bộ nhớ Reset sau khi lấy cạnh. |
| r6 | NORMAL Healthy | `(StopOK AND OverloadOK)` | Cho phép khi dừng và bảo vệ đều khoẻ. |
| r7 | TON StepClampTimer 8000 ms | `(StepClamp AND Healthy)` | TON StepClampTimer giám sát StepClamp; gọi mỗi scan, kể cả FALSE. |
| r8 | TON StepDownTimer 8000 ms | `(StepDown AND Healthy)` | TON StepDownTimer giám sát StepDown; gọi mỗi scan, kể cả FALSE. |
| r9 | TON StepUpTimer 8000 ms | `(StepUp AND Healthy)` | TON StepUpTimer giám sát StepUp; gọi mỗi scan, kể cả FALSE. |
| r10 | TON StepReleaseTimer 8000 ms | `(StepRelease AND Healthy)` | TON StepReleaseTimer giám sát StepRelease; gọi mỗi scan, kể cả FALSE. |
| r11 | TON StepRecoverTimer 8000 ms | `(StepRecover AND Healthy)` | TON StepRecoverTimer giám sát StepRecover; gọi mỗi scan, kể cả FALSE. |
| r12 | TON DwellTimer 1000 ms | `(StepDwell AND Healthy)` | TON DwellTimer giám sát StepDwell; gọi mỗi scan, kể cả FALSE. |
| r13 | NORMAL Timeout | `(StepClampTimer.Q OR StepDownTimer.Q OR StepUpTimer.Q OR StepReleaseTimer.Q OR StepRecoverTimer.Q)` | Gộp timeout 8 s của các bước chờ cảm biến. |
| r14 | NORMAL LostClamp | `((StepDown OR StepDwell OR StepUp) AND NOT ClampedSensor)` | Phát hiện mất kẹp trong pha khoan/nâng. |
| r15 | NORMAL SensorFault | `(TopPosition AND DepthReached)` | Đỉnh và đáy cùng TRUE là lỗi cảm biến. |
| r16 | NORMAL EnterRecovery | `(LostClamp AND Healthy AND PartPresent AND NOT Alarm AND NOT Timeout AND NOT SensorFault)` | Chốt nhánh nâng phục hồi trước khi SET Alarm. |
| r17 | RESET Alarm | `(ResetPulse AND Idle AND Healthy AND TopPosition AND NOT ClampedSensor AND NOT DepthReached AND NOT StartPB)` | Reset lỗi khi ở đỉnh, kẹp nhả, Start nhả. |
| r18 | SET Alarm | `(Timeout OR LostClamp OR SensorFault OR NOT OverloadOK OR ((StepClamp OR StepDown OR StepDwell OR StepUp OR StepRecover) AND NOT PartPresent))` | Giữ lỗi; mất chi tiết/quá tải dừng ngay, mất kẹp có nhánh phục hồi. |
| r19 | NORMAL Enabled | `(Healthy AND NOT Alarm)` | Cho phép chuyển bước khi khoẻ và không có lỗi (Reset giữ khi đang chạy không treo bước). |
| r20 | NORMAL Go1 | `(Idle AND Enabled AND (StartPulse AND PartPresent AND TopPosition AND NOT ClampedSensor AND NOT DepthReached) AND NOT ResetPB)` | Chốt chuyển Idle → StepClamp. Reset đang nhấn thì không khởi động. |
| r21 | NORMAL Go2 | `(StepClamp AND Enabled AND (ClampedSensor AND PartPresent))` | Chốt chuyển StepClamp → StepDown. |
| r22 | NORMAL Go3 | `(StepDown AND Enabled AND DepthReached)` | Chốt chuyển StepDown → StepDwell. |
| r23 | NORMAL Go4 | `(StepDwell AND Enabled AND DwellTimer.Q)` | Chốt chuyển StepDwell → StepUp. |
| r24 | NORMAL Go5 | `(StepUp AND Enabled AND TopPosition)` | Chốt chuyển StepUp → StepRelease. |
| r25 | NORMAL Go6 | `(StepRelease AND Enabled AND NOT ClampedSensor)` | Chốt chuyển StepRelease → StepDone. |
| r26 | NORMAL Go7 | `(StepDone AND Enabled AND NOT PartPresent)` | Chốt chuyển StepDone → Idle. |
| r27 | NORMAL Go8 | `(StepRecover AND Healthy AND TopPosition)` | Chốt chuyển StepRecover → Idle. |
| r28 | NORMAL CountPulse | `Go6` | Chỉ đếm tại chuyển nhả kẹp thành công sang Done. |
| r29 | CTU ProductCount PV=3 | `CU=CountPulse; RESET=(CountResetPB AND (Idle OR StepDone) AND NOT StartPB)` | CTU lô thử 3 sản phẩm, reset riêng chỉ khi Idle/Done và Start nhả. |
| r30 | SET StepClamp | `Go1` | SET bước sau StepClamp. |
| r31 | RESET Idle | `Go1` | RST bước trước Idle. |
| r32 | SET StepDown | `Go2` | SET bước sau StepDown. |
| r33 | RESET StepClamp | `Go2` | RST bước trước StepClamp. |
| r34 | SET StepDwell | `Go3` | SET bước sau StepDwell. |
| r35 | RESET StepDown | `Go3` | RST bước trước StepDown. |
| r36 | SET StepUp | `Go4` | SET bước sau StepUp. |
| r37 | RESET StepDwell | `Go4` | RST bước trước StepDwell. |
| r38 | SET StepRelease | `Go5` | SET bước sau StepRelease. |
| r39 | RESET StepUp | `Go5` | RST bước trước StepUp. |
| r40 | SET StepDone | `Go6` | SET bước sau StepDone. |
| r41 | RESET StepRelease | `Go6` | RST bước trước StepRelease. |
| r42 | SET Idle | `Go7` | SET bước sau Idle. |
| r43 | RESET StepDone | `Go7` | RST bước trước StepDone. |
| r44 | SET Idle | `Go8` | SET bước sau Idle. |
| r45 | RESET StepRecover | `Go8` | RST bước trước StepRecover. |
| r46 | SET StepRecover | `EnterRecovery` | SET bước nâng phục hồi khi mất kẹp. |
| r47 | RESET Idle | `EnterRecovery` | Huỷ Idle khi vào phục hồi. |
| r48 | RESET StepClamp | `EnterRecovery` | Huỷ StepClamp khi vào phục hồi. |
| r49 | RESET StepDown | `EnterRecovery` | Huỷ StepDown khi vào phục hồi. |
| r50 | RESET StepDwell | `EnterRecovery` | Huỷ StepDwell khi vào phục hồi. |
| r51 | RESET StepUp | `EnterRecovery` | Huỷ StepUp khi vào phục hồi. |
| r52 | RESET StepRelease | `EnterRecovery` | Huỷ StepRelease khi vào phục hồi. |
| r53 | RESET StepDone | `EnterRecovery` | Huỷ StepDone khi vào phục hồi. |
| r54 | NORMAL Abort | `(NOT Healthy OR Timeout OR SensorFault OR (Alarm AND NOT EnterRecovery AND NOT StepRecover) OR (StepRecover AND NOT PartPresent))` | Dừng/lỗi ưu tiên sau mọi chuyển bước; mất chi tiết khi đang nâng phục hồi cũng huỷ. |
| r55 | SET Idle | `Abort` | Trở về Idle khi Abort. |
| r56 | RESET StepClamp | `Abort` | Huỷ bước StepClamp khi Abort. |
| r57 | RESET StepDown | `Abort` | Huỷ bước StepDown khi Abort. |
| r58 | RESET StepDwell | `Abort` | Huỷ bước StepDwell khi Abort. |
| r59 | RESET StepUp | `Abort` | Huỷ bước StepUp khi Abort. |
| r60 | RESET StepRelease | `Abort` | Huỷ bước StepRelease khi Abort. |
| r61 | RESET StepDone | `Abort` | Huỷ bước StepDone khi Abort. |
| r62 | RESET StepRecover | `Abort` | Huỷ bước StepRecover khi Abort. |
| r63 | NORMAL Clamp | `(Healthy AND NOT Alarm AND (StepClamp OR StepDown OR StepDwell OR StepUp))` | Giữ kẹp trong chu trình khoan bình thường. |
| r64 | NORMAL DrillMotor | `(Healthy AND NOT Alarm AND ClampedSensor AND (StepDown OR StepDwell OR StepUp))` | Motor chạy trong khoan/dwell/nâng thường; mất kẹp tắt ngay. |
| r65 | NORMAL DrillDown | `(Healthy AND NOT Alarm AND StepDown AND Clamp AND ClampedSensor AND DrillMotor AND NOT DrillUp)` | Hạ mũi chỉ khi kẹp xác nhận, motor ON và khoá chéo Up. |
| r66 | NORMAL DrillUp | `(Healthy AND ((StepUp AND NOT Alarm) OR (StepRecover AND NOT TopPosition)) AND NOT DrillDown)` | Nâng thường hoặc phục hồi, khoá chéo Down; có thể chờ một scan đảo chiều. |
| r67 | NORMAL Done | `StepDone` | Báo Done giữ đến khi lấy chi tiết ra. |
| r68 | NORMAL BatchFull | `ProductCount.Q` | Báo đạt 3 sản phẩm; không khoá chạy, CV bão hoà 3. |
| r69 | NORMAL Initialized | `(Initialized OR NOT Initialized)` | Đánh dấu đã qua scan khởi tạo. |

## Đấu nối, an toàn và giới hạn

- Thiết kế ứng dụng nội bộ cho học tập và sa bàn; software_checked, chưa IDE/PLC thật.
- StopOK và tín hiệu bảo vệ OK TRUE khi khoẻ. Stop ngắt mọi lệnh và về Idle trong scan hiện tại.
- Cold start không lưu; scan đầu không nhận Start. Phải nhả rồi nhấn Start nếu giữ nút khi cấp nguồn.
- Cạnh Start/Reset dựng bằng bit nhớ scan trước. Reset chỉ ở Idle, Start nhả và cảm biến gốc hợp lệ.
- Chốt tất cả điều kiện chuyển trước khi SET/RST: tối đa một chuyển bình thường mỗi scan. One-hot được kiểm ở cuối scan, không phải giữa hai rung SET/RST.
- Timer được gọi trước chuyển bước: bắt đầu ở scan sau khi vào bước. Quan sát TRUE đầu là t=0, timeout thắng cảm biến nếu cùng scan Q.
- E-Stop là mạch an toàn cứng độc lập. Khoá chéo cứng và xác minh trạng thái cơ khí bắt buộc khi tích hợp tải thực.
- Dwell 1 s là dừng tiến dao (Down/Up OFF), motor vẫn quay và kẹp giữ. Nâng thường giữ motor đến TopPosition, rồi tắt motor/nhả kẹp.
- Mất kẹp trong Down/Dwell/Up: Alarm giữ ngay, motor tắt ngay, huỷ chu trình và nâng phục hồi tối đa 8 s nếu StopOK/OverloadOK khoẻ. Đây là thiết kế nội bộ, cần duyệt nguy cơ nâng khi chi tiết không còn kẹp.
- Stop, quá tải, mất chi tiết (kể cả trong lúc nâng phục hồi), cảm biến mâu thuẫn hoặc timeout ngắt mọi lệnh về Idle; không tự nâng sau Stop. Khôi phục vị trí bằng quy trình riêng trước Reset/Start.
- Clamp OFF là nhả kẹp trong mô hình. Cần cơ cấu giữ tải và liên động cứng phù hợp khi mất điện; mẫu không chứng minh giữ chi tiết an toàn.
- CTU ProductCount PV=3 cố định để minh hoạ lô, bão hoà tại 3; BatchFull không ngăn chu trình mới. CountResetPB độc lập Reset lỗi. Không đọc CV trong Ladder-IR.
- Done chờ PartPresent FALSE mới về Idle. Không đếm chu trình bị lỗi. Không lọc dội hoặc kiểm chứng mọi cảm biến stuck-ON.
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

`python tools/ladder_ir.py export 30_templates/G03_sequence/drilling_station/program.ladder.json --out 30_templates/G03_sequence/drilling_station`

## Kiểm thử

26 case, 877 scan mỗi mô hình, 37 invariant mỗi scan. ST và IL so mọi BOOL/Q. One-hot gồm ít nhất một bước và không có bất kỳ cặp bước cùng TRUE.

- Chu trình đầy đủ, dwell đúng 1 s, Done chỉ đếm một lần
- Stop ở StepClamp và không tự chạy lại
- Stop ở StepDown và không tự chạy lại
- Stop ở StepDwell và không tự chạy lại
- Stop ở StepUp và không tự chạy lại
- Stop ở StepRelease và không tự chạy lại
- Timeout 8 s tại StepClamp; Reset rồi Start mới
- Timeout 8 s tại StepDown; Reset rồi Start mới
- Timeout 8 s tại StepUp; Reset rồi Start mới
- Timeout 8 s tại StepRelease; Reset rồi Start mới
- Mất kẹp tại StepDown nâng phục hồi và giữ Alarm
- Mất kẹp tại StepDwell nâng phục hồi và giữ Alarm
- Mất kẹp tại StepUp nâng phục hồi và giữ Alarm
- Nâng phục hồi không tới đỉnh hết 8 s
- Stop ưu tiên cả nâng phục hồi
- Mất OverloadOK khi hạ mũi
- Mất PartPresent khi hạ mũi
- Mất chi tiết và kẹp cùng scan không nâng phục hồi
- Mất chi tiết khi đang nâng phục hồi: huỷ về Idle, giữ Alarm, không tự nâng lại (bổ sung S35 sau rà soát)
- Giữ Reset khi đang chạy không treo dwell (bổ sung S35)
- Reset và Start cùng lúc ở Idle không khởi động (bổ sung S35)
- Cold start giữ Start, thiếu chi tiết và thiếu vị trí đỉnh
- Đỉnh và đáy cùng TRUE, reset không vượt lỗi
- Cảm biến kẹp đúng scan timeout vẫn báo lỗi
- Bốn sản phẩm: Q ở sản phẩm 3, bão hoà 3, reset giữa chạy bị chặn, reset Idle được
- Stop tại Done không tạo thêm sản phẩm

`python tools/evaluate_templates.py --group G03_sequence --only drilling_station --no-report`

`powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence\drilling_station -Expected 1 -ReportPath tracking\template_xml_validation_one.json`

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
- `42ccf0ec3a21` tr.106: Counter 16-bit, K1–K32767, bão hoà và RST.

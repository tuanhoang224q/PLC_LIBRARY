# axis_move_absolute_handshake - GĐ 6.7 - S40 luồng B - analog_v1 - software_checked

## Dùng cho

Đi tới một trong bốn vị trí tuyệt đối, mẫu học tập/sa bàn một trục servo hoặc stepper. Nguồn chuẩn là Ladder-IR tầng ứng dụng, lệnh motion do adapter triển khai riêng.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U minh họa |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `StopOK` | BOOL | input | `X001` |
| `Ack` | BOOL | input | `X002` |
| `AxPowered` | BOOL | input | `X003` |
| `AxHomed` | BOOL | input | `X004` |
| `AxStandstill` | BOOL | input | `X005` |
| `AxBusy` | BOOL | input | `X006` |
| `AxDone` | BOOL | input | `X007` |
| `AxError` | BOOL | input | `X010` |
| `AxAborted` | BOOL | input | `X011` |
| `LimitPosOK` | BOOL | input | `X012` |
| `LimitNegOK` | BOOL | input | `X013` |
| `MoveCmd` | BOOL | input | `X014` |
| `AxErrorId` | INT | input | `D0` |
| `AxActPos` | DINT | input | `D1` |
| `SoftMin` | DINT | input | `D3` |
| `SoftMax` | DINT | input | `D5` |
| `AxEnable` | BOOL | output | `Y000` |
| `AxResetExec` | BOOL | output | `Y001` |
| `AxHomeExec` | BOOL | output | `Y002` |
| `AxMoveAbsExec` | BOOL | output | `Y003` |
| `AxMoveRelExec` | BOOL | output | `Y004` |
| `AxVelExec` | BOOL | output | `Y005` |
| `AxStopExec` | BOOL | output | `Y006` |
| `AxHaltExec` | BOOL | output | `Y007` |
| `AxJogFwd` | BOOL | output | `Y010` |
| `AxJogRev` | BOOL | output | `Y011` |
| `AxTargetPos` | DINT | output | `D7` |
| `AxDistance` | DINT | output | `D9` |
| `AxVelocity` | DINT | output | `D11` |
| `Alarm` | BOOL | output | `Y012` |
| `RejectFault` | BOOL | output | `Y013` |
| `Active` | BOOL | internal | `M0` |
| `Gap` | BOOL | internal | `M1` |
| `PrevCmd` | BOOL | internal | `M2` |
| `StartEdge` | BOOL | internal | `M3` |
| `Permit` | BOOL | internal | `M4` |
| `Failed` | BOOL | internal | `M5` |
| `Finished` | BOOL | internal | `M6` |
| `Watchdog` | TON | instance | `T0` |
| `Idx` | INT | input | `D13` |
| `Preset1` | DINT | input | `D14` |
| `Preset2` | DINT | input | `D16` |
| `Preset3` | DINT | input | `D18` |
| `Preset4` | DINT | input | `D20` |
| `InPosition` | BOOL | output | `Y014` |
| `IdxValid` | BOOL | internal | `M7` |
| `RangeValid` | BOOL | internal | `M8` |
| `DirectionOK` | BOOL | internal | `M9` |
| `TravelOK` | BOOL | internal | `M10` |
| `MoveReady` | BOOL | internal | `M11` |
| `Selected` | DINT | internal | `D22` |
| `Candidate` | DINT | internal | `D24` |

BOOL input `X`, output `Y`, nội bộ `M`; timer `T` và INT/DINT `D`. DINT chiếm hai thanh ghi D liên tiếp. Mọi địa chỉ là ánh xạ minh họa cho sa bàn, không phải chân servo. Trục trả tọa độ DINT theo 0,01 mm. `AxVelocity` là 0,01 mm/s và mặc định ứng dụng cấp 1000 (10 mm/s) khi `Enable`. Ngưỡng thời gian giả định scan 100 ms.

## Giao diện trục trừu tượng và hợp đồng handshake

Adapter cập nhật `AxPowered`, `AxHomed`, `AxStandstill`, `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`, `AxActPos`, `LimitPosOK`, `LimitNegOK` trước mỗi scan. Mẫu phát `AxEnable` dạng mức và `AxMoveAbsExec` dạng Execute cho adapter. Các tín hiệu motion còn lại (`AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxMoveRelExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`, `AxJogFwd`, `AxJogRev`) có mặt trong giao diện và mặc định FALSE nếu không được dùng. `AxDistance`, `AxTargetPos`, `AxVelocity` là DINT.

`AxMoveAbsExec` giữ TRUE từ cạnh chấp nhận lệnh cho tới khi nhận `AxDone`, `AxError`, `AxAborted` hoặc hủy an toàn. Adapter phải giữ phản hồi Done/Error/Aborted TRUE khi Execute còn TRUE theo PLCopen `adac5d8d5f77` tr.19–25. Sau khi hạ Execute, chèn ít nhất một scan thấp trước cạnh mới. Adapter gộp phản hồi của lệnh hiện hành, không chia sẻ phản hồi còn tồn của lệnh khác. Lệnh đầu vào cần nhả FALSE trước khi tái yêu cầu. `AxEnable` phản ánh yêu cầu MC_Power.Enable nhưng khi dùng CODESYS SoftMotion phải ánh xạ thêm bRegulatorOn/bDriveStart (`S09_PLCOPEN_SOFTMOTION.md`).

## Logic theo rung

`MoveCmd` bắt cạnh lên, chọn `Preset1`..`Preset4` theo `Idx` 1..4. Chặn chỉ số sai, biên đảo, tọa độ ngoài [SoftMin, SoftMax], trục chưa homed và chiều bị chặn. Lệnh giữ `AxTargetPos` và kết thúc bằng Done/Aborted/Error hoặc TON 20 s. `InPosition` chốt khi Done. Các rung dùng `SET/RST` cho trạng thái Active, Gap và Alarm tự giữ; TON gọi mỗi scan và reset khi không Active. `StartEdge` chỉ được nhận sau khi đầu vào lệnh đã trở về FALSE. `Gap` loại trừ lần gọi liên tiếp trong scan kết thúc. Khi lỗi, Reset alarm chỉ qua `Ack` lúc trục đứng yên, không còn Active, đã nhả lệnh và AxError đã FALSE.

## An toàn, giả định và giới hạn

StopOK FALSE, Enable FALSE, AxError TRUE hoặc Alarm TRUE hạ mọi Execute chuyển động trong scan. Không tự chạy lại sau lỗi. Đầu vào giới hạn TRUE khi chưa chạm. Hành trình cứng, dừng khẩn cấp và STO là mạch phần cứng riêng. Chức năng này chỉ mô phỏng, chưa import/build IDE hoặc kiểm thử máy thật. Mẫu Home bảo thủ chặn thao tác khi một trong hai giới hạn không OK, adapter phải xác nhận phương pháp tìm gốc tương ứng. Mẫu Move bắt buộc AxHomed và kiểm tra hướng tới mục tiêu theo vị trí thực; giới hạn mềm trên cả tọa độ mục tiêu và giá trị hợp lệ của cặp biên.

## Ánh xạ sang hãng thật

Đọc `vendor_motion.md` trong thư mục này. PLCopen `adac5d8d5f77` tr.29–35; Mitsubishi FX3U `42ccf0ec3a21` tr.550,556,562; FX5 `31932c6bc71b` tr.1018–1020,1057; Siemens S7-1200 `2858fe1bb0a9` tr.536–537; Veichi VC `8d9225e42bea` tr.240,243; VC5 `55c9c3ae219d` tr.47,63. Cần tra hướng phát xung, cờ busy/done/error và hành trình theo CPU, module, drive đúng mã trước khi tích hợp. Inovance cần manual motion – chưa có trong kho.

## File và sinh lại

Sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py validate 30_templates/G07_motion/axis_move_absolute_handshake/program.ladder.json` và `python tools/ladder_ir.py export 30_templates/G07_motion/axis_move_absolute_handshake/program.ladder.json --out 30_templates/G07_motion/axis_move_absolute_handshake`. Bốn file sinh là `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`; `vendor_motion.md` viết tay.

## Kiểm thử

`python tools/evaluate_templates.py --group G07_motion --only axis_move_absolute_handshake --no-report` đối chiếu ST/IL scan 100 ms; `tools/evaluate_ladder_xml.ps1` kiểm XSD. Các trường hợp bình thường, ngắt Stop, lỗi, aborted, timeout, hành trình và phục hồi có trong `testcases.json`. Đánh giá chỉ ở mức `software_checked`.

Kết quả S40: Ladder-IR VALID, export thành công; 14 ca kiểm thử, 7 bất biến (kiểm tra chung hai mẫu đạt 62 check); PLCopen XML XSD PASS 1/1; 6/6 đột biến logic bị phát hiện. Ca chưa homed kiểm thêm `AxTargetPos = 0` để bảo đảm yêu cầu bị từ chối không chốt đích. Chưa thử import IDE hay phần cứng.

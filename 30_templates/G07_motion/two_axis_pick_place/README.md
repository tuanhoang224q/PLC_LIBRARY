# two_axis_pick_place - GĐ 6.7 - S40 luồng E - analog_v1 - software_checked

## Dùng cho

Sa bàn tay gắp X ngang và Z đứng, kẹp khí `GripCmd` nhận `GripClosed`/`GripOpen`. Trình tự một chu kỳ gồm ZSafe → XPick → ZPick → kẹp → ZSafe → XPlace → ZPlace → nhả → ZSafe → XHome. Mỗi bước chỉ chuyển sau xác nhận của adapter/cảm biến. Chương trình là tầng ứng dụng Ladder-IR `analog_v1` 1.1, không phát xung PTO và không gọi FB motion trực tiếp.

## Biến và ánh xạ FX3U

`program.ladder.json` chứa bảng `bindings.mitsubishi_fx3u` đầy đủ cho 123 biến. `X` là ảnh đầu vào, `Y` là ảnh đầu ra của adapter, `M` là cờ ứng dụng, `D` chứa INT 1 word và DINT 2 word liên tiếp, `T0`–`T9` là watchdog. Đây là ánh xạ mô phỏng, không phải chân vật lý của driver trục.

| Nhóm | Tín hiệu | Kiểu và đơn vị |
|---|---|---|
| Điều khiển | `Enable`, `StopOK`, `StartPB`, `ResetPB` | BOOL, input |
| Trạng thái trục | `AxXPowered`, `AxZPowered`, `AxXHomed`, `AxZHomed`, `AxXStandstill`, `AxZStandstill`, `AxXBusy`, `AxZBusy`, `AxXDone`, `AxZDone`, `AxXError`, `AxZError`, `AxXAborted`, `AxZAborted` | BOOL, input |
| Mã lỗi | `AxXErrorId`, `AxZErrorId` | INT, input, mã adapter |
| Vị trí | `AxXActPos`, `AxZActPos`, `XPick`, `XPlace`, `XHome`, `ZSafe`, `ZPick`, `ZPlace`, `SoftXMin/Max`, `SoftZMin/Max`, `ZTolerance` | DINT, 0,01 mm |
| Hành trình | `LimitXPosOK`, `LimitXNegOK`, `LimitZPosOK`, `LimitZNegOK` | BOOL, TRUE khi chưa chạm |
| Kẹp | `GripCmd` (output), `GripClosed`, `GripOpen` (input) | BOOL |
| Lệnh trục | `AxXEnable`, `AxZEnable`, `AxXMoveAbsExec`, `AxZMoveAbsExec`, `AxXStopExec`, `AxZStopExec` | BOOL output |
| Chân dự phòng | `AxX/ZResetExec`, `AxX/ZHomeExec`, `AxX/ZMoveRelExec`, `AxX/ZVelExec`, `AxX/ZHaltExec`, `AxX/ZJogFwd`, `AxX/ZJogRev` | BOOL output, mặc định FALSE trong mẫu |
| Tham số lệnh | `AxXTargetPos`, `AxZTargetPos`, `AxX/ZDistance`, `AxX/ZVelocity` | DINT output, 0,01 mm hoặc 0,01 mm/s; chỉ TargetPos có giá trị lệnh |
| Trình tự | `Idle`, `S1`–`S10`, `Go1`–`Go10`, `Gap`, `Transition`, `Alarm`, `CycleDone`, `Running` | BOOL; nội bộ trừ ba tín hiệu trạng thái output |

Không dùng raw analog. Các đầu vào số là ảnh tọa độ đã chuẩn hóa từ adapter. Địa chỉ FX3U được bộ sinh cấp theo thứ tự biến, không dùng D7000–D7999/M7000–M7679.

## Giao diện trục trừu tượng và hợp đồng handshake

Adapter cập nhật tất cả trạng thái **đầu scan**. `AxX/ZEnable` là mức cho phép tương ứng `MC_Power.Enable`. `AxX/ZMoveAbsExec` là mức TRUE từ lúc phát lệnh đến khi adapter trả `Done`, `Error` hoặc `Aborted`, sau đó hạ. FB motion thật chỉ bắt **cạnh lên Execute**. Khi Execute còn TRUE, adapter giữ `Done/Error/Aborted` TRUE sau khi kết thúc. Khi Execute về FALSE, adapter xóa terminal status và chỉ nhận cạnh lệnh mới sau ít nhất một scan thấp. `Gap` và `Transition` tạo scan không Execute giữa các bước, kể cả khi đổi trục. Adapter phải ghép trạng thái cho đúng lệnh đang hoạt động và gọi các FB mỗi scan.

Để đọc `Done` từng trục, adapter chỉ đưa `AxXDone`/`AxZDone` của FB MoveAbsolute đang được ứng dụng yêu cầu; không trộn `Done` của MC_Stop, MC_Home hoặc lệnh khác. Lệnh Stop có ưu tiên cao và được adapter quản lý theo state machine PLCopen. `AxX/ZStopExec` duy trì khi có lỗi/dừng và trục chưa Standstill; nếu trục vào ErrorStop và MC_Stop không thể thực thi, adapter bảo vệ và đưa lỗi về ứng dụng. `AxX/ZResetExec`/Home chưa dùng trong chu kỳ: cần homing qua trình tự riêng trước Start.

## Logic theo rung

Hai cờ cạnh `StartEdge` và `ResetEdge` yêu cầu nhả nút trước lần kế. `StartGo` chỉ chạy từ Idle, hai trục Powered, Homed, Standstill, Z trong vùng an toàn, kẹp mở và không Alarm. `Go1`–`Go10` chụp xác nhận trước khi SET bước sau và RST bước cũ. `Gap` lấy `Transition` scan trước, không cho Execute trong scan chuyển bước hoặc scan nghỉ sau đó. `T0`–`T9` giám sát từng bước, 10 s cho chuyển động và 3 s cho kẹp/nhả, quá hạn SET `Alarm`. Trục X chỉ nhận `MoveAbs` khi Z đứng yên và `AxZActPos <= ZSafeClamp + ZTolerance`. Z chỉ nhận lệnh khi X đứng yên. Đích được LIMIT vào soft limit trước khi xuất lệnh. Hướng đích so với vị trí thực quyết định khóa `LimitPosOK`/`LimitNegOK`.

`GripHeld` giữ kẹp sau khi vào S4 cho đến khi vào S8. Khi Stop/lỗi, bước được giữ và Alarm chốt. `ResetPB` chỉ xóa Alarm, trở về Idle khi cả hai đứng yên, Enable và StopOK TRUE, không còn AxError và StartPB nhả. Sau Reset phải nhả rồi bấm Start mới. `CycleDone` giữ đến Reset hoặc Start mới.

## An toàn, giả định và giới hạn

Stop/lỗi trục/CommandAborted/Disable hủy tất cả Execute chuyển động trong scan và chốt Alarm khi chu kỳ đang chạy. X không chạy khi Z ở ngoài vùng nâng an toàn. Không có lệnh absolute khi chưa homed. Hai Execute chuyển động không đồng thời TRUE. Chỉ reset lúc không có lệnh chuyển động và hai trục đứng yên. Chương trình **không tự resume** sau lỗi. `GripCmd` giữ trạng thái kẹp đang chốt khi chu kỳ bị ngắt, việc giữ tải khi mất điện khí cần giải pháp cơ khí độc lập.

Giả định trục Z tăng tọa độ khi đi xuống, `ZSafe` nhỏ hơn ZPick/ZPlace. Cấu hình SoftMin ≤ SoftMax, ZTolerance ≥0 và tổng `ZSafeClamp + ZTolerance` không tràn DINT. Recipe/soft limit và vị trí tham chiếu giữ nguyên trong chu kỳ. Tọa độ có thể vượt giới hạn mềm trước khi chặn lệnh khi adapter báo sai, do đó giới hạn phần cứng và phần mềm drive phải cấu hình độc lập. `StopOK` TRUE nghĩa là cho phép. Chỉ phục vụ sa bàn. E-Stop, STO và công tắc hành trình cứng là hệ thống phần cứng ngoài mẫu. Kiểm chứng chỉ trên mô hình ST/IL scan 100 ms, chưa build IDE hoặc chạy thiết bị.

## Ánh xạ sang hãng thật

Đọc [vendor_motion.md](vendor_motion.md). PLCopen `MC_Power`, `MC_MoveAbsolute`, `MC_Stop` theo `adac5d8d5f77` tr.19–25,29–35; Mitsubishi FX3U `DSZR/ZRN/DRVA` theo `42ccf0ec3a21` tr.550,556,562 và FX5 `31932c6bc71b` tr.1049,1057; Siemens S7-1200 technology object theo `2858fe1bb0a9` tr.533–537; Veichi VC theo `8d9225e42bea` tr.240–243 và VC5 theo `55c9c3ae219d` tr.43–63. Inovance cần manual motion/servo – chưa có trong kho.

## File và sinh lại

`program.ladder.json` là nguồn chính, `testcases.json` là bộ scan test, `vendor_motion.md` viết tay. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml` và `siemens_lad.md` được sinh duy nhất bằng

```powershell
python tools/ladder_ir.py export 30_templates/G07_motion/two_axis_pick_place/program.ladder.json --out 30_templates/G07_motion/two_axis_pick_place
```

## Kiểm thử

15 chuỗi kiểm tra gồm chu kỳ đầy đủ, Stop giữa lệnh Z/X, aborted, timeout, chưa homed, hành trình X/Z, soft limit, Disable, khóa vùng Z, Z/X chưa đứng yên và lỗi từng trục. 17 invariants kiểm tra liên động an toàn của lệnh MoveAbsolute và Enable, điều kiện bước, khoảng nghỉ chuyển bước và giới hạn vị trí. `ladder_ir.py validate` **VALID**, `evaluate_templates.py` **32/32 PASS**, PLCopen XML **XSD PASS (1/1)**. Automut vòng 2 bắt **23/26** đột biến bỏ tiếp điểm, còn **3 đột biến tương đương** được giải thích tại hồ sơ kiểm thử. Kết quả chỉ xác nhận mô hình software_checked, chưa import/build trong IDE hãng.

# Adapter trục xung – pulse_axis_scaling

Ứng dụng tính `TargetPulses`, `PulseHz`, `ActMm` và giữ `PulseExec` tới terminal. Bản địa hóa xung, counter, homing, limit và status thuộc adapter. Các đoạn sau là pseudo-ST/SCL minh họa ranh giới, phải kiểm manual đúng CPU/drive khi triển khai.

## PLCopen / CODESYS SoftMotion

| Tín hiệu ứng dụng | FB / chân | Nguồn |
|---|---|---|
| `AxEnable` | `MC_Power.Enable`; SoftMotion cần `bRegulatorOn`, `bDriveStart` | `adac5d8d5f77` tr.29; `S09_PLCOPEN_SOFTMOTION.md` |
| `PulseExec`, `TargetPulses`, `PulseHz` | `MC_MoveAbsolute.Execute`, `Position`, `Velocity` sau khi đổi sang đơn vị kỹ thuật | `adac5d8d5f77` tr.19–21,35 |
| `PulseDone`, `PulseBusy`, `PulseError`, `PulseAborted` | `Done`, `Busy`, `Error`, `CommandAborted` | `adac5d8d5f77` tr.20–21,35 |
| `AxHomed`, `AxStandstill`, `AxError` | trạng thái trục, `MC_Home`, `MC_ReadStatus`, `MC_ReadAxisError` | `adac5d8d5f77` tr.30,73–79 |

```st
(* Pseudo-ST: một lần gọi FB mỗi scan; chuyển pulse sang technical units. *)
MoveAbs(Axis:=AxisRef, Execute:=PulseExec,
        Position:=PulseToAxisUnit(TargetPulses),
        Velocity:=HzToAxisVelocity(PulseHz));
PulseDone := MoveAbs.Done;
PulseError := MoveAbs.Error;
PulseAborted := MoveAbs.CommandAborted;
```

PLCopen lấy tham số ở cạnh lên Execute, terminal được giữ khi Execute vẫn TRUE. SoftMotion SM3_Basic 4.17 dùng `AXIS_REF_SM3` và vị trí/vận tốc `LREAL`; cần đối chiếu declaration của phiên bản, chế độ task bus, `MC_Power` và `SMC_ERROR` với `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`. Mẫu này không phát xung khi đã ghép vào đối tượng trục nội suy vì PLCopen tự xử lý scale qua cấu hình trục.

## Mitsubishi FX3U/FX5

| Tín hiệu ứng dụng | Lệnh/operands bản địa | Nguồn |
|---|---|---|
| `PulseExec` | FX3U `DRVA S1 S2 D1 D2` (FNC159), S1 đích xung, S2 Hz, D1 ngõ xung, D2 chiều | `42ccf0ec3a21` tr.562–563 |
| `TargetPulses`, `PulseHz` | `DRVA.S1`, `DRVA.S2`; FX3U 32-bit địa chỉ ±999999 xung, Hz 10..100000 ngõ transistor hoặc 200000 qua adapter cao tốc | `42ccf0ec3a21` tr.562 |
| Đi tương đối / vận tốc | `DRVI` S1 xung tương đối, S2 Hz; `PLSV` S1 tần số có dấu | `42ccf0ec3a21` tr.558,560–561 |
| Homing | `ZRN` zero return hoặc `DSZR` khi cần dog search | `42ccf0ec3a21` tr.550,556 |
| FX5 | `DRVI(EN,s1,s2,d1,d2)`, `DRVA(EN,s1,s2,d1,d2)` | `31932c6bc71b` tr.1049,1057 |
| `PulseDone`, `PulseBusy`, `PulseError` | Adapter phải bắt trạng thái hoàn tất / đang phát / lỗi theo kênh và phiên bản CPU | Cần kiểm Positioning Control Edition và bảng cờ cho CPU cụ thể |

```st
(* Pseudo-ST FX5, bộ adapter chỉ cấp cạnh yêu cầu một lần. *)
IF PulseExec AND NOT PrevPulseExec THEN NativeRequest := TRUE; END_IF;
(* NativeRequest điều khiển DRVA(EN,s1,s2,d1,d2) theo channel đã cấu hình. *)
PulseDone := NativeCompletedLatched;
PrevPulseExec := PulseExec;
IF NOT PulseExec THEN NativeCompletedLatched := FALSE; END_IF;
```

`DRVA`/`DRVI` là lệnh phát xung bản địa với điều kiện năng lượng rung và cờ kết thúc riêng, cần adapter tạo terminal giữ mức tương đương PLCopen. Trang 562–563 không xác nhận tên cờ M8029/M8329 hoặc bit Busy của từng kênh, vì vậy **không gán số cờ**. Hình thức operand, dải tần số và chức năng ở trang đã mở; ngõ Y thực tế tùy loại CPU, bộ đệm và cấu hình pulse/dir. Không ghi sửa rung DRVA khi đang xuất xung (`42ccf0ec3a21` tr.563).

## Siemens S7-1200

| Tín hiệu | Technology object PTO / MC | Nguồn |
|---|---|---|
| `PulseExec` và target | `MC_MoveAbsolute.Execute`, `Position`, `Velocity`, `Axis` | `2858fe1bb0a9` tr.533,537 |
| `PulseDone`/`PulseBusy`/`PulseError`/`PulseAborted` | `Done`/`Busy`/`Error`/`CommandAborted` | `2858fe1bb0a9` tr.537 |
| Cấp trục / homing / hủy | `MC_Power`, `MC_Home`, `MC_Halt` và status technology object | `2858fe1bb0a9` tr.534–537 |

```scl
"MC_MoveAbsolute_DB"(Axis:=AxisTO, Execute:=PulseExec,
  Position:=AxisUnitsFromPulses(TargetPulses),
  Velocity:=AxisUnitsPerSecond(PulseHz), Direction:=0,
  Done=>PulseDone, Busy=>PulseBusy,
  CommandAborted=>PulseAborted, Error=>PulseError);
```

S7-1200 cấu hình positioning axis/PTO tại TIA Portal (`2858fe1bb0a9` tr.531–533). Lựa chọn Direction và đơn vị technology object phải được xác nhận tại phiên bản firmware. Manual tr.533 lưu ý khác biệt ENO giữa các phiên bản, nên adapter dùng Done/Error thay cho ENO làm terminal.

## Veichi

| Tín hiệu | VC basic / VC5 EtherCAT | Nguồn |
|---|---|---|
| `PulseExec`, `TargetPulses`, `PulseHz` | VC basic `DRVA S1 S2 D1 D2`; tương đối `DRVI` | `8d9225e42bea` tr.242–243 |
| Chạy vận tốc / homing | VC basic `PLSV S D1 D2`, `ZRN S1 S2 S3 D` | `8d9225e42bea` tr.240–241 |
| Trục VC5 | `MC_MoveAbsolute`/`MC_Home`/`MC_Power` theo axis EtherCAT | `55c9c3ae219d` tr.43–48,63 (cần kiểm chân khi tích hợp) |
| Done/Busy/Error | Adapter lấy phản hồi channel/drive, chuẩn hóa terminal giữ mức | Cần manual model và trạng thái chính xác |

```st
(* VC basic pseudo-LAD: rung có điều kiện NativePulseRequest. *)
IF PulseExec AND NOT LastPulseExec THEN NativePulseRequest := TRUE; END_IF;
(* DRVA(TargetPulses, PulseHz, PulseChannel, DirectionChannel) *)
IF NativeComplete THEN PulseDoneHeld := TRUE; END_IF;
IF NOT PulseExec THEN PulseDoneHeld := FALSE; END_IF;
LastPulseExec := PulseExec;
```

VC basic mô tả S1 địa chỉ xung tuyệt đối, S2 tần số Hz, D1 xung, D2 chiều (`8d9225e42bea` tr.243). Việc đọc cờ hoàn tất, giới hạn tần số và cách mở rộng động học phải theo manual đúng VC model; chưa gán địa chỉ đặc biệt.

## Inovance

| Tín hiệu | Ánh xạ |
|---|---|
| `PulseExec`, `TargetPulses`, `PulseHz`, `PulseDone`, `PulseBusy`, `PulseError` | Cần manual motion/servo Inovance – chưa có trong kho |
| Homing / feedback / stop | Cần manual – chưa có trong kho |

```st
(* Pseudo-ST: triển khai sau khi xác nhận API motion. *)
IF PulseExec AND AdapterReady THEN QueueVerifiedMotionCommand := TRUE; END_IF;
```

Adapter phải chốt terminal cho đến khi `PulseExec=FALSE`, chỉ nhận một lệnh trên một cạnh Execute, phản hồi lỗi không kích hoạt tự chạy lại. Mọi tham số pulse channel, đơn vị và cờ phần cứng cần người tích hợp đối chiếu manual.

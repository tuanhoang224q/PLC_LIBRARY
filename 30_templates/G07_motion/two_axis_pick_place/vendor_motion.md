# Ánh xạ trục X/Z cho two_axis_pick_place

Mỗi hàng áp dụng riêng cho X và Z. Adapter độc lập gọi FB/hàm motion thật rồi chuẩn hóa về `AxX*`/`AxZ*`. Tọa độ ứng dụng là DINT 0,01 mm; chuyển sang đơn vị hệ trục theo cấu hình kỹ thuật của từng PLC/drive. Lệnh Execute là mức giữ theo terminal handshake ở README, còn lệnh phát xung native phải được adapter bắt cạnh và quản lý busy/done riêng.

## PLCopen / CODESYS SoftMotion

| Giao diện trừu tượng | FB/đầu nối dự kiến | Nguồn |
|---|---|---|
| `Ax*Enable` → `Ax*Powered` | `MC_Power.Enable` → `Status` | `adac5d8d5f77` tr.29 |
| `Ax*MoveAbsExec`, `Ax*TargetPos` | `MC_MoveAbsolute.Execute`, `Position` | `adac5d8d5f77` tr.35 |
| `Ax*StopExec` | `MC_Stop.Execute` | `adac5d8d5f77` tr.31 |
| `Ax*ResetExec`, `Ax*HomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `adac5d8d5f77` tr.80,30 |
| `Ax*Done`, `Ax*Busy`, `Ax*Error`, `Ax*Aborted`, `Ax*ErrorId` | `Done`, `Busy`, `Error`, `CommandAborted`, `ErrorID` của lệnh hiện tại | `adac5d8d5f77` tr.19–25,35 |
| `Ax*Homed`, `Ax*Standstill`, `Ax*ActPos` | trạng thái trục và vị trí qua read/status adapter | `adac5d8d5f77` tr.13–17,73–79 |

```st
(* Minh họa một trục; AxisX là AXIS_REF, Velocity/Acceleration đã cấu hình. *)
PowerX(Axis := AxisX, Enable := AxXEnable);
MoveX(Axis := AxisX, Execute := AxXMoveAbsExec,
      Position := DINT_TO_REAL(AxXTargetPos) / 100.0,
      Velocity := VelX, Acceleration := AccX, Deceleration := DecX);
StopX(Axis := AxisX, Execute := AxXStopExec, Deceleration := DecX);
AxXDone := MoveX.Done;
AxXAborted := MoveX.CommandAborted;
```

PLCopen Execute nhận cạnh lên, Done/Aborted/Error giữ kết quả theo quy tắc FB khi Execute còn TRUE (`adac5d8d5f77` tr.19–25). CODESYS SM3_Basic 4.17 có `AXIS_REF_SM3`, Position và thông số động học LREAL; `MC_Power` có thêm `bRegulatorOn`, `bDriveStart`, đồng thời `MC_Stop` ràng buộc trạng thái Stopping. Đối chiếu declaration target theo `S09_PLCOPEN_SOFTMOTION.md` và library thực tế trước chuyển đổi. `Ax*Homed` phải lấy trạng thái đáng tin cậy sau homing thật.

## Mitsubishi FX3U/FX5

| Giao diện | Lệnh native/đầu nối | Nguồn |
|---|---|---|
| Homing ngoài chu kỳ `Ax*HomeExec` | FX3U `DSZR`/`ZRN`; FX5 cần xác minh bản lệnh homing theo CPU | `42ccf0ec3a21` tr.550,556; FX5 xem mục positioning `31932c6bc71b` tr.1018–1019 |
| `Ax*MoveAbsExec`, `Ax*TargetPos` | `DRVA` theo target xung đã quy đổi; FX5 có biến thể `DRVA` | `42ccf0ec3a21` tr.562; `31932c6bc71b` tr.1057 |
| MoveRel/velocity dự phòng | `DRVI`/`PLSV` | `42ccf0ec3a21` tr.558,560; `31932c6bc71b` tr.1049 |
| `Ax*Done/Busy/Error/Aborted` | adapter quản lý trạng thái native sau lệnh, đặc biệt kết thúc xung và hủy lệnh | `42ccf0ec3a21` tr.560–563; `31932c6bc71b` tr.1049–1064 |
| `Ax*Enable/StopExec/Powered` | logic drive enable/dừng qua phần cứng/driver theo model | cần manual positioning/servo đúng thiết bị |

```text
(* Pseudo-LAD adapter cho từng trục, chỉ minh họa luồng *)
R_TRIG(AxXMoveAbsExec) AND Ready AND NOT NativeBusy
    -> phát yêu cầu DRVA(TargetPulse, VelocityPulse)
NativeFinished AND NOT NativeFault -> giữ AxXDone đến khi Execute thấp
AxXStopExec -> hủy yêu cầu phát xung và đợi native đứng yên
```

FX là lệnh định vị theo điều kiện kích hoạt rung và cờ trạng thái CPU, cần adapter chụp hoàn tất thành mức Done theo Execute. Không dùng nguyên trạng một bit `M8xxx` cho mọi CPU. Các trang lệnh FX3U/FX5 nêu cách dùng lệnh, nhưng phải đối chiếu cờ kết thúc/xuất xung, ngõ PTO và cách dừng theo CPU/firmware cụ thể trước triển khai. `M8029/M8329` chỉ là tên cờ cần rà lại trên manual tại lệnh đã chọn, chưa gán logic trong mã ứng dụng.

## Siemens S7-1200

| Giao diện | Technology object PTO | Nguồn |
|---|---|---|
| `Ax*Enable`/`Ax*Powered` | `MC_Power.Enable`/`Status` | `2858fe1bb0a9` tr.534–535 |
| `Ax*HomeExec`/`Ax*Homed` | `MC_Home.Execute`, xác nhận reference | `2858fe1bb0a9` tr.536 |
| `Ax*MoveAbsExec`, target | `MC_MoveAbsolute.Execute`, `Position`, `Velocity` | `2858fe1bb0a9` tr.537 |
| `Ax*StopExec` | `MC_Halt.Execute` hoặc xử lý Stop theo phiên bản technology object | `2858fe1bb0a9` tr.536 |
| `Ax*ResetExec` | `MC_Reset.Execute` | `2858fe1bb0a9` tr.535 |
| Done/Busy/Error/Aborted/ErrorId | chân trạng thái instance DB `MC_MoveAbsolute` | `2858fe1bb0a9` tr.537 |

```scl
// Pseudo-SCL: mỗi TO dùng instance DB riêng cho X và Z.
"MoveX_DB"(Axis := "AxisX", Execute := AxXMoveAbsExec,
  Position := DINT_TO_REAL(AxXTargetPos) / 100.0,
  Velocity := VelX, Direction := DirectionX,
  Done => AxXDone, Busy => AxXBusy,
  CommandAborted => AxXAborted, Error => AxXError);
```

Tài liệu S7-1200 mô tả `MC_MoveAbsolute` yêu cầu axis enabled và homed (`2858fe1bb0a9` tr.537). Xác minh PTO/TO cụ thể, release Stop, chế độ Direction và scaling trước khi build. Mỗi instance cần được gọi liên tục để giữ handshake.

## Veichi

| Giao diện | VC basic / VC5 EtherCAT | Nguồn |
|---|---|---|
| `Ax*HomeExec` | VC `ZRN`, VC5 `MC_Home` | `8d9225e42bea` tr.240; `55c9c3ae219d` tr.47–48 |
| `Ax*MoveAbsExec`, target | VC `DRVA`, VC5 `MC_MoveAbsolute` | `8d9225e42bea` tr.243; `55c9c3ae219d` tr.62–63 |
| `Ax*MoveRelExec`/`Ax*VelExec` | VC `DRVI`/`PLSV`; VC5 MC motion tương ứng | `8d9225e42bea` tr.241–242; `55c9c3ae219d` tr.52–53 |
| `Ax*Enable`, `Ax*StopExec`, kết quả | VC5 `MC_Power`, `MC_Stop`, terminal outputs | `55c9c3ae219d` tr.43–44,50–51,62–63 |

```st
(* Pseudo-ST ở adapter VC5; trục native được cấu hình riêng. *)
MC_MoveAbsolute_X(Execute := AxXMoveAbsExec,
                  Position := DINT_TO_REAL(AxXTargetPos) / 100.0);
AxXDone := MC_MoveAbsolute_X.Done;
AxXError := MC_MoveAbsolute_X.Error;
```

VC basic xuất xung qua operand Y và trạng thái theo lệnh, adapter phải chuẩn hóa sang mức terminal. VC5 có Axis và Execute cạnh lên, cần đối chiếu chữ ký FB theo firmware và chuyển đổi đơn vị của máy trước dùng (`55c9c3ae219d` tr.43,47,62–63).

## Inovance

| Giao diện | Mapping | Nguồn |
|---|---|---|
| `Ax*Enable`, `Ax*MoveAbsExec`, `Ax*StopExec`, `Ax*Done/Busy/Error` | adapter trục/drive theo PLC và servo cụ thể | **cần manual motion/servo Inovance – chưa có trong kho** |

```st
(* Pseudo-ST chờ manual hãng: *)
IF AxXMoveAbsExec AND NativeAxisReady THEN
    RequestAbsoluteX := TRUE;
END_IF;
(* Chỉ map Done/Error/Aborted sau khi đã xác minh FB/lệnh native. *)
```

Không suy đoán số cờ SM/M, chân pulse, tham số servo hoặc opcode Inovance.

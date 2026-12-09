# Adapter motion cho axis_move_absolute_handshake

Adapter gọi FB/lệnh hãng theo chu kỳ. Tầng ứng dụng chỉ giao tiếp qua `AxMoveAbsExec` và các status trừu tượng. DINT tọa độ dùng 0,01 mm, chuyển sang đơn vị trục thật tại biên adapter. Với PLCopen, Done/Error/CommandAborted giữ đến cạnh xuống Execute (`adac5d8d5f77` tr.19–20). Không gán cờ đặc biệt, địa chỉ xung hay tham số drive giả định.

## PLCopen / CODESYS SoftMotion

| Trừu tượng | FB/chân |
|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable`, `Status` |
| `AxMoveAbsExec`, `AxDone`, `AxBusy` | `MC_MoveAbsolute.Execute`, `Done`, `Busy` |
| `AxError`, `AxErrorId`, `AxAborted` | `MC_MoveAbsolute.Error`, `ErrorID`, `CommandAborted` |
| `AxHomed`, `AxStandstill`, `AxActPos` | trạng thái trục do adapter đọc qua FB status/position |
| `AxTargetPos`, `AxVelocity` | `MC_MoveAbsolute.Position`, `Velocity` nếu di chuyển tuyệt đối |

```st
(* Pseudo-ST của adapter, gọi mỗi scan, chọn FB theo loại mẫu. *)
Power(Axis := AxisRef, Enable := AxEnable);
MC_MoveAbsoluteFB(Axis := AxisRef, Execute := AxMoveAbsExec);
AxDone := MC_MoveAbsoluteFB.Done;
AxBusy := MC_MoveAbsoluteFB.Busy;
AxAborted := MC_MoveAbsoluteFB.CommandAborted;
AxError := MC_MoveAbsoluteFB.Error;
```

Với Home nối `Position := 0.0` theo hệ tọa độ ứng dụng, với MoveAbsolute nối `Position := DINT_TO_LREAL(AxTargetPos) / 100.0` và `Velocity := DINT_TO_LREAL(AxVelocity) / 100.0`; bổ sung gia tốc/giảm tốc phù hợp drive. `adac5d8d5f77` tr.29–30,35. CODESYS SM3_Basic 4.17 dùng `AXIS_REF_SM3` và LREAL, MC_Power cần `bRegulatorOn`/`bDriveStart`, đối chiếu `S09_PLCOPEN_SOFTMOTION.md`. Tên/chữ ký thư viện phải kiểm tra khi import.

## Mitsubishi FX3U/FX5

| Trừu tượng | Lệnh / phản hồi adapter |
|---|---|
| `AxHomeExec` | FX3U `DSZR` (dog search) hoặc `ZRN` tìm gốc; FX5 `DSZR`/`DDSZR` |
| `AxMoveAbsExec`, `AxTargetPos` | FX3U/FX5 `DRVA`, chuyển tọa độ sang số xung và tần số native |
| `AxDone`, `AxBusy`, `AxError` | Adapter chốt trạng thái lệnh theo tài liệu CPU và module vị trí |
| `LimitPosOK`, `LimitNegOK` | Điều kiện liên động ứng dụng, đồng thời giữ bảo vệ phần cứng riêng |

```st
(* Pseudo-code adapter FX; điều khiển lệnh phát xung theo đặc tả CPU. *)
IF AxMoveAbsExec AND NOT NativeActive THEN NativeStart := TRUE; END_IF;
IF NativeComplete THEN AxDone := TRUE; END_IF;
IF NOT AxMoveAbsExec THEN AxDone := FALSE; END_IF;
```

FX3U `42ccf0ec3a21` tr.550 (DSZR),556 (ZRN),562 (DRVA). FX5 `31932c6bc71b` tr.1018–1020 (DSZR),1057 (DRVA). Lệnh phát xung kích theo điều kiện rung khác Execute PLCopen. Tài liệu vị trí chi tiết/đặc tả cờ hoàn tất và đang phát xung cần xác nhận theo cấu hình thật; không suy đoán M8xxx/SM hay ngầm coi ENO là Done.

## Siemens S7-1200

| Trừu tượng | Technology object PTO |
|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable`, `Status` |
| `AxMoveAbsExec` | `MC_MoveAbsolute.Execute` |
| `AxDone`, `AxBusy`, `AxAborted`, `AxError`, `AxErrorId` | `Done`, `Busy`, `CommandAborted`, `Error`, `ErrorID` |
| `AxTargetPos`, `AxVelocity` | `Position`, `Velocity` của `MC_MoveAbsolute` |

```scl
"MC_MoveAbsolute_DB"(Axis := AxisTO, Execute := AxMoveAbsExec,
    Done => AxDone, Busy => AxBusy,
    CommandAborted => AxAborted, Error => AxError);
```

Với `MC_Home` cần nối `Position` và `Mode`; với `MC_MoveAbsolute` cần nối `Position`, `Velocity`, `Direction` bằng tham số phù hợp. Nguồn `2858fe1bb0a9` tr.534 (Power),536 (Home),537 (MoveAbsolute). Adapter giữ trạng thái kết thúc theo Execute và chọn TO cấu hình đúng.

## Veichi

| Trừu tượng | VC basic / VC5 EtherCAT |
|---|---|
| `AxHomeExec` | VC `ZRN`, VC5 `MC_Home` |
| `AxMoveAbsExec` | VC `DRVA`, VC5 `MC_MoveAbsolute` |
| `AxDone`, `AxError`, `AxAborted` | Adapter dịch trạng thái của VC/VC5 sang handshake giữ mức |

```st
(* Pseudo-ST – gọi khối VC5 mỗi scan và giữ output hoàn thành. *)
VC5MoveOrHome(Execute := AxMoveAbsExec);
IF VC5MoveOrHome.Done THEN AxDone := TRUE; END_IF;
IF NOT AxMoveAbsExec THEN AxDone := FALSE; END_IF;
```

VC basic `8d9225e42bea` tr.240 (ZRN),243 (DRVA); VC5 `55c9c3ae219d` tr.47 (MC_Home),63 (mô tả MC_MoveAbsolute). `ZRN`/`DRVA` sử dụng tham số tần số xung và địa chỉ xuất xung phụ thuộc cấu hình. VC5 có đầu vào Execute cạnh lên. Kiểm tài liệu drive cụ thể trước khi ánh xạ ErrorID.

## Inovance

| Trừu tượng | Cách nối |
|---|---|
| `AxMoveAbsExec` và các status | cần manual motion/servo Inovance – chưa có trong kho |

```st
(* Giữ interface trục trừu tượng đến khi có manual chính xác. *)
NativeExecute := AxMoveAbsExec;
```

Không xác nhận lệnh, chân hoặc cờ cho Inovance khi thiếu tài liệu nguồn.

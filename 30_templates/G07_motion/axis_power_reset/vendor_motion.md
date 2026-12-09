# Adapter motion – axis_power_reset

Các bảng là bản nối tín hiệu ứng dụng sang adapter minh họa. Các đoạn ST/SCL là pseudocode tại ranh giới adapter, phải xác nhận chữ ký và trạng thái trên runtime đích. `AxErrorId` kiểu INT ứng dụng, cần ánh xạ từ mã lỗi native.

## PLCopen / CODESYS SoftMotion

| Trừu tượng | PLCopen Part 1 | Nguồn |
|---|---|---|
| `AxEnable` → `AxPowered` | `MC_Power.Enable` → `Status` | `adac5d8d5f77` tr.29 |
| `AxResetExec` → `AxDone` | `MC_Reset.Execute` → `Done` | `adac5d8d5f77` tr.80 |
| `AxError`, `AxErrorId` | lỗi FB/axis và ErrorID, phân biệt nguồn lỗi | `adac5d8d5f77` tr.20–21, 29, 80 |
| `AxStandstill` | trạng thái trục, chỉ reset trong ErrorStop theo ngữ nghĩa chuẩn | `adac5d8d5f77` tr.13–17, 80 |

```st
PowerFb(Axis := AxisRef, Enable := AxEnable);
ResetFb(Axis := AxisRef, Execute := AxResetExec);
AxPowered := PowerFb.Status;
(* AxDone lấy từ ResetFb.Done; ánh xạ lỗi từ FB/axis riêng. *)
```

`Execute` bắt cạnh lên. Giữ TRUE đến Done/Error/Aborted và hạ ít nhất một scan; khi Execute còn TRUE phản hồi kết thúc được giữ, Busy kết thúc khi Done/Aborted/Error (`adac5d8d5f77` tr.19–25). Với `SM3_Basic 4.17`, cần `AXIS_REF_SM3`; `MC_Power.Enable` cho phép FB xử lý, còn `bRegulatorOn`/`bDriveStart` điều khiển công suất, `Status` báo sẵn sàng (ghi chú `S09_PLCOPEN_SOFTMOTION.md`). Đối chiếu declaration thư viện thật trước khi build.

## Mitsubishi FX3U/FX5

| Trừu tượng | Lệnh/adapter | Nguồn |
|---|---|---|
| `AxEnable`, `AxPowered` | enable servo qua ngõ ra/drive và phản hồi riêng, tra manual drive | Manual positioning FX3U `42ccf0ec3a21` tr.549–550 |
| `AxResetExec`, `AxDone` | reset lỗi servo theo drive, cần manual servo | `42ccf0ec3a21` tr.550–562 chỉ xác minh lệnh positioning |
| `AxHomed` | FX3U `DSZR`/`ZRN`, FX5 `DSZR`/`DDSZR` | `42ccf0ec3a21` tr.550, 556; `31932c6bc71b` tr.1017–1024 |
| Chuyển động khác qua adapter | FX3U `DRVA`/`DRVI`/`PLSV`; FX5 `DRVA`/`DRVI`/`PLSV` | `42ccf0ec3a21` tr.558,560,562; `31932c6bc71b` tr.1041–1064 |

```st
(* Pseudo-ST adapter FX: yêu cầu công suất đi tới drive đã cấu hình. *)
NativeServoEnable := AxEnable;
IF RisingEdge(AxResetExec) THEN QueueServoReset := TRUE; END_IF;
(* Done chỉ TRUE khi reset đã được drive xác nhận. *)
```

Lệnh positioning FX là lệnh phát xung và trạng thái hoàn tất phụ thuộc kênh/cấu hình. Các trang tổng quan tr.558–562 không cung cấp đủ điều kiện để gán chắc cờ `M8029`/`M8329` hoặc cờ đang phát xung theo từng trục; phải tra Positioning Control Edition manual và manual CPU/adapter trước khi triển khai. `AxDone` là phản hồi chuẩn hóa của adapter, không nối trực tiếp vào một M8xxx chưa xác minh.

## Siemens S7-1200

| Trừu tượng | Technology object PTO | Nguồn |
|---|---|---|
| `AxEnable` → `AxPowered` | `MC_Power.Enable` → `Status` | `2858fe1bb0a9` tr.534–535 |
| `AxResetExec` → `AxDone` | `MC_Reset.Execute` → `Done` | `2858fe1bb0a9` tr.535 |
| `AxError`/`AxErrorId` | `Error`, `ErrorID`, `ErrorInfo` của instruction và trạng thái axis | `2858fe1bb0a9` tr.535–536 |

```scl
"MC_Power_DB"(Axis := AxisTO, Enable := AxEnable, StartMode := ConfigStartMode,
              StopMode := ConfigStopMode, Status => AxPowered);
"MC_Reset_DB"(Axis := AxisTO, Execute := AxResetExec, Done => ResetDone);
```

Các tham số `StartMode`/`StopMode` theo cấu hình technology object, không hardcode. Chuyển `ErrorID` WORD sang mã INT ứng dụng có kiểm dải. Disabling axis aborts motion tasks (`2858fe1bb0a9` tr.535).

## Veichi

| Trừu tượng | VC basic / VC5 EtherCAT | Nguồn |
|---|---|---|
| `AxEnable`, `AxPowered` | VC5 `MC_Power` Enable/Status | `55c9c3ae219d` tr.43–44 |
| `AxResetExec`, `AxDone` | VC5 `MC_Reset` Execute/Done | `55c9c3ae219d` tr.45–46 |
| `AxHomed`, vị trí | VC basic `ZRN`, `DRVA`, `DRVI`, `PLSV` | `8d9225e42bea` tr.240–243 |

```st
(* Pseudo-ST adapter VC5: FB instance theo axis đã cấu hình *)
VC5PowerEnable := AxEnable;
VC5ResetExecute := AxResetExec;
AxDone := VC5ResetDone;
```

VC basic là lệnh xung native, cần driver báo hoàn tất và lỗi đã xác minh. VC5 có FB motion riêng, kiểm chữ ký và scan lifecycle trước khi map; lỗi reset ban đầu phải phân biệt lỗi trục với lỗi lệnh.

## Inovance

| Trừu tượng | Ánh xạ | Nguồn |
|---|---|---|
| `AxEnable`, `AxResetExec`, `AxDone`, `AxErrorId` | cần manual motion/servo Inovance – chưa có trong kho | Chưa có doc_id xác nhận |

```st
(* Chỉ biểu diễn hợp đồng ứng dụng; chưa triển khai adapter native. *)
VendorEnableRequest := AxEnable;
VendorResetRequest := AxResetExec;
```

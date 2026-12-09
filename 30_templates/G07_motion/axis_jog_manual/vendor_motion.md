# Adapter motion – axis_jog_manual

Các ví dụ là đoạn pseudocode tích hợp adapter. Dừng khi nhả nút và ramp thuộc drive/technology object. Quy đổi DINT 0.01 mm/s sang đơn vị native phải dựa trên cơ khí và cấu hình, không chép trực tiếp vào Hz hoặc pulse/s.

## PLCopen / CODESYS SoftMotion

| Trừu tượng | FB/đầu nối | Nguồn |
|---|---|---|
| `AxPowered` | `MC_Power.Status` | `adac5d8d5f77` tr.29 |
| `AxJogFwd`, `AxJogRev` | adapter tự dựng jog giữ mức, hoặc `MC_MoveVelocity` có điều khiển stop/halt khi nhả | `adac5d8d5f77` tr.31,33,45 |
| `AxError`, `AxAborted` | Error/CommandAborted của FB đang chạy | `adac5d8d5f77` tr.19–21 |
| `AxActPos`, `AxHomed` | status trục/đọc vị trí và homing theo drive | `adac5d8d5f77` tr.30,73–79 |

```st
(* Pseudo-ST trong adapter, phải có state machine quản lý cạnh Execute. *)
IF AxJogFwd OR AxJogRev THEN
    RequestedVelocity := DINT_TO_LREAL(AxVelocity) * 0.01;
    RequestedDirectionPositive := AxJogFwd;
ELSE
    RequestControlledHalt := TRUE;
END_IF;
```

PLCopen Part 1 không có `MC_Jog` trong bảng FB đối chiếu. `MC_MoveVelocity.Execute` là bắt cạnh, `InVelocity` không phải Done, nên adapter cần nhớ giao dịch và phát `MC_Halt` hoặc lệnh dừng thích hợp lúc nhả, đợi phản hồi rồi hạ Execute ít nhất một scan (`adac5d8d5f77` tr.19–25,33,45). CODESYS SM3_Basic 4.17 sử dụng `AXIS_REF_SM3`, `LREAL` và interface có khác biệt; đối chiếu `S09_PLCOPEN_SOFTMOTION.md` trước khi chọn FB jog thực tế.

## Mitsubishi FX3U/FX5

| Trừu tượng | Lệnh/đầu nối | Nguồn |
|---|---|---|
| `AxJogFwd`, `AxJogRev`, `AxVelocity` | `PLSV` tần số xung có dấu sau chuyển đổi cơ khí | FX3U `42ccf0ec3a21` tr.558; FX5 `31932c6bc71b` tr.1041–1048 |
| `AxHomed`, `AxActPos` | adapter quản lý home `DSZR`/`ZRN`, counter vị trí | `42ccf0ec3a21` tr.550,556 |
| `LimitPosOK`, `LimitNegOK` | ảnh input giới hạn ứng dụng, chặn chiều | logic nội bộ mẫu |
| Vị trí theo lệnh | `DRVI`/`DRVA` ngoài jog | `42ccf0ec3a21` tr.560,562; FX5 `31932c6bc71b` tr.1049–1064 |

```st
(* Pseudo-ST tại adapter, giới hạn tần số và gia tốc theo target. *)
IF AxJogFwd THEN PulseFrequencyRequest := SpeedToPulseHz(AxVelocity);
ELSIF AxJogRev THEN PulseFrequencyRequest := -SpeedToPulseHz(AxVelocity);
ELSE PulseFrequencyRequest := 0;
END_IF;
```

`PLSV` là lệnh xung tốc độ thay đổi. Trạng thái chạy/hoàn tất phải chuẩn hóa ở adapter. Không tự gán `M8029`, `M8329` hoặc bit phát xung vì các trang Basic/Applied đã đọc chưa đủ để chọn chính xác theo CPU/kênh; xem Positioning Control Edition và manual hardware. FX3U/FX5 không dùng chung địa chỉ mà không kiểm tra.

## Siemens S7-1200

| Trừu tượng | Technology object PTO | Nguồn |
|---|---|---|
| `AxJogFwd`/`AxJogRev` | `MC_MoveJog.JogForward` / `JogBackward` | `2858fe1bb0a9` tr.538 |
| `AxVelocity` | `MC_MoveJog.Velocity` đổi ra đơn vị TO | `2858fe1bb0a9` tr.538 |
| `AxPowered` | `MC_Power.Status` | `2858fe1bb0a9` tr.534–535 |
| `AxError` | `MC_MoveJog.Error`/`ErrorID` và trạng thái axis | `2858fe1bb0a9` tr.538 |

```scl
"MC_MoveJog_DB"(Axis := AxisTO, JogForward := AxJogFwd,
                JogBackward := AxJogRev, Velocity := NativeJogVelocity,
                PositionControlled := ConfigPositionControlled);
```

`MC_MoveJog` dùng hai mức nút, có `Busy`, `InVelocity`, `CommandAborted`, `Error`, `ErrorID`, `ErrorInfo`. Nguồn xác nhận tr.538. Điều kiện PTO, ramp và đơn vị được cấu hình ở TO.

## Veichi

| Trừu tượng | VC basic / VC5 EtherCAT | Nguồn |
|---|---|---|
| `AxJogFwd`, `AxJogRev` | VC basic `PLSV` tần số có dấu | `8d9225e42bea` tr.241 |
| Hai nút jog | VC5 `MC_Jog` | `55c9c3ae219d` tr.56 |
| `AxHomed`, vị trí | VC basic `ZRN`, `DRVA`, `DRVI` | `8d9225e42bea` tr.240,242–243 |
| `AxPowered` | VC5 `MC_Power.Status` | `55c9c3ae219d` tr.43–44 |

```st
(* Pseudo-ST ở ranh giới VC adapter *)
VCJogPositive := AxJogFwd;
VCJogNegative := AxJogRev;
VCJogNativeSpeed := ConvertSpeed(AxVelocity);
```

VC basic `PLSV` mô tả thay tốc độ trong lúc phát xung, tr.241 cảnh báo không có ramp mặc định ở start/stop. VC5 `MC_Jog` là khối riêng cần xác minh chi tiết chân tại đúng phiên bản, không suy ra từ PLCopen Part 1.

## Inovance

| Trừu tượng | Ánh xạ | Nguồn |
|---|---|---|
| `AxJogFwd`, `AxJogRev`, `AxVelocity` | cần manual motion/servo Inovance – chưa có trong kho | Chưa có doc_id |

```st
(* Placeholder hợp đồng, chưa có lệnh native đã kiểm chứng. *)
NativeJogRequest := AxJogFwd OR AxJogRev;
```

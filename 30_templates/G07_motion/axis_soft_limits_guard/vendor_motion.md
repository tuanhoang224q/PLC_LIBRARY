# Ánh xạ adapter motion — axis_soft_limits_guard

Đây là bảng ghép **tầng ứng dụng** với một adapter trục. Tất cả tín hiệu phản hồi được chụp đầu scan. Trình điều khiển hãng phải lưu Done/Error/CommandAborted cho đến khi Execute tương ứng hạ mức, bảo đảm một scan FALSE giữa hai cạnh lên. Mỗi trục chỉ có một owner cấp lệnh chuyển động. Đơn vị ứng dụng DINT 0,01 mm và 0,01 mm/s được adapter đổi sang đơn vị kỹ thuật của axis. Cần chọn tỷ số xung/vòng, chiều, gia tốc và giảm tốc theo cấu hình thực tế sau khi kiểm chứng manual động cơ và drive. Mẫu chỉ học tập/sa bàn.

## PLCopen / CODESYS SoftMotion

| Tín hiệu | PLCopen FB / chân | Nguồn PDF |
|---|---|---|
| `AxEnable` / `AxPowered` | `MC_Power.Enable` / `Status` | `adac5d8d5f77` tr.29 |
| `AxResetExec`, `AxHomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `adac5d8d5f77` tr.80, 30 |
| `AxMoveAbsExec`, `AxTargetPos` | `MC_MoveAbsolute.Execute`, `Position` | `adac5d8d5f77` tr.35 |
| `AxMoveRelExec`, `AxDistance` | `MC_MoveRelative.Execute`, `Distance` | `adac5d8d5f77` tr.37 |
| `AxVelExec`, `AxVelocity` | `MC_MoveVelocity.Execute`, `Velocity` | `adac5d8d5f77` tr.45 |
| `AxStopExec`, `AxHaltExec` | `MC_Stop.Execute`, `MC_Halt.Execute` | `adac5d8d5f77` tr.31, 33 |
| `AxDone`, `AxBusy`, `AxError`, `AxAborted` | phản hồi **FB đang sở hữu lệnh** `Done/Busy/Error/CommandAborted` | `adac5d8d5f77` tr.19–25 |
| `AxActPos`, `AxStandstill`, `AxHomed` | phản hồi trạng thái trục từ tầng đọc vị trí/trạng thái và home | `adac5d8d5f77` tr.13–17, 30 |

```st
(* Pseudo-ST tại adapter, chỉ minh họa Stop và MoveAbsolute. *)
MC_Stop_1(Axis := AxisRef, Execute := AxStopExec, Deceleration := Decel);
MC_Abs_1(Axis := AxisRef, Execute := AxMoveAbsExec,
         Position := DINT_TO_LREAL(AxTargetPos) / 100.0,
         Velocity := DINT_TO_LREAL(AxVelocity) / 100.0);
(* MUX phản hồi theo FB đang sở hữu lệnh; Done giữ cho đến khi Execute FALSE. *)
```

PLCopen quy định Execute bắt cạnh lên, Stop vào trạng thái Stopping và chặn lệnh khác, Halt có thể bị chuyển động mới ghi đè (`adac5d8d5f77` tr.19–25, 31, 33). Với **CODESYS SM3_Basic 4.17**, đối chiếu `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`: `AXIS_REF_SM3`, tham số vị trí/tốc độ LREAL, `MC_Power` có `bRegulatorOn`/`bDriveStart`, `MC_Stop` giữ trạng thái Stopping trong khi Execute TRUE, chữ ký `MC_Halt` khác các chân mở rộng PLCopen. Không chép trực tiếp đoạn pseudo-ST sang IDE khi chưa đối chiếu declaration library.

## Mitsubishi FX3U/FX5

| Tín hiệu ứng dụng | Lệnh positioning trong adapter | Nguồn PDF |
|---|---|---|
| `AxHomeExec` | FX3U `DSZR` hoặc `ZRN`; FX5 `DSZR/DDSZR` | `42ccf0ec3a21` tr.550, 556; `31932c6bc71b` tr.1018–1024 |
| `AxMoveAbsExec`, `AxTargetPos` | `DRVA` (FX3U FNC159, FX5 DRVA) | `42ccf0ec3a21` tr.562; `31932c6bc71b` tr.1057 |
| `AxMoveRelExec`, `AxDistance` | `DRVI` (FX3U FNC158, FX5 DRVI) | `42ccf0ec3a21` tr.560; `31932c6bc71b` tr.1049 |
| `AxVelExec` / jog | `PLSV` theo cấu hình PTO | `42ccf0ec3a21` tr.558; `31932c6bc71b` tr.1041 |
| `AxStopExec`, `AxHaltExec` | logic adapter giảm tốc/dừng phát xung theo CPU và phần cứng đã chọn | Cần manual Positioning Control cụ thể |
| `AxDone`, `AxBusy`, `AxError` | phản hồi hoàn tất, phát xung và lỗi theo lệnh/CPU được cấu hình | `42ccf0ec3a21` tr.558–562; phải đối chiếu manual Positioning Control |

```text
LD AxMoveAbsExec
DRVA TargetPulses SpeedPulses PulseOutput DirectionOutput
(* Sơ đồ mnemonic mang tính ký hiệu: TargetPulses phải được tính từ 0,01 mm. *)
```

Lệnh positioning dùng EN mức và cờ hoàn tất/lỗi phụ thuộc CPU, trạng thái thường dùng cần chốt bằng adapter và hạ EN theo trạng thái hợp lệ. Không gán bừa cờ M8xxx, chân Y PTO, số xung/mm. `M8029/M8329` chỉ được dùng sau khi xác minh đúng trang manual CPU/lệnh. Với FX5, đối chiếu lệnh bản FX5 cùng dữ liệu `20_structured/instructions/mitsubishi_fx5/fx5_pls.json` tr.158–159. Các địa chỉ X/Y/M/D trong `program.ladder.json` chỉ mô phỏng lớp ứng dụng.

## Siemens S7-1200

| Trừu tượng | Technology object PTO | Nguồn PDF |
|---|---|---|
| `AxEnable`, `AxPowered` | `MC_Power.Enable` / `Status` | `2858fe1bb0a9` tr.534–535 |
| `AxResetExec`, `AxHomeExec` | `MC_Reset.Execute`, `MC_Home.Execute` | `2858fe1bb0a9` tr.535–536 |
| `AxMoveAbsExec` / `AxTargetPos` | `MC_MoveAbsolute.Execute` / `Position` | `2858fe1bb0a9` tr.537 |
| `AxMoveRelExec` / `AxDistance` | `MC_MoveRelative.Execute` / `Distance` | `2858fe1bb0a9` tr.537 |
| `AxVelExec`, `AxVelocity` | `MC_MoveVelocity` / `Velocity` | `2858fe1bb0a9` tr.538 |
| `AxStopExec`, `AxHaltExec` | `MC_Halt` cho dừng có điều khiển, hoặc dừng cấp TO theo cấu hình; kiểm tra giới hạn của phiên bản MC | `2858fe1bb0a9` tr.536 |
| `AxDone/Busy/Error/Aborted` | output của instance MC sở hữu lệnh | `2858fe1bb0a9` tr.533–538 |

```scl
"MC_Abs_DB"(Axis := AxisTO, Execute := AxMoveAbsExec,
            Position := DINT_TO_REAL(AxTargetPos) / 100.0,
            Velocity := DINT_TO_REAL(AxVelocity) / 100.0);
(* Bổ sung các tham số bắt buộc theo phiên bản TO/MC của dự án. *)
```

S7-1200 dùng technology DB và PTO (`2858fe1bb0a9` tr.533). `MC_Halt` của S7-1200 không mặc nhiên tương đương MC_Stop khóa trục PLCopen; adapter phải áp dụng StopLocked ở tầng ứng dụng, kiểm tra semantics phiên bản thư viện và các hạn chế PTO. Không dựa vào tài liệu S7-1500 để suy ra chân lệnh.

## Veichi

| Trừu tượng | VC basic / VC5 EtherCAT | Nguồn PDF |
|---|---|---|
| `AxHomeExec` | VC `ZRN`; VC5 `MC_Home` | `8d9225e42bea` tr.240; `55c9c3ae219d` tr.47–48 |
| `AxMoveAbsExec`, `AxTargetPos` | VC `DRVA`; VC5 `MC_MoveAbsolute` | `8d9225e42bea` tr.243; `55c9c3ae219d` tr.92–93 |
| `AxMoveRelExec`, `AxDistance` | VC `DRVI`; VC5 `MC_MoveRelative` | `8d9225e42bea` tr.242; `55c9c3ae219d` tr.95–96 |
| `AxVelExec`, jog | VC `PLSV`; VC5 `MC_MoveVelocity` | `8d9225e42bea` tr.241; `55c9c3ae219d` tr.53 |
| `AxStopExec`, `AxHaltExec` | VC basic driver dừng phát xung; VC5 `MC_Stop`, `MC_Halt` | `55c9c3ae219d` tr.50–51, 106–108 |
| `AxDone/Busy/Error/Aborted` | VC5 FB output; VC basic adapter chuẩn hóa cờ | `55c9c3ae219d` tr.50, 63, 106 |

```st
(* Pseudo-ST VC5: gọi khối cho trục EtherCAT đã khai báo. *)
VC5_Stop(Axis := AxisNumber, Execute := AxStopExec, Deceleration := Decel);
VC5_Halt(Axis := AxisNumber, Execute := AxHaltExec, Deceleration := Decel);
```

VC basic và VC5 dùng kiểu đầu vào khác nhau, VC5 có Axis dạng WORD và output Aborted; không áp dụng trực tiếp khối VC5 cho PLC VC basic (`55c9c3ae219d` tr.50, 106). Adapter chuyển lệnh EN mức, trạng thái hoàn tất/lỗi sang handshake đồng nhất, kiểm tra lại chữ ký library thực tế.

## Inovance

| Tín hiệu | Hãng | Nguồn |
|---|---|---|
| `AxEnable`, `AxStopExec`, `AxHaltExec`, `AxMoveAbsExec`, `AxDone`, `AxError` | **cần manual – chưa có trong kho** | chưa có doc_id/trang để khẳng định |

```st
(* Placeholder mô phỏng, chưa ánh xạ chân/lệnh Inovance. *)
NativeStopRequest := AxStopExec;
NativeMoveRequest := AxMoveAbsExec AND NOT NativeStopRequest;
```

Adapter Inovance phải được viết sau khi có manual motion/servo đúng CPU và drive, kiểm tra semantics hoàn tất/lỗi và dừng, số xung và đơn vị cơ khí.

# Adapter biến tần trừu tượng – vfd_comm_loss_fallback

Các đoạn mã là pseudo-ST ở ranh giới PLC/adapter. Driver duy trì trạng thái phản ánh vào input mỗi scan. Lệnh mức được gửi tuần hoàn hoặc khi thay đổi theo cơ chế hãng, lệnh reset chỉ nhận cạnh xung. Adapter phải giới hạn độ tươi status, số lần ghi, và hủy quyền chạy khi link lỗi. Không suy ra địa chỉ thanh ghi từ mẫu này.

## Mitsubishi FR

| Tín hiệu trừu tượng | PLC FX3U / FX5 | Ghi chú nguồn |
|---|---|---|
| `DrvRun`, `DrvRev` | FX3U `IVDR` FNC271; FX5 `IVDR(EN,s1,s2,s3,n,d)` | `42ccf0ec3a21` tr.689–690; `31932c6bc71b` tr.1103–1104 |
| `FreqRef` | Adapter ghi giá trị setpoint bằng lệnh phù hợp drive, có thể `IVDR`/`IVMC` | `42ccf0ec3a21` tr.689,697; đơn vị native tra manual drive |
| `DrvRunning`, `FreqOut`, `DrvFault` | `IVCK` FNC270 / FX5 `IVCK` đọc monitor | `42ccf0ec3a21` tr.687–688; `31932c6bc71b` tr.1101–1102 |
| `FaultReset` | Giao dịch điều khiển reset tương ứng drive | Lệnh/mã reset và điều kiện xác nhận cần manual biến tần FR cụ thể |
| `CommOK` | Chỉ TRUE sau các giao dịch thành công có status mới | FX5 có ba bit trạng thái lệnh ở tham số `d`/`d2`; `31932c6bc71b` tr.1101–1104 |

```st
(* Pseudo-ST: adapter FX3U/FX5 điều phối giao dịch *)
IF NOT CommOK OR NOT StopOK THEN NativeRun := FALSE;
ELSE NativeRun := DrvRun; END_IF;
IF ResetEdge AND NOT DrvRun THEN QueueDriveReset := TRUE; END_IF;
(* Chỉ gửi command code, mode, đơn vị native đã tra manual FR. *)
```

`IVRD` FNC272 đọc tham số và `IVWR` FNC273 ghi tham số (`42ccf0ec3a21` tr.691–694). `IVMC` FNC275 gửi command và set frequency đồng thời nhận hai monitor (`42ccf0ec3a21` tr.697). FX5 dùng channel và bit trạng thái riêng, adapter phải xử lý BUSY/hoàn thành/lỗi trước khi cập nhật `CommOK`. `59d55abddfe3` tr.831 hướng dẫn kiểm khoảng thời gian truyền thông cho phép, cáp và điện trở kết thúc khi alarm truyền thông; **không có số tham số timeout được xác nhận tại trang này**. Mã H7B/H6F/H70/H74/HFA/HED và giá trị tương ứng chỉ dùng sau khi đối chiếu tr.350–360 và manual đúng drive.

## Siemens G120

| Tín hiệu trừu tượng | S7-1200 USS / S7-200 SMART | Nguồn |
|---|---|---|
| `DrvRun` | `USS_Drive_Control.RUN` / `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923–925; `e01b21f7169d` tr.580–581 |
| `DrvRev` | `DIR`, đồng bộ dấu `SPEED_SP` | `2858fe1bb0a9` tr.925; `e01b21f7169d` tr.581 |
| `FreqRef` | Đổi 0,01 Hz sang `SPEED_SP` theo tốc độ chuẩn của drive | Cần manual G120 để chọn thang đo |
| `FaultReset` | `F_ACK` cạnh lên ở `USS_CTRL` | `e01b21f7169d` tr.581; kiểm tham số cụ thể của S7-1200 |
| `DrvRunning`, `DrvFault`, `FreqOut` | `STATUS1`, `SPEED`; SMART `Run_EN`, `Fault`, `Speed` | `2858fe1bb0a9` tr.923–925; `e01b21f7169d` tr.580–582 |
| `CommOK` | `USS_Port_Scan.ERROR`, `STATUS` và thời gian response hợp lệ | `2858fe1bb0a9` tr.922,928–929 |

```scl
(* S7-1200 USS_Drive_Control gọi mỗi chu kỳ; Port_Scan gọi đủ nhanh. *)
USS_RUN := DrvRun AND CommOK;
USS_DIR := NOT DrvRev;  // đối chiếu quy ước chiều tại tr.925
USS_F_ACK := FaultReset;
(* SPEED_SP và STATUS1 cần chuẩn hóa theo drive cụ thể. *)
```

`USS_Drive_Control` chỉ cập nhật buffer, `USS_Port_Scan` thực sự truyền nhận và phải gọi đủ nhanh tránh timeout (`2858fe1bb0a9` tr.922,925). Mã `16#818B` là drive không đáp ứng sau retries, chỉ báo ở `USS_Port_Scan`; `16#8184` checksum sai, `16#8180` độ dài response sai (`2858fe1bb0a9` tr.928–929). Bắt xung ERROR/STATUS đúng scan và chốt ở adapter. Phải xem manual G120 để cấu hình cơ chế mất telegram/timeout; chưa có manual G120 trong kho.

## Veichi

| Tín hiệu trừu tượng | PLC VC / MODRW | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Gói ghi Modbus đến slave theo manual VFD | PLC VC `MODRW` `S1` channel, `S2` slave, `S3` function, `S4` address, `S5` count, `D1` buffer; `8d9225e42bea` tr.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Gói đọc Modbus và kiểm response/timeout | `8d9225e42bea` tr.201,377 |

```st
(* PLC VC - pseudo driver *)
IF SendSlotReady THEN
    MODRW_Request := BuildFromVerifiedVfdManual(DrvRun, DrvRev, FreqRef, FaultReset);
END_IF;
CommOK := FreshValidResponse AND NOT PortError;
```

**Cần manual biến tần – chưa có trong kho** cho địa chỉ thanh ghi, control word, fault reset, tỉ lệ Hz, timeout và mã lỗi Veichi. Appendix F tr.377 mô tả Modbus slave PLC VC, không phải register map của VFD.

## Inovance

| Tín hiệu trừu tượng | Easy320 / MD800 | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Adapter qua GE20-485 hoặc CAN; chọn lệnh sau khi có manual VFD | `40ed6fcc29a3` tr.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Phản hồi hợp lệ từ driver và watchdog | `40ed6fcc29a3` tr.39 chỉ xác nhận kết nối |

```st
(* Pseudo-ST: chọn frame sau khi có manual MD800 *)
AdapterRun := DrvRun AND CommOK;
IF FaultReset AND NOT DrvRun THEN AdapterResetPulse := TRUE; END_IF;
```

**Cần manual biến tần – chưa có trong kho** cho địa chỉ thanh ghi, bit/word điều khiển, tỉ lệ tần số, timeout và mã lỗi MD/MD800. `40ed6fcc29a3` tr.39 chỉ xác nhận GE20-485/CAN liên kết Easy320 với MD800.

## Khác biệt hợp đồng

CommOK cập nhật mỗi scan từ heartbeat/response đã kiểm. PLC hạ DrvRun ngay scan CommOK=FALSE; TON 1 s chỉ làm trễ cảnh báo. Sau hồi phục, cần cạnh RunCmd mới. Drive phải có timeout truyền thông tự dừng tại chính biến tần, cấu hình theo manual cụ thể.

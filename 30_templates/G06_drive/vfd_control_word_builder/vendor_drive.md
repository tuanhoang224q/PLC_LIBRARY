# Adapter control word – minh họa trên sa bàn

`CtrlWord` là word 0..63 dùng quy ước riêng trong README. Mọi adapter phải thực hiện stop ưu tiên, giám sát timeout và giữ điều kiện không tự khởi động lại sau lỗi. `DrvRun`/`DrvRev`/`FreqRef` là mức cập nhật cuối mỗi scan; `FaultReset` xung một scan. Các bit native và scaling chỉ dùng sau khi đối chiếu manual đúng model VFD.

## Mitsubishi FR

| Tín hiệu trừu tượng | Lệnh/monitor FX3U/FX5 | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev` | Adapter mã hóa lệnh vận hành theo model FR; tra IVDR/IVWR, không ghi word quy ước trực tiếp | `42ccf0ec3a21` tr.689,693; `59d55abddfe3` tr.343–350 |
| `FreqRef` (0,01 Hz) | Ghi đặt tần số qua IVDR/IVWR tùy model và chế độ, tỷ lệ cần kiểm FR | `42ccf0ec3a21` tr.689,693 |
| `FaultReset` | Reset có kiểm tra điều kiện thông qua adapter, cần xác nhận mã FR | `42ccf0ec3a21` tr.697 (IVMC) |
| `DrvFault`, `CommOK` | IVCK kiểm trạng thái truyền, IVRD/IVDR đọc trạng thái hoặc monitor theo khả năng model | `42ccf0ec3a21` tr.687,689,691 |

```st
(* Pseudocode tầng kết nối, tên lệnh minh họa manual FX3U. *)
IF NOT CommOK OR NOT StopOK OR DrvFault THEN
    NativeRunRequest := FALSE;
ELSE
    NativeRunRequest := DrvRun;
END_IF;
(* IVDR/IVWR: map request và frequency bằng bảng lệnh FR đã xác minh. *)
```

FX5 có nhóm IVCK/IVDR tương ứng (`31932c6bc71b` tr.1101–1103). FX5 FR communication còn có bảng lệnh mã H7B, H6F, H70, H74, HFA/HED trong `59d55abddfe3` tr.343–350. Đó là mã chức năng trong bảng giao thức, không xác nhận vị trí bit của `CtrlWord` sa bàn. IVCK, IVRD và IVWR có thời gian/bit kết quả native riêng, adapter phải lấy kết quả hoàn tất và đặt `CommOK` theo lần kiểm gần nhất. Không giả định Req/Done một scan của IVDR.

## Siemens G120

| Trừu tượng | S7-1200 `USS_Drive_Control` | S7-200 SMART `USS_CTRL` |
|---|---|---|
| `DrvRun` | `RUN` | `RUN` |
| `Off2Req`/`Off3Req` | `OFF2 := NOT Off2Req`, `OFF3 := NOT Off3Req` khi cho phép | `OFF2`/`OFF3` theo mức stop của thư viện mục tiêu, kiểm polarity |
| `FaultReset` | `F_ACK` | `F_ACK` cạnh lên |
| `DrvRev` | `DIR` phối hợp dấu `SPEED_SP` | `DIR` phối hợp dấu `Speed_SP` |
| `FreqRef` | `SPEED_SP` REAL phần trăm tốc độ cấu hình | `Speed_SP` REAL phần trăm |
| `DrvFault`, `CommOK` | `FAULT` + `USS_Port_Scan.ERROR/STATUS` | `Fault`, `Resp_R`, `Error` + watchdog |

`2858fe1bb0a9` tr.922–925 xác nhận `USS_Port_Scan`, chân điều khiển và chiều `DIR` phụ thuộc dấu `SPEED_SP`. `e01b21f7169d` tr.580–582 xác nhận USS_CTRL và Ack cạnh lên. S7-1200 `OFF2/OFF3=FALSE` là dừng. Adapter phải xác nhận polarity trên bản S7-200 SMART trước khi chuyển.

```scl
USS_RUN := DrvRun AND CommOK;
USS_OFF2 := NOT Off2Req AND StopOK AND CommOK;
USS_OFF3 := NOT Off3Req AND StopOK AND CommOK;
USS_F_ACK := FaultReset;
(* SPEED_SP phải đổi 0.01 Hz sang % theo tần số cấu hình đã kiểm. *)
```

Chu kỳ `USS_Port_Scan` phải đủ nhanh ngăn timeout, dữ liệu có thể là response trước đó. `USS_Drive_Control` ghi buffer, không tự truyền khi gọi (`2858fe1bb0a9` tr.922,925). Siemens G120 cụ thể chưa có manual trong kho. Không tự gán PROFIdrive telegram hoặc bit control word.

## Veichi

| Trừu tượng | PLC VC adapter | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Đóng gói thanh ghi điều khiển của VFD khi có manual | `8d9225e42bea` tr.200–201, MODRW |
| `DrvFault`, `CommOK` | Đọc trạng thái và theo dõi kết quả MODRW | `8d9225e42bea` tr.201 |

```text
IF transaction_ready THEN MODRW(Channel, Slave, Function, DriveRegister, Count, Buffer);
(* Chỉ chọn DriveRegister/Function/Count sau khi có manual VFD. *)
```

MODRW ở VC là lệnh Modbus master theo các tham số kênh, slave, function, địa chỉ, số phần tử, vùng D (`8d9225e42bea` tr.200–201). **Cần manual biến tần Veichi – chưa có trong kho** để xác định địa chỉ, control word, scaling và polarity.

## Inovance

| Trừu tượng | Adapter Easy320/MD800 | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Mapping lệnh theo giao thức của model MD800 | `40ed6fcc29a3` tr.39 |
| `DrvFault`, `CommOK` | Đọc phản hồi, timeout từ adapter | `40ed6fcc29a3` tr.39 chỉ xác nhận kết nối |

```text
IF CommOK THEN EncodeDriveCommand(DrvRun, DrvRev, FreqRef, FaultReset);
(* EncodeDriveCommand là vị trí tích hợp, chưa có định nghĩa native. *)
```

Easy320 nối MD800 qua GE20-485/CAN theo `40ed6fcc29a3` tr.39. **Cần manual biến tần Inovance – chưa có trong kho** cho địa chỉ/bit control word, đơn vị tần số và phản hồi. Adapter phải đồng bộ status mỗi scan từ lần poll có timestamp, tự xử lý Done/Error native và không tự phát lại Run sau khôi phục.

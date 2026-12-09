# Adapter giải mã status word – minh họa trên sa bàn

`StatusWord` được driver phản ánh từ word thô 16 bit. `CommOK` dựa vào phản hồi cập nhật còn hạn. `Ready`, `Running`, `Fault`, `Warning`, `AtSetpoint` hiện chỉ là nhãn minh họa cho bit 0–4, cần đối chiếu manual VFD trước khi dùng làm liên động. Adapter giữ dữ liệu raw khi mất link và đánh dấu các cờ ứng dụng không hợp lệ.

## Mitsubishi FR

| Trừu tượng | Giao tiếp/monitor | Nguồn |
|---|---|---|
| `StatusWord` | Ghép từ monitor FR được xác nhận tương ứng, hoặc word trả về nếu model có | `42ccf0ec3a21` tr.687–693 |
| `CommOK` | Kết quả giao tiếp IVCK / IVRD và timeout adapter | `42ccf0ec3a21` tr.687,691 |
| `Ready`, `Running`, `Fault`, `Warning`, `AtSetpoint` | Tra mã monitor FR, không dùng bit mẫu trực tiếp | `59d55abddfe3` tr.343–350 |

```st
(* Pseudocode, không có lệnh truyền thông trong Ladder-IR. *)
IF NativeReadValid THEN
    StatusWord := DriveStatusRaw;
    CommOK := TRUE;
END_IF;
IF NativeTimeout THEN CommOK := FALSE; END_IF;
```

FX3U IVCK/IVDR/IVRD/IVWR ở `42ccf0ec3a21` tr.687–693, FX5 IVCK/IVDR `31932c6bc71b` tr.1101–1103. FX5 inverter communications mô tả mã H6F tần số ra, H70 dòng, H74 lỗi, H7B chế độ trong `59d55abddfe3` tr.343–350. Đây là mã monitor/lệnh, không phải bit status theo quy ước 0–4. Driver phải polling và chuyển trạng thái hoàn tất riêng theo instruction native.

## Siemens G120

| Trừu tượng | S7-1200 USS_Drive_Control | S7-200 SMART USS_CTRL |
|---|---|---|
| `StatusWord` | `STATUS1` (WORD) | `Status` (WORD) |
| `Running` | `RUN_EN` | `Run_EN` |
| `Fault` | `FAULT` | `Fault` |
| `Ready` | Kiểm `INHIBIT` và manual VFD | Kiểm `Inhibit` và manual VFD |
| `CommOK` | `USS_Port_Scan.ERROR`, poll watchdog | `Resp_R`, `Error`, poll watchdog |
| `Warning`, `AtSetpoint` | Tra bit `STATUS1` của VFD | Tra status word VFD |

`2858fe1bb0a9` tr.923–925 xác nhận STATUS1 khác `STATUS` lỗi instruction. `e01b21f7169d` tr.580–582 xác nhận `Status` là raw drive word, `Resp_R` xung một scan khi có response, `Fault`, `Run_EN` là chân riêng.

```scl
IF NewDriveResponse AND NOT NativeError THEN
    StatusWord := WORD_TO_INT(STATUS1);
    CommOK := TRUE;
END_IF;
IF PollWatchdogExpired THEN CommOK := FALSE; END_IF;
(* Các cờ trạng thái dùng trực tiếp RUN_EN, FAULT cho đến khi xác minh bit VFD. *)
```

S7-1200 USS_Port_Scan cần gọi đủ nhanh để tránh timeout (`2858fe1bb0a9` tr.922). STATUS1 có thể là response của lần quét trước (`2858fe1bb0a9` tr.925). G120 chưa có manual trong kho, nên vị trí bit Ready/Warning/AtSetpoint phải kiểm.

## Veichi

| Trừu tượng | PLC VC | Nguồn |
|---|---|---|
| `StatusWord` | Dữ liệu đọc bằng `MODRW` FC03/04 tùy model VC | `8d9225e42bea` tr.200–201 |
| `CommOK` | Watchdog và mã lỗi giao dịch MODRW | `8d9225e42bea` tr.201 |
| Các cờ bit | Chỉ giải mã sau khi biết vị trí bit từ manual VFD | Chưa có nguồn VFD |

```text
MODRW(Channel, Slave, Function, DriveStatusRegister, Count, Buffer);
ON_VALID_RESPONSE: StatusWord := BufferWord;
```

VC MODRW mô tả `S1` kênh, `S2` slave, `S3` function, `S4` địa chỉ, `S5` số phần tử, `D` vùng kết quả trong `8d9225e42bea` tr.200–201. **Cần manual biến tần Veichi – chưa có trong kho** cho địa chỉ/status bits.

## Inovance

| Trừu tượng | Easy320/MD800 | Nguồn |
|---|---|---|
| `StatusWord` | Driver đọc word trạng thái theo tài liệu MD800 | `40ed6fcc29a3` tr.39 chỉ xác nhận đường kết nối |
| `CommOK` | Poll watchdog qua GE20-485/CAN | `40ed6fcc29a3` tr.39 |
| Các cờ bit | Tra manual biến tần | Chưa có nguồn VFD |

```text
IF NewResponseValid THEN StatusWord := ReceivedStatusWord;
IF LinkTimeout THEN CommOK := FALSE;
```

Easy320 có thể nối MD800 bằng GE20-485/CAN (`40ed6fcc29a3` tr.39). **Cần manual biến tần Inovance – chưa có trong kho** cho giao thức, địa chỉ, status word, scaling và timeout. Mỗi scan driver phản ánh trạng thái cuối cùng và `CommOK`; xung hoàn tất giao dịch native không được coi là cờ trạng thái chạy liên tục.

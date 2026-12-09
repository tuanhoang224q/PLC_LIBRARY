# Adapter nối giao diện dốc tần số VFD

Mã bên dưới là pseudocode tích hợp. Giao diện ứng dụng `DrvRun`/`DrvRev`/`FreqRef` là mức, không phải giao dịch. `DrvFault`, `DrvRunning`, `FreqOut`, `CommOK` phải được đọc/chuẩn hóa theo nhịp poll. `FaultReset` chỉ phát native theo cạnh lên khi không chạy. Mỗi adapter phải bảo đảm watchdog tươi và ưu tiên STOP.

## Mitsubishi FR

| Giao diện | FX3U/FX5 và ý nghĩa | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev` | IVDR (FNC271) ghi lệnh vận hành, ví dụ mã `HFA` run command theo bảng FX5; bit chạy thực tế cần manual model FR | `42ccf0ec3a21` tr.689–690, `59d55abddfe3` tr.350 |
| `FreqRef` | IVDR với `HED` ghi set frequency RAM, phải xác nhận scale drive từng model | `59d55abddfe3` tr.350 |
| `DrvRunning`, `DrvFault` | IVCK (FNC270), đọc `H7A` status và `H74` lỗi; giải mã bit theo manual FR | `42ccf0ec3a21` tr.687–688, `59d55abddfe3` tr.349 |
| `FreqOut` | IVCK `H6F` output frequency/speed, scale theo manual FR | `59d55abddfe3` tr.349 |
| `FaultReset` | IVDR `HFD` reset drive khi có yêu cầu. Cần kiểm model và tình trạng dừng. | `59d55abddfe3` tr.350,353 |
| Chẩn đoán/cấu hình | IVRD (FNC272), IVWR (FNC273), IVBWR (FNC274), IVMC (FNC275) | `42ccf0ec3a21` tr.691–698 |

```text
EVERY application scan: cache DrvRun, FreqRef (0.01 Hz), FaultReset
ON native channel available: prioritize stop command if DrvRun=FALSE
ELSE send HFA run command or HED frequency command per configured schedule
ON fresh IVCK H7A/H74/H6F: decode status, update CommOK and feedback
ON error/stale watchdog: CommOK := FALSE
```

FX5 có `IVMC` ghi hai giá trị (run và frequency) và đọc hai dữ liệu đồng thời (`42ccf0ec3a21` tr.697; `59d55abddfe3` tr.351). FX5 `HED` ghi RAM, `HEE` ghi EEPROM; chọn RAM cho setpoint thay đổi liên tục để tránh ghi EEPROM (`59d55abddfe3` tr.350). Trang 350 còn yêu cầu `HFF=0` ngay trước ghi tần số trên một số model, và trang 349 yêu cầu thiết lập tương ứng khi đọc. Phải lấy manual FR cụ thể để xác định bit run, scale, tham số tăng/giảm tốc. **Chưa xác nhận được số tham số ramp FR từ các trang đã đọc**, nên không gán số tùy ý.

**Tốc độ cập nhật:** `59d55abddfe3` tr.351 xác nhận IVDR/IVCK/IVMC mỗi lệnh một trao đổi; tr.352 công thức `Tinv=T1+T2+T3` phụ thuộc scan, baud và thời gian kiểm dữ liệu. Trang 353 ghi HFA IVDR 15 ký tự, HED thuộc nhóm khác 17 ký tự, thời gian data check set frequency RAM <12 ms theo cấu hình được mô tả. Vì vậy **không có tần suất ghi tối đa cố định**; lập lịch native theo thời gian hoàn tất lệnh và watchdog. Một nhịp ramp 300 ms không bảo đảm IVDR hoàn tất trong 300 ms.

## Siemens G120

| Giao diện | PLC Siemens USS | Nguồn |
|---|---|---|
| `DrvRun` | S7-1200 `USS_Drive_Control.RUN`; SMART `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923–925, `e01b21f7169d` tr.580–581 |
| `DrvRev` | `DIR`; mẫu giữ chiều thuận, phải xác minh cực tính tại drive | `2858fe1bb0a9` tr.925, `e01b21f7169d` tr.581 |
| `FreqRef` | `SPEED_SP` REAL, cần chuyển từ 0.01 Hz sang đơn vị USS theo PLC/drive; SMART là phần trăm full speed | `2858fe1bb0a9` tr.924–925, `e01b21f7169d` tr.581 |
| `DrvRunning`, `DrvFault`, `FreqOut` | Status/Speed/Fault từ USS và chuẩn hóa về 0.01 Hz | `2858fe1bb0a9` tr.923–925, `e01b21f7169d` tr.580–581 |
| `CommOK` | giám sát `USS_Port_Scan`, timeout và bản tin trả về, không lấy từ RUN | `2858fe1bb0a9` tr.922–925,929 |
| `FaultReset` | `F_ACK` theo cạnh lên | `2858fe1bb0a9` tr.924, `e01b21f7169d` tr.580–581 |

```scl
// Pseudocode, tỉ lệ USS cần cấu hình theo drive.
SpeedSetpoint := INT_TO_REAL(FreqRef) * DriveUnitPerCentiHz;
USS_Drive_Control(RUN := DrvRun, F_ACK := ResetEdge,
                  DIR := ForwardDir, SPEED_SP := SpeedSetpoint);
// Gọi USS_Port_Scan theo hợp đồng thư viện để trao đổi dữ liệu.
```

`USS_Drive_Control` chỉ chuẩn bị dữ liệu phát và diễn giải phản hồi cũ; `USS_Port_Scan` mới truyền thật (`2858fe1bb0a9` tr.925). `USS_CTRL` SMART cũng đặt vào buffer và `Resp_R` chỉ lên một scan sau phản hồi (`e01b21f7169d` tr.580–581). Tốc độ poll do cổng, baud, số drive và cấu hình quyết định; không có thời gian chắc chắn từng scan. **Ramp-function generator bên trong G120 và tham số telegram PROFINET cần manual G120 – chưa có trong kho.** Khi dùng dốc PLC cần phối hợp dốc native để tránh cộng dồn độ trễ.

## Veichi

| Giao diện | PLC VC | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Lớp Modbus master dùng `MODRW` hoặc giao dịch serial, phải tra địa chỉ/control word/scale VFD | `8d9225e42bea` tr.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Poll status và watchdog; PLC VC hỗ trợ RTU master trên PORT1/PORT2 | `8d9225e42bea` tr.377–378 |

```text
IF serial_idle THEN send next configured write/read transaction END_IF
IF response_valid THEN normalize drive status and refresh watchdog END_IF
IF watchdog_expired THEN CommOK := FALSE END_IF
```

**Cần manual biến tần Veichi – chưa có trong kho** cho địa chỉ thanh ghi, control word, bit trạng thái, tỉ lệ Hz, reset và ramp. `veichi_vc_modbus.json` mô tả lệnh PLC, không thể thay manual drive. Không điền thanh ghi giả định.

## Inovance

| Giao diện | Easy320/MD800 | Nguồn |
|---|---|---|
| Run, chiều, setpoint và reset | Adapter giao thức MD800 trên GE20-485/CAN; cần manual drive | `40ed6fcc29a3` tr.39 |
| Running/fault/frequency/CommOK | Đọc phản hồi theo giao thức được xác minh, watchdog riêng | `40ed6fcc29a3` tr.39 |

```text
ON configured native bus update: convert held DrvRun and FreqRef to drive units
ON verified drive response: update DrvRunning, DrvFault, FreqOut, CommOK
ON timeout: CommOK := FALSE
```

`40ed6fcc29a3` tr.39 chỉ xác nhận Easy320 dùng GE20-485/CAN nối MD800. **Cần manual biến tần Inovance MD/MD800 – chưa có trong kho** cho control word, địa chỉ, scale, thời gian và tham số ramp. Không tự suy diễn giao thức hay địa chỉ.

## Hai tầng dốc và giới hạn

Dốc PLC bước 300 ms là thay đổi giá trị lệnh, trong khi drive có thể áp dụng dốc vật lý riêng. Nếu cả hai tầng đều giữ dốc đáng kể, thời gian tăng/giảm thực tế dài hơn dốc PLC dự kiến. Cấu hình ramp native, timeout stop và đặc tính dừng cần xác minh từ manual đúng model và phép thử sa bàn. Khi mất truyền thông/điều kiện khỏe, PLC hạ `DrvRun` ngay; hành vi coast thực tế phụ thuộc cấu hình điều khiển drive và phải được kiểm trên target.
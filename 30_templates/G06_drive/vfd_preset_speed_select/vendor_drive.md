# Nối driver biến tần – vfd_preset_speed_select

Ladder-IR gửi `DrvRun` mức, `DrvRev=FALSE`, `FreqRef` INT theo 0.01 Hz và `FaultReset` mức. Adapter đọc/chuẩn hoá `DrvRunning`, `DrvFault`, `FreqOut` 0.01 Hz, `CommOK` trước từng scan. Chu kỳ bus có thể chậm hơn một scan; giữ snapshot status hợp lệ gần nhất và đặt CommOK FALSE khi quá hạn theo watchdog cấu hình ở adapter. Lệnh tần số chỉ cập nhật theo chu kỳ hoặc khi thay đổi và phải kiểm ghi thành công. `FaultReset` yêu cầu edge detection tại adapter. Các bảng dưới đây mô tả chân nguồn và điểm phải kiểm trên model VFD cụ thể.

## Mitsubishi FR

| Giao diện | FX3U/FX5 FR – nối dự kiến | Bằng chứng |
|---|---|---|
| `FreqRef` | Đổi `INT / 100` thành Hz và mã hóa theo độ phân giải FR đã xác minh; `IVDR` với S2=`HED` ghi RAM, `HEE` ghi EEPROM. Không ghi EEPROM liên tục | `42ccf0ec3a21` tr.689–690 |
| `DrvRun` / `DrvRev` | Chuyển lệnh chạy/chiều vào `IVDR` S2=`HFA` theo encoding của đúng model FR. Dừng là thu hồi run | `42ccf0ec3a21` tr.690 |
| `DrvFault`, `DrvRunning`, `FreqOut` | `IVCK` monitor hoặc lệnh đọc tương ứng, cần xác minh code/trạng thái trên inverter | `59d55abddfe3` tr.343, 353 |
| `CommOK` | Trạng thái trao đổi/lỗi tại PLC, FX3U M8151/M8152 và D8152 ch1, sau khi lọc lỗi và timeout | `42ccf0ec3a21` tr.690 |
| `FaultReset` | `IVDR` S2=`HFD`, S3=`H9696` sau edge và khi không yêu cầu chạy, không mong phản hồi ngay | `42ccf0ec3a21` tr.690 |

FX3U `IVDR(S1,S2,S3,n)` dùng S1 station K0..K31, S2 mã lệnh, S3 giá trị, n kênh 1/2 (`42ccf0ec3a21` tr.689). Khi ghi tần số, manual ghi phải thực hiện `HFF=0` ngay trước IVDR và kiểm thiết lập link expansion (`42ccf0ec3a21` tr.690). FX5 hỗ trợ inverter communication qua RS-485 (`59d55abddfe3` tr.343). Lựa chọn model/firmware/cổng và mã dữ liệu tần số thực sự phải xác nhận. Ví dụ giả mã, không có encoding FR cố định:

```st
IF NewFrequency AND CommOK THEN
    IVDR(Station, HFF, 0, Channel);
    IVDR(Station, HED, EncodeFR(FreqRef), Channel);
END_IF;
IF RunChanged THEN IVDR(Station, HFA, EncodeRun(DrvRun, DrvRev), Channel); END_IF;
```

Hai cách thực hiện preset: **(a) đầu vào đa cấp** `RH/RM/RL` là phương án cần đối chiếu manual phần cứng FR và cấu hình chọn cấp của model đang lắp, **chưa xác minh nguồn kho cho chân và tổ hợp bit**, không cung cấp bảng bit. **(b) truyền thông** dùng HED RAM như trên để đổi trực tiếp `FreqRef` và xử lý ưu tiên ghi mới. `HEE` ghi EEPROM chỉ dùng khi có chủ đích lưu cấu hình. Adapter phải serialize ghi HFF/HED và lệnh chạy để tránh thứ tự không xác định, giữ `CommOK` FALSE khi lỗi bus. Chân completion M8029 và trạng thái M8151/M8152 có ý nghĩa FX3U, còn FX5 phải xác minh thiết bị trạng thái trong manual FX5. Không trộn IVDR với ADPRW/RS/RS2 trên cùng cổng FX3U (`42ccf0ec3a21` tr.690).

## Siemens G120

| Giao diện | USS S7-1200 / S7-200 SMART | Nguồn |
|---|---|---|
| `DrvRun` | `USS_Drive_Control.RUN` / `USS_CTRL.RUN` | `2858fe1bb0a9` tr.923, `e01b21f7169d` tr.580–581 |
| `DrvRev` | Với chiều thuận của mẫu, `DIR=TRUE` ở S7-1200 (khái niệm DIR thuận); kiểm lại với chiều và cực tính model. S7-200 SMART DIR cần kiểm cùng sign SPEED_SP | `2858fe1bb0a9` tr.924, `e01b21f7169d` tr.581 |
| `FreqRef` | `SPEED_SP` REAL %, tính `100.0 * (FreqRef / 100.0) / FreqBaseHz` với FreqBaseHz>0 | `2858fe1bb0a9` tr.924, `e01b21f7169d` tr.581 |
| `DrvRunning`, `DrvFault` | `RUN_EN`, `FAULT`; kiểm `INHIBIT`, lỗi `ERROR` và `STATUS` | `2858fe1bb0a9` tr.924 |
| `FreqOut` | `SPEED` % × `FreqBaseHz`, đổi sang INT 0.01 Hz sau kiểm dải | `2858fe1bb0a9` tr.924 |
| `CommOK` | `USS_Port_Scan` và nhận `NDR`/`ERROR` có giám sát tuổi status | `2858fe1bb0a9` tr.923–924 |
| `FaultReset` | Tạo cạnh trên `F_ACK`, chỉ khi RunRequest FALSE | `2858fe1bb0a9` tr.923, `e01b21f7169d` tr.581 |

Không có manual riêng cho G120 trong kho. Các chân USS là lớp PLC S7-1200/S7-200 SMART, còn cấu hình drive, `FreqBaseHz`, telegram PROFINET, địa chỉ và control word G120 **cần manual biến tần – chưa có trong kho**. `SPEED_SP` của S7-1200 là phần trăm tần số đã cấu hình, miền -200..200%. Adapter chỉ dùng `FreqBaseHz>0` và giới hạn phép đổi theo cấu hình, bỏ RUN khi mapping invalid. `OFF2`/`OFF3` là tín hiệu dừng bổ sung có ngữ nghĩa riêng; chọn mức bình thường theo cấu hình drive, ưu tiên yêu cầu stop của ứng dụng. Đoạn SCL minh họa:

```scl
IF FreqBaseHz > 0.0 THEN
    UsSpeedPercent := (INT_TO_REAL(FreqRef) / 100.0) * 100.0 / FreqBaseHz;
END_IF;
"USS_Drive_Control_DB"(RUN := DrvRun, OFF2 := Off2Healthy, OFF3 := Off3Healthy,
    F_ACK := ResetPulse, DIR := TRUE, DRIVE := DriveAddress,
    PZD_LEN := PzdLength, SPEED_SP := UsSpeedPercent,
    RUN_EN => RunFeedback, FAULT => FaultFeedback, SPEED => SpeedPercent);
```

USS_Drive_Control chuẩn bị buffer; `USS_Port_Scan` thực hiện giao tiếp, nên phải gọi đúng chu kỳ và chỉ lấy giá trị phản hồi khi nhận status mới (`2858fe1bb0a9` tr.923–925). S7-200 SMART `USS_CTRL` phải được enable liên tục, chỉ một instance mỗi drive, `Resp_R` lên một scan khi có đáp ứng (`e01b21f7169d` tr.580–581). Adapter giữ status qua những scan không có đáp ứng, timeout làm CommOK FALSE.

## Veichi

| Giao diện | PLC VC MODBUS | Nguồn |
|---|---|---|
| `FreqRef`, `DrvRun`, `DrvRev`, `FaultReset` | Adapter ánh xạ sang thanh ghi/coil sau khi có manual **biến tần Veichi**, chưa có trong kho | `8d9225e42bea` tr.200–201 (chỉ lệnh PLC) |
| `FreqOut`, `DrvRunning`, `DrvFault` | `MODRW` đọc dữ liệu nếu drive hỗ trợ, chuẩn hoá đơn vị và cờ | `8d9225e42bea` tr.201 |
| `CommOK` | Giao dịch RTU tốt và watchdog đầu cuối, làm sạch lỗi tại adapter | `8d9225e42bea` tr.200–201 |

PLC VC có `MODRW(S1,S2,S3,S4,S5,D)` với S1 channel, S2 slave, S3 function, S4 start address, S5 số phần tử, D buffer. Tr.201 xác nhận function hỗ trợ phụ thuộc model VC. Thanh ghi tần số, control word, tỉ lệ VFD Veichi **cần manual biến tần – chưa có trong kho**. Giả mã LAD:

```text
IF NewSetpoint AND VerifiedDriveMap THEN
    MODRW(Channel, Slave, SupportedWriteFunction, DriveFreqRegister, Count, EncodedFreqBuffer)
END_IF
IF PollDue THEN
    MODRW(Channel, Slave, SupportedReadFunction, DriveStatusRegister, Count, StatusBuffer)
END_IF
```

`MODRW` có thể hoạt động theo mức EN, adapter phải điều phối transaction, cập nhật phản hồi theo chu kỳ và tránh lặp ghi. Không gán sẵn mã function cho model VC khác nhau.

## Inovance

| Giao diện | Easy320 → MD800 | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Bộ chuyển đổi sang protocol/telegram MD800 phải thiết kế khi có manual VFD | `40ed6fcc29a3` tr.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK` | Adapter đọc trạng thái và watchdog, scale theo dữ liệu do manual VFD định nghĩa | `40ed6fcc29a3` tr.39 |

Manual Easy320 ghi nhận kết nối MD800 qua thẻ mở rộng GE20-485 và mạng CAN (`40ed6fcc29a3` tr.39). Không có thông tin địa chỉ thanh ghi, control word, frame hoặc hệ số tần số MD/MD800. **Cần manual biến tần – chưa có trong kho** trước khi kết nối. Đoạn ST mô tả ranh giới:

```st
IF AdapterConfigured AND CommOK THEN
    DesiredRun := DrvRun;
    DesiredFreqCentihz := FreqRef;
    ResetEdge := FaultReset AND NOT PreviousReset;
END_IF;
PreviousReset := FaultReset;
```

Với cả bốn hãng, không coi phát lệnh là đã thực thi. Hợp đồng ứng dụng không có Done/Error, nên adapter chịu trách nhiệm phản hồi, retry, timeout, thứ tự lệnh và chống gửi lặp. Chỉ mô phỏng sa bàn, không dùng cho tải thật khi chưa xác minh toàn bộ tầng driver.

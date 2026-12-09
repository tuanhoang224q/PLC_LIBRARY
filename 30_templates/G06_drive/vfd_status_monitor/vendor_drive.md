# Adapter biến tần theo hãng

Tất cả ví dụ dưới đây là **pseudocode tầng adapter**. Adapter nhận lệnh mỗi scan và trả trạng thái đã xác thực, có watchdog và cập nhật ảnh theo chu kỳ 100 ms trong sa bàn. Lệnh truyền thông bất đồng bộ, không chặn vòng scan. Lệnh RUN/STOP và setpoint là giá trị mức, còn reset được bắt cạnh, đưa vào hàng đợi và chỉ phát khi DrvRun FALSE. Không tự bật lại Run sau link lỗi.

## Mitsubishi FR
| Tín hiệu trừu tượng | FX3U/FX5, tác vụ adapter | Nguồn |
|---|---|---|
| `DrvRun` / `DrvRev` | IVDR FNC271 (FX3U), mã `HFA` Run command, cấu hình hướng và STOP theo manual FR chính xác | `42ccf0ec3a21` tr.689–690, `59d55abddfe3` tr.350 |
| `FreqRef` 0.01 Hz | IVDR `HED` ghi set frequency RAM. Trước đó dùng `HFF=0` theo tài liệu; quy đổi giá trị theo manual FR | `59d55abddfe3` tr.350 |
| `FaultReset` | IVDR `HFD` (reset inverter, s3=`H9696`) hoặc cơ chế xác nhận fault riêng đã kiểm | `59d55abddfe3` tr.350 |
| `DrvRunning`, `DrvFault` | IVCK FNC270 mã `H7A` status, `H74` error; diễn giải bit bằng manual FR | `42ccf0ec3a21` tr.687–688, `59d55abddfe3` tr.349 |
| `FreqOut`, `CurrentOut` | IVCK `H6F` frequency và `H70` current; chuẩn hoá sang 0.01 Hz / 0.01 A | `59d55abddfe3` tr.349 |
| Tham số inverter | IVRD FNC272 đọc parameter, IVWR FNC273 ghi, IVBWR FNC274 ghi nhóm; không dùng IVRD để đọc mã monitor H6F | `42ccf0ec3a21` tr.691–696 |
| Trao đổi kết hợp | IVMC FNC275 gửi command/frequency và đọc status/frequency trong một tác vụ | `42ccf0ec3a21` tr.697–698 |

```st
IF DrvRun AND CommOK THEN
    QueueWrite(HFA, EncodeRunDirection(DrvRev));
ELSE
    QueueWrite(HFA, EncodeStop());
END_IF;
QueueWrite(HED, EncodeFrequency(FreqRef));
PollMonitor(H6F); PollMonitor(H70); PollMonitor(H74); PollMonitor(H7A);
(* EncodeRunDirection, EncodeStop, EncodeFrequency phụ thuộc manual FR model. *)
```

FX3U `IVDR(S1,S2,S3,n)`, `IVCK(S1,S2,D,n)`, `IVRD(S1,S2,D,n)` theo nguồn trên. FX5 có họ lệnh tương ứng (`31932c6bc71b` tr.1101–1105). Driver phải chờ hoàn tất, kiểm lỗi và bảo đảm ảnh tươi trước CommOK. `59d55abddfe3` tr.351–353 xác nhận IVCK/IVDR một vòng trao đổi, IVRD hai hoặc ba vòng và HFD không trả lời ngay; reset có thể mất khoảng 2.2 s. Cổng dùng lệnh IVCK–IVMC không trộn RS/RS2/ADPRW trên cùng cổng (`42ccf0ec3a21` tr.692). Bảng mã HFA/HED không cung cấp giá trị control bit/scale cho mọi model, cần manual FR cụ thể.

## Siemens G120
| Tín hiệu trừu tượng | PLC USS | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev` | S7-1200 `USS_Drive_Control.RUN`, `DIR` (kiểm chiều và dấu SPEED_SP) | `2858fe1bb0a9` tr.923–925 |
| `FreqRef` | `SPEED_SP` REAL tính bằng % tần số cấu hình, adapter chuyển từ Hz sang % | `2858fe1bb0a9` tr.923–924 |
| `FaultReset` | `F_ACK` cạnh xác nhận lỗi | `2858fe1bb0a9` tr.923–924 |
| `DrvRunning`, `DrvFault` | `RUN_EN`, `FAULT`, `INHIBIT`, `STATUS1` sau bản tin hợp lệ | `2858fe1bb0a9` tr.923–925 |
| `FreqOut`, `CurrentOut` | `SPEED` là phản hồi tốc độ; dòng cần telegram/parameter được xác minh riêng | `2858fe1bb0a9` tr.923–925 |
| S7-200 SMART | `USS_CTRL.RUN`, `DIR`, `Speed_SP`, `F_ACK`, `Run_EN`, `Fault`, `Speed`; `Resp_R` báo phản hồi một scan | `e01b21f7169d` tr.580–581 |

```scl
USS_Drive_Control_DB(RUN := DrvRun, DIR := NOT DrvRev,
    F_ACK := FaultReset, SPEED_SP := HzToConfiguredPercent(FreqRef),
    DRIVE := DriveId, PZD_LEN := ConfiguredPzdLength);
(* USS_Port_Scan thực hiện truyền; đọc ảnh phản hồi hợp lệ để gán CommOK. *)
```

S7-1200 `USS_Drive_Control` chỉ cấu hình buffer, `USS_Port_Scan` mới trao đổi; phản hồi có thể từ chu kỳ trước (`2858fe1bb0a9` tr.925). `USS_CTRL` trên S7-200 SMART chỉ một instance/drive (`e01b21f7169d` tr.580). G120 chưa có manual drive trong kho. Các bit telegram PROFINET, scaling, địa chỉ tham số G120 **cần manual biến tần – chưa có trong kho**.

## Veichi
| Tín hiệu trừu tượng | PLC VC MODRW / Modbus | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Ghi register/coil qua `MODRW` khi đã có bảng mapping VFD; ưu tiên stop trong queue | `8d9225e42bea` tr.200–201 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CurrentOut`, `CommOK` | Đọc FC03/04 nếu PLC/model hỗ trợ, chuẩn hoá giá trị và timeout | `8d9225e42bea` tr.201,377 |

```text
MODRW(channel, slave, function, drive_register_from_manual, count, buffer)
IF timeout_or_invalid_response THEN CommOK := FALSE;
```

VC1S/VC1L hỗ trợ 03/04/06/16, VC2/3/5 có tập lệnh khác (`8d9225e42bea` tr.201); chọn theo PLC cụ thể. **Thanh ghi, control word, bit chiều, tỉ lệ tần số biến tần Veichi cần manual biến tần – chưa có trong kho.**

## Inovance
| Tín hiệu trừu tượng | Adapter MD/MD800 | Nguồn |
|---|---|---|
| `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset` | Encoder khung truyền / word theo manual MD/MD800 | `40ed6fcc29a3` tr.39 |
| `DrvRunning`, `DrvFault`, `FreqOut`, `CurrentOut`, `CommOK` | Decoder phản hồi + watchdog và scale | `40ed6fcc29a3` tr.39 |

```text
IF new_status_frame_valid THEN UpdateNormalizedInputs();
IF link_timeout THEN CommOK := FALSE;
```

Easy320 kết nối MD800 qua GE20-485 và CAN theo `40ed6fcc29a3` tr.39. **Thanh ghi, control word, bit và scale của MD/MD800 cần manual biến tần – chưa có trong kho.**

# 1\. Template chuẩn

**Canonical Template ID** là pump\_duty\_standby.

Vị trí trong repository

30\_templates/G08\_system/pump\_duty\_standby/

Template có cấu hình

| Thuộc tính | Giá trị |
| --- | --- |
| Schema | Ladder-IR 1.1 |
| Profile | analog\_v1 |
| Startup | cold\_nonretentive |
| Scan execution | top\_to\_bottom\_immediate |
| PLC native | Mitsubishi FX3U |
| Số bơm | 2 |
| Trạng thái kiểm chứng | software\_checked |

### Các file liên quan

| File | Chức năng |
| --- | --- |
| program.ladder.json | Nguồn chương trình chuẩn, Ladder-IR |
| program.fx3u.il | Mitsubishi FX3U Instruction List |
| program.st | CODESYS Standard ST |
| program.plcopen.xml | PLCopen XML |
| siemens\_lad.md | Siemens LAD |
| README.md | Mô tả chức năng và I/O |
| vendor\_system.md | Hướng dẫn porting |
| testcases.json | Test cases |

program.ladder.json là nguồn chuẩn. Các bản ST, FX3U IL và PLCopen XML được sinh từ nguồn này.

* * *

# 2\. Mitsubishi FX3U – I/O Mapping

## Digital Inputs

| Signal | FX3U | Chức năng |
| --- | --- | --- |
| DemandRun | X000 | Yêu cầu chạy |
| HighDemand | X001 | Nhu cầu cao |
| StopOK | X002 | Điều kiện cho phép chạy |
| Fault1 | X003 | Lỗi bơm 1 |
| Fault2 | X004 | Lỗi bơm 2 |
| Running1 | X005 | Feedback chạy bơm 1 |
| Running2 | X006 | Feedback chạy bơm 2 |
| Reset | X007 | Reset lỗi |
| Pref1 | X010 | Ưu tiên bơm 1 |
| Pref2 | X011 | Ưu tiên bơm 2 |

## Digital Outputs

| Signal | FX3U | Chức năng |
| --- | --- | --- |
| Pump1Cmd | Y000 | Lệnh chạy bơm 1 |
| Pump2Cmd | Y001 | Lệnh chạy bơm 2 |
| Alarm1 | Y002 | Báo lỗi bơm 1 |
| Alarm2 | Y003 | Báo lỗi bơm 2 |
| AllPumpsFailed | Y004 | Cả hai bơm lỗi |
| PrefConflict | Y005 | Xung đột lựa chọn ưu tiên |

**Lưu ý địa chỉ Mitsubishi**

- X/Y sử dụng hệ bát phân.
- M/T sử dụng số thứ tự thập phân.
- Dải X/Y thực tế phụ thuộc CPU và cấu hình I/O.

Nguồn 42ccf0ec3a21, pp. 90, 95.

## Internal Relay

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| M0 | StaggerHold | Giữ khoảng cách khởi động |
| M1 | StaggerGap | Khoảng nghỉ reset timer |
| M2 | StartReady | Cho phép khởi động |
| M3 | ResetRise | Phát hiện cạnh lên Reset |
| M4 | Lock1 | Khóa lỗi bơm 1 |
| M5 | Lock2 | Khóa lỗi bơm 2 |
| M6 | DemandRise | Cạnh lên DemandRun |
| M7 | NewCycle | Chu kỳ mới |
| M8 | AutoNewCycle | Chu kỳ Auto mới |
| M9 | RequestActive | Trạng thái yêu cầu chạy |
| M10 | ActiveDuty2 | Bơm 2 đang là duty |
| M11 | NextDuty2 | Lựa chọn duty tiếp theo |
| M12 | Desired1 | Yêu cầu chạy bơm 1 |
| M13 | Desired2 | Yêu cầu chạy bơm 2 |
| M14 | Pump1NewStart | Cạnh lên lệnh bơm 1 |
| M15 | Pump2NewStart | Cạnh lên lệnh bơm 2 |
| M16 | PrevPump1Cmd | Trạng thái lệnh trước của bơm 1 |
| M17 | PrevPump2Cmd | Trạng thái lệnh trước của bơm 2 |
| M18 | PrevDemand | DemandRun scan trước |
| M19 | PrevReset | Reset scan trước |

FX3U có M0–M499 thuộc nhóm general relay. Vùng này mặc định không lưu trạng thái nhưng có thể thay đổi bằng parameter thành vùng latch.

Vì template yêu cầu cold non-retentive, cần kiểm tra cấu hình M0–M19 trong project thực tế.

Nguồn 42ccf0ec3a21, pp. 90, 95–96.

* * *

# 3\. Timer Mapping

Template sử dụng ba timer.

| Timer | Biến | Preset | Chức năng |
| --- | --- | --- | --- |
| T0 | Feedback1Timer | K30 | Timeout feedback bơm 1 |
| T1 | Feedback2Timer | K30 | Timeout feedback bơm 2 |
| T2 | StaggerTimer | K50 | Giãn cách khởi động |

FX3U quy định T0–T191 là timer 100 ms.

Do đó

- K30 = 3.000 ms.
- K50 = 5.000 ms.

Cả ba timer đều thuộc loại general timer. Khi timer coil OFF, timer được reset.

Timer contact được cập nhật khi thực thi timer coil. Thứ tự rung và scan time ảnh hưởng đến thời điểm xuất hiện tín hiệu timeout.

Nguồn 42ccf0ec3a21, pp. 90, 100–103.

* * *

# 4\. Nguyên lý hoạt động

## 4.1. Automatic Duty Alternation

Khi khởi động lạnh:

- NextDuty2 = FALSE.
- Chu kỳ Auto đầu tiên chọn P1.
- Chu kỳ Auto tiếp theo chọn P2.
- Tiếp tục luân phiên P1 → P2 → P1.

Logic sử dụng M11 NextDuty2.

M11 chỉ thay đổi khi xuất hiện AutoNewCycle.

Hai tín hiệu ưu tiên hoạt động như sau.

| Pref1 | Pref2 | Kết quả |
| --- | --- | --- |
| 0 | 0 | Automatic alternation |
| 1 | 0 | P1 làm duty |
| 0 | 1 | P2 làm duty |
| 1 | 1 | PrefConflict, hủy chu kỳ |

Chọn Pref không làm thay đổi lượt luân phiên Auto.

## 4.2. High Demand

Khi HighDemand = TRUE

1. Bơm duty được khởi động trước.
2. Bơm còn lại được khởi động sau tối thiểu 5 giây.
3. Cả hai bơm có thể chạy đồng thời.
4. Khi HighDemand trở về FALSE, bơm bổ sung dừng.

## 4.3. Feedback Timeout

Hai timer giám sát độc lập.

Điều kiện chạy timer P1

Pump1Cmd AND NOT Running1

Điều kiện chạy timer P2

Pump2Cmd AND NOT Running2

Nếu sau 3 giây chưa có feedback:

- T0 hoặc T1 bật.
- Lock tương ứng được SET.
- Alarm tương ứng bật.
- Lệnh chạy bơm lỗi bị ngắt.

## 4.4. Fault Lockout và Failover

Nếu P1 gặp lỗi:

- M4 được SET.
- Y002 bật.
- Y000 bị ngắt.
- Nếu P2 còn khỏe, ActiveDuty2 chuyển sang TRUE.

Nếu P2 gặp lỗi:

- M5 được SET.
- Y003 bật.
- Y001 bị ngắt.
- Nếu P1 còn khỏe, ActiveDuty2 chuyển sang FALSE.

Nếu cả hai bị khóa lỗi:

AllPumpsFailed = Lock1 AND Lock2

Lưu ý quan trọng về failover.

Quyền duty chuyển ngay khi phát hiện lỗi. Tuy nhiên, lệnh khởi động bơm standby vẫn phải tuân thủ khoảng giãn khởi động 5 giây nếu timer T2 đang hoạt động.

## 4.5. Edge-qualified Reset

Reset sử dụng cạnh lên.

Điều kiện xóa Lock1

- Có cạnh lên Reset.
- Fault1 = FALSE.
- Feedback1Timer.Q = FALSE.

Lock2 có logic tương tự.

Nếu giữ Reset liên tục trong lúc Fault xuất hiện, sau đó Fault biến mất thì hệ thống không tự reset.

Phải tạo một cạnh lên Reset mới.

## 4.6. Stop Behavior

Các điều kiện hủy chu kỳ

- DemandRun = FALSE.
- StopOK = FALSE.
- Pref1 và Pref2 đồng thời TRUE.

Sau khi điều kiện chặn được giải quyết, DemandRun phải trải qua OFF rồi ON để tạo chu kỳ mới.

Việc chỉ khôi phục StopOK không tự khởi động lại hệ thống.

StopOK = FALSE luôn ngắt cả hai lệnh chạy.

## 4.7. Start Staggering

Mỗi cạnh lên mới của Pump1Cmd hoặc Pump2Cmd đều kích hoạt T2.

Quy tắc

- Không có hai lệnh khởi động mới trong cùng scan.
- Bơm tiếp theo phải đợi T2 hoàn thành.
- M1 StaggerGap tạo một scan để reset timer.
- Thời gian thực tế có thể dài hơn 5 giây một vài scan.

Mô phỏng trong template sử dụng scan 100 ms.

* * *

# 5\. IEC 61131-3 TON Interface

Theo nguồn IEC, interface tiêu chuẩn của TON gồm

| Pin | Kiểu dữ liệu | Hướng | Chức năng |
| --- | --- | --- | --- |
| IN | BOOL | Input | Điều kiện kích hoạt |
| PT | TIME | Input | Thời gian đặt |
| Q | BOOL | Output | Timer hoàn thành |
| ET | TIME | Output | Thời gian đã trôi qua |

Nguồn 63b123cc9026, pp. 40–41.

### ET có được sử dụng trong template không?

Không.

Trong program.st, các instance được khai báo

```
Feedback1Timer : TON;
Feedback2Timer : TON;
StaggerTimer : TON;
```

Ví dụ gọi timer

```
Feedback1Timer(
    IN := (Pump1Cmd AND NOT Running1),
    PT := T#3000ms
);
```

Chương trình sử dụng

```
Feedback1Timer.Q
```

Không có truy cập Feedback1Timer.ET.

Tương tự với hai timer còn lại.

Như vậy, ET là output có sẵn của IEC TON nhưng template không sử dụng.

Trong FX3U IL, chương trình sử dụng timer device T0, T1, T2 và timer contact. Không có chân ET theo interface IEC.

* * *

# 6\. Cross-vendor Porting

## 6.1. Mitsubishi FX5

FX5 có các timer instruction

| Instruction | Time base |
| --- | --- |
| OUT T | 100 ms |
| OUTH T | 10 ms |
| OUTHS T | 1 ms |

FX5 cũng phân biệt

- T là timer thông thường, reset khi coil OFF.
- ST là retentive timer, giữ current value khi coil OFF.

Timer coil cần được thực thi mỗi scan khi đang hoạt động. Không khai báo cùng một timer coil nhiều lần trong một scan.

Nguồn 6ea6d6739f2f, pp. 62–65.

### Retention

Dải M latch phụ thuộc model.

| Model | M latch range |
| --- | --- |
| FX5S | M384–M1999 |
| FX5UJ | M384–M7679 |
| FX5U/FX5UC | M500–M7679 |

Label có thể sử dụng thuộc tính RETAIN.

Nguồn 6ea6d6739f2f, pp. 129–131.

Khi porting:

- Dựng lại logic bằng tag trong GX Works3.
- Chọn timer instruction phù hợp.
- Kiểm tra time base.
- Kiểm tra latch configuration.
- Ánh xạ lại I/O theo CPU và module thực tế.

Chưa có bảng ánh xạ địa chỉ trực tiếp FX3U sang từng model FX5 được xác nhận trong nguồn đã đọc.

## 6.2. Siemens S7-1200

Sử dụng symbolic PLC tags cho I/O và internal state.

Ví dụ địa chỉ

| Vùng | Bit | Byte/Word/DWord |
| --- | --- | --- |
| Input | I0.1 | IB4, IW5, ID12 |
| Output | Q1.1 | QB5, QW10, QD40 |
| Memory | M26.7 | MB20, MW30, MD50 |
| Data Block | DB1.DBX2.3 | DB1.DBB4, DB10.DBW2 |

Trong SCL, absolute address cần tiền tố %.

:P được dùng cho truy cập I/O vật lý trực tiếp khi CPU/module hỗ trợ.

Nguồn 2858fe1bb0a9, pp. 87–91.

### Timer

S7-1200 hỗ trợ IEC timers.

Manual mô tả

- Timer type IEC.
- Storage dạng structure trong DB.
- Mỗi timer sử dụng 16 bytes.
- Số lượng phụ thuộc bộ nhớ khả dụng.

Nguồn 2858fe1bb0a9, pp. 27–28.

Có thể triển khai ba timer instance cho feedback và staggering.

### Retention

M memory, FB tags và DB tags có thể cấu hình Retain.

Các biến lưu trạng thái cạnh như PrevDemand, PrevReset, PrevPump1Cmd, PrevPump2Cmd cần được giữ giữa các scan và khởi tạo theo cold-start requirement.

Nguồn 2858fe1bb0a9, pp. 82, 87–88.

Cần kiểm tra cú pháp timer instance, DB và cấu hình retention trong đúng phiên bản TIA Portal và CPU đích.

## 6.3. CODESYS / IEC

File tham khảo là program.st.

Đặc điểm

- Sử dụng symbolic I/O.
- Sử dụng ba TON instances.
- Sử dụng IN, PT, Q.
- Không sử dụng ET.
- Các biến trạng thái được khởi tạo FALSE.

Mỗi instance TON cần được gọi một lần trong mỗi scan.

Cần xác minh trên runtime thực tế

- Physical I/O mapping.
- Task cycle.
- Variable retention.
- Startup initialization.
- Phiên bản thư viện IEC.

Nguồn interface IEC 63b123cc9026, pp. 40–41.

* * *

# 7\. Kiểm chứng và giới hạn

Template hiện được đánh dấu software\_checked.

Đã có mô phỏng và kiểm tra các bản export.

Chưa có bằng chứng về:

- Import/build thành công trên GX Works.
- Compile trên TIA Portal.
- Compile trên CODESYS target cụ thể.
- Chạy thử trên PLC vật lý.

Ngoài ra, mẫu chưa triển khai PID điều khiển áp suất/mức, phát hiện contactor bị dính hoặc đo dòng khởi động.

E-Stop, overload và dry-run protection cần được triển khai bằng mạch bảo vệ phần cứng độc lập.

### Giới hạn truy xuất tài liệu

MCP list\_sources gặp lỗi nội bộ KeyError: 'groups'.

MCP search\_manual không thực hiện được vì 60\_index/library.db không tồn tại trong workspace.

Vì vậy, phần tra cứu sử dụng các bản processed text và page marker theo cơ chế fallback. Claude vẫn cần thực hiện bước FTS khi index khả dụng.

* * *

# 8\. Source References

| doc\_id | Tài liệu | PDF pages |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 90, 95–96, 100–103, 413–414 |
| 31932c6bc71b | Mitsubishi FX5 Programming Manual | 55–56 |
| 6ea6d6739f2f | Mitsubishi FX5 Programming Manual | 62–65, 129–131 |
| 2858fe1bb0a9 | Siemens S7-1200 System Manual V4.6 | 27–28, 82, 87–91 |
| 63b123cc9026 | IEC 61131-3 Standard | 40–41 |

**Kết luận:** Template pump\_duty\_standby là mẫu điều khiển hai bơm có Automatic Alternation, Preference Selection, High Demand, Feedback Timeout, Fault Lockout, Failover, Edge-qualified Reset và Start Staggering. Nguồn triển khai chuẩn là program.ladder.json, bản Mitsubishi FX3U nằm trong program.fx3u.il.
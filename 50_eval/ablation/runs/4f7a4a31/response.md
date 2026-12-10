# Kết quả T2 – Mitsubishi FX3U Pump Duty/Standby

## 1\. Template chuẩn

- **Canonical template ID** pump\_duty\_standby
- Group G08\_system
- Đường dẫn 30\_templates/G08\_system/pump\_duty\_standby/

Các file liên quan:

| File | Chức năng |
| --- | --- |
| program.ladder.json | Nguồn chỉnh sửa chính thức, Ladder IR 1.1 |
| program.fx3u.il | Mitsubishi FX3U Instruction List |
| program.st | Structured Text tham khảo IEC |
| program.plcopen.xml | PLCopen XML |
| siemens\_lad.md | Mô tả Ladder cho Siemens |
| vendor\_system.md | Hướng dẫn porting giữa các hãng |
| testcases.json | Bộ test và safety invariants |
| README.md | Mô tả chức năng và I/O |

program.ladder.json là nguồn duy nhất để chỉnh sửa. Các file export cần được tạo lại từ file này.

Template registry chưa xác minh được vì MCP get\_template gặp lỗi thiếu tracking/templates\_done.csv.

## 2\. Mitsubishi FX3U – I/O mapping

### Digital Inputs

| Signal | FX3U | Ý nghĩa |
| --- | --- | --- |
| DemandRun | X000 | Yêu cầu chạy |
| HighDemand | X001 | Nhu cầu cao |
| StopOK | X002 | Điều kiện cho phép chạy |
| Fault1 | X003 | Lỗi bơm 1 |
| Fault2 | X004 | Lỗi bơm 2 |
| Running1 | X005 | Feedback bơm 1 |
| Running2 | X006 | Feedback bơm 2 |
| Reset | X007 | Reset lỗi |
| Pref1 | X010 | Ưu tiên bơm 1 |
| Pref2 | X011 | Ưu tiên bơm 2 |

### Digital Outputs

| Signal | FX3U | Ý nghĩa |
| --- | --- | --- |
| Pump1Cmd | Y000 | Chạy bơm 1 |
| Pump2Cmd | Y001 | Chạy bơm 2 |
| Alarm1 | Y002 | Báo lỗi bơm 1 |
| Alarm2 | Y003 | Báo lỗi bơm 2 |
| AllPumpsFailed | Y004 | Cả hai bơm lỗi |
| PrefConflict | Y005 | Hai tín hiệu ưu tiên xung đột |

### Internal M mapping

| Address | Variable |
| --- | --- |
| M0 | StaggerHold |
| M1 | StaggerGap |
| M2 | StartReady |
| M3 | ResetRise |
| M4 | Lock1 |
| M5 | Lock2 |
| M6 | DemandRise |
| M7 | NewCycle |
| M8 | AutoNewCycle |
| M9 | RequestActive |
| M10 | ActiveDuty2 |
| M11 | NextDuty2 |
| M12 | Desired1 |
| M13 | Desired2 |
| M14 | Pump1NewStart |
| M15 | Pump2NewStart |
| M16 | PrevPump1Cmd |
| M17 | PrevPump2Cmd |
| M18 | PrevDemand |
| M19 | PrevReset |

**Lưu ý FX3U**

- X/Y sử dụng địa chỉ cơ số 8.
- M sử dụng địa chỉ cơ số 10.
- M0–M19 phải được cấu hình non-retentive để đáp ứng cold-start contract.
- FX3U có vùng M và T với cấu hình retention cần kiểm tra trong project thực tế.

Nguồn 42ccf0ec3a21, pp. 90–96.

## 3\. Timer mapping

| Timer | Address | Preset | Chức năng |
| --- | --- | --- | --- |
| Feedback1Timer | T0 | K30 | Timeout feedback P1 |
| Feedback2Timer | T1 | K30 | Timeout feedback P2 |
| StaggerTimer | T2 | K50 | Giãn thời gian khởi động |

FX3U T0–T191 sử dụng timer cơ sở 100 ms.

Do đó:

- T0 K30 = 3 giây.
- T1 K30 = 3 giây.
- T2 K50 = 5 giây.

Nguồn 42ccf0ec3a21, pp. 90, 100–103.

## 4\. Nguyên lý hoạt động

### 4.1. Automatic duty alternation

Khi khởi động lạnh:

1. Chu kỳ hợp lệ đầu tiên chọn P1.
2. Chu kỳ hợp lệ tiếp theo chọn P2.
3. Chu kỳ tiếp theo quay lại P1.

Chỉ chu kỳ có DemandRun rising edge, StopOK=TRUE và không có PrefConflict mới được chấp nhận.

Pref1 hoặc Pref2 có thể ghi đè lựa chọn duty của chu kỳ hiện tại.

Chu kỳ chạy bằng Pref không làm thay đổi lượt Auto.

### 4.2. Preference inputs

| Pref1 | Pref2 | Kết quả |
| --- | --- | --- |
| FALSE | FALSE | Auto alternation |
| TRUE | FALSE | P1 duty |
| FALSE | TRUE | P2 duty |
| TRUE | TRUE | PrefConflict, khóa cả hai bơm |

### 4.3. HighDemand

Khi HighDemand=FALSE, chỉ bơm duty chạy.

Khi HighDemand=TRUE:

- Bơm duty được khởi động trước.
- Bơm thứ hai khởi động sau khoảng giãn 5 giây.
- Giảm HighDemand sẽ dừng bơm bổ sung.
- Nếu duty bị lỗi, standby được chọn ngay nhưng vẫn phải chờ hết khoảng giãn khởi động.

### 4.4. Feedback timeout

Mỗi bơm có một timer độc lập.

Ví dụ P1:

Pump1Cmd = TRUE AND Running1 = FALSE

Nếu điều kiện duy trì 3 giây:

- T0 đạt preset.
- Lock1 được chốt.
- Alarm1 bật.
- Pump1Cmd bị loại bỏ.
- P2 được chuyển thành duty nếu còn khỏe.

Logic tương tự áp dụng cho P2.

### 4.5. Fault lockout và failover

Fault1=TRUE hoặc Feedback1Timer.Q=TRUE sẽ khóa P1.

Fault2=TRUE hoặc Feedback2Timer.Q=TRUE sẽ khóa P2.

Các điều kiện:

- Lockout được giữ cho tới khi Reset hợp lệ.
- Bơm lỗi không được khởi động trong HighDemand.
- Nếu còn một bơm khỏe, quyền duty chuyển sang bơm đó ngay scan phát hiện lỗi.
- AllPumpsFailed = Lock1 AND Lock2.

### 4.6. Edge-qualified Reset

Reset sử dụng cạnh lên:

ResetRise = Reset AND NOT PrevReset

Chỉ xóa Lock khi:

- Có Reset rising edge mới.
- Fault tương ứng đã hết.
- Feedback timeout tương ứng không còn active.

Giữ Reset liên tục trong lúc Fault xảy ra rồi biến mất không thể xóa Lock.

### 4.7. Stop behavior

Các điều kiện hủy chu kỳ:

- DemandRun=FALSE
- StopOK=FALSE
- PrefConflict=TRUE

Cả hai đầu ra bơm đều OFF.

Sau khi điều kiện dừng được giải phóng, cần hạ rồi nâng lại DemandRun để bắt đầu chu kỳ mới.

### 4.8. Start staggering

StaggerTimer sử dụng preset 5000 ms.

Mỗi cạnh lên mới của Pump1Cmd hoặc Pump2Cmd kích hoạt khoảng giãn chung.

Mẫu dành một scan để reset timer sau khi Q=TRUE. Vì vậy khoảng thời gian thực tế có thể dài hơn 5 giây một vài scan.

Giả định mô phỏng là scan 100 ms.

## 5\. IEC TON interface

Nguồn IEC 61131-3 định nghĩa TON với bốn operand:

| Operand | Type | Direction | Ý nghĩa |
| --- | --- | --- | --- |
| IN | BOOL | Input | Tín hiệu kích hoạt |
| PT | TIME | Input | Thời gian đặt |
| Q | BOOL | Output | Báo hết thời gian |
| ET | TIME | Output | Thời gian đã đếm |

Nguồn 63b123cc9026, pp. 40–41.

### TON trong template

Có ba instance:

```
Feedback1Timer(IN := (Pump1Cmd AND NOT Running1), PT := T#3000ms);

Feedback2Timer(IN := (Pump2Cmd AND NOT Running2), PT := T#3000ms);

StaggerTimer(IN := StaggerHold, PT := T#5000ms);
```

**Phân biệt ET và Q**

- ET là output hợp lệ của IEC TON.
- PLCopen XML khai báo cả Q và ET.
- Sample thực tế sử dụng Q để quyết định timeout và stagger.
- ET không được sử dụng trong logic điều khiển của program.st hoặc các network Siemens.

Không nên nhầm việc khai báo ET trong interface với việc chương trình thực sự sử dụng ET.

## 6\. Cross-vendor porting

### Mitsubishi FX5

Nguồn 31932c6bc71b.

| Instruction | Chức năng | PDF pages |
| --- | --- | --- |
| OUT | Ghi kết quả logic | 55–56 |
| OUT T | Timer 100 ms | 138–140 |
| OUTH T | Timer 10 ms | 138–140 |
| OUTHS T | Timer 1 ms | 138–140 |
| SET/RST | Set/reset device | 55–56, 149–150 |

FX5 có timer thường và timer tích lũy.

OUT T khi coil OFF sẽ reset current value và NO contact.

OUT ST giữ giá trị khi coil OFF và cần RST để xóa.

Phạm vi tài liệu gồm FX5S/FX5UJ/FX5U/FX5UC.

Porting cần kiểm tra:

- GX Works3 project.
- CPU model.
- Device mapping.
- Timer configuration.
- Retention settings.

Không sử dụng nguyên địa chỉ FX3U khi chưa xác minh FX5 target.

Trạng thái source\_checked. Chưa compile GX Works3 hoặc hardware tested.

### Siemens S7-1200

Nguồn 2858fe1bb0a9.

| Thành phần | Cách triển khai |
| --- | --- |
| Inputs | PLC tags I |
| Outputs | PLC tags Q |
| Internal states | M hoặc DB |
| Lock1/Lock2 | BOOL |
| Previous states | BOOL |
| Feedback timeout | TON instance |
| Start stagger | TON instance |

Ba timer instance:

- Feedback1Timer
- Feedback2Timer
- StaggerTimer

PT tương ứng T#3000ms và T#5000ms.

Các bit previous-state cần duy trì giữa các scan và khởi tạo theo cold-start contract.

I/Q phụ thuộc CPU, module và TIA Portal Device Configuration.

Nguồn bộ nhớ M, FB, DB và retention 2858fe1bb0a9, pp. 81–95.

Process image 2858fe1bb0a9, pp. 25–28.

File siemens\_lad.md là mô tả network để dựng trong TIA Portal, chưa phải file import hoàn chỉnh.

### CODESYS / IEC 61131-3

Nguồn 63b123cc9026, pp. 40–41.

Có thể sử dụng:

- program.st làm cơ sở triển khai.
- PLCopen XML làm tham chiếu cấu trúc LD.
- Ba instance TON riêng biệt.
- Mỗi instance được gọi một lần mỗi scan.

Cần xác minh theo runtime thực tế:

- I/O mapping.
- Retain/Persistent variables.
- Startup initialization.
- TON implementation.
- Task cycle time.

Chưa có bằng chứng compile trên CODESYS IDE hoặc chạy trên PLC thực tế.

## 7\. Verification status

| Hạng mục | Trạng thái |
| --- | --- |
| Source documents | source\_checked |
| Template simulation | software\_checked |
| Export comparison | software\_checked |
| Mitsubishi GX Works3 compile | Chưa thực hiện |
| Siemens TIA Portal compile | Chưa thực hiện |
| CODESYS compile | Chưa thực hiện |
| Hardware tested | Chưa thực hiện |

### Giới hạn

Template chưa thực hiện PID, phát hiện contactor dính, đo dòng khởi động hoặc cơ chế phục hồi khi cả hai bơm lỗi.

E-Stop, overload, dry-run và các bảo vệ công suất cần có mạch bảo vệ phù hợp và tín hiệu liên động đưa vào hệ thống.

* * *

## 8\. Source documents

| doc\_id | Tài liệu | Trang PDF |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 90–109, 185–204, 413–414 |
| 31932c6bc71b | Mitsubishi FX5 Programming Manual | 55–56, 138–150 |
| 2858fe1bb0a9 | Siemens S7-1200 Manual | 25–28, 81–95 |
| 63b123cc9026 | IEC 61131-3 Common Elements | 40–41 |

**Trạng thái truy xuất MCP:** list\_sources gặp lỗi KeyError: 'groups'. get\_template gặp lỗi thiếu tracking/templates\_done.csv. Các truy vấn instruction FX5 và IEC TON đã trả về dữ liệu. Tra cứu FTS cho ALTP chưa hoàn tất vì chưa xác minh được khả năng sử dụng chỉ mục trong môi trường hiện tại.
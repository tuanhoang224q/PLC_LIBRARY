# 1\. Mẫu PLC chuẩn

**Canonical template ID**

pump\_duty\_standby

**Đường dẫn**

30\_templates/G08\_system/pump\_duty\_standby/

Đây là mẫu điều khiển hai bơm luân phiên Duty/Standby, thuộc nhóm G08\_system.

### Các file liên quan

| File | Chức năng |
| --- | --- |
| README.md | Mô tả chức năng, I/O và giả định vận hành |
| program.ladder.json | Ladder-IR 1.1, nguồn chương trình chính |
| program.fx3u.il | Mitsubishi FX3U Instruction List |
| program.st | Structured Text, CODESYS Standard |
| program.plcopen.xml | PLCopen XML |
| siemens\_lad.md | Mô tả mạng Ladder cho Siemens |
| vendor\_system.md | Hướng dẫn chuyển đổi giữa các hãng |
| testcases.json | Bộ tình huống kiểm thử |

program.ladder.json là nguồn chính. Các định dạng code khác được sinh từ Ladder-IR.

# 2\. Nguyên lý hoạt động

## 2.1. Tự động luân phiên bơm

Khi xuất hiện cạnh lên DemandRun:

- Chu kỳ đầu tiên chọn Pump 1.
- Chu kỳ tiếp theo chọn Pump 2.
- Các chu kỳ sau tiếp tục luân phiên.

Hai đầu vào ưu tiên có thể ghi đè lựa chọn tự động.

| Pref1 | Pref2 | Kết quả |
| --- | --- | --- |
| FALSE | FALSE | Tự động luân phiên |
| TRUE | FALSE | Ưu tiên Pump 1 |
| FALSE | TRUE | Ưu tiên Pump 2 |
| TRUE | TRUE | PrefConflict, không cho chạy |

Chọn bơm bằng Preference không làm thay đổi bộ đếm luân phiên tự động.

## 2.2. High-demand

Khi HighDemand = TRUE:

1. Bơm Duty được khởi động trước.
2. Bơm thứ hai chỉ được phép khởi động sau khoảng thời gian staggering 5 giây.
3. Cả hai bơm có thể hoạt động nếu đều khỏe.

Khi HighDemand = FALSE, yêu cầu chạy bơm bổ sung bị hủy ngay lập tức.

## 2.3. Feedback timeout

Mỗi bơm có một timer giám sát phản hồi.

- Pump 1 sử dụng Feedback1Timer.
- Pump 2 sử dụng Feedback2Timer.
- Thời gian timeout là 3 giây.

Nếu đã phát lệnh chạy nhưng không nhận được tín hiệu RunningN trong thời gian quy định:

- Đặt Lock tương ứng.
- Kích hoạt Alarm tương ứng.
- Ngắt lệnh chạy bơm lỗi.
- Chuyển sang bơm còn lại nếu bơm đó khỏe.

Nếu cả hai bơm đều bị khóa:

AllPumpsFailed = Lock1 AND Lock2

## 2.4. Reset lỗi

Reset sử dụng cạnh lên.

Điều kiện xóa Lock:

- Có cạnh lên mới của Reset.
- Tín hiệu lỗi bên ngoài FaultN = FALSE.
- Timer feedback tương ứng không còn báo timeout (Q = FALSE).

Nếu giữ Reset trong lúc lỗi còn tồn tại, sau đó lỗi biến mất thì hệ thống không tự xóa Lock. Phải nhả Reset và nhấn lại.

## 2.5. Stop behavior

Ba điều kiện hủy yêu cầu chạy:

- DemandRun = FALSE.
- StopOK = FALSE.
- PrefConflict = TRUE.

Sau khi điều kiện Stop hoặc Interlock được khôi phục, người vận hành phải đưa DemandRun về FALSE rồi kích hoạt lại.

Không tự động khởi động lại chỉ vì StopOK trở về TRUE.

## 2.6. Start staggering

Sử dụng chung một timer 5 giây.

Mỗi lần có lệnh khởi động bơm mới, timer được kích hoạt để ngăn khởi động đồng thời.

Thiết kế có một khoảng reset một scan giữa các chu kỳ timer. Vì vậy thời gian thực tế có thể dài hơn 5 giây một chút.

# 3\. Bảng địa chỉ Mitsubishi FX3U

## 3.1. Input

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| X000 | DemandRun | Yêu cầu chạy |
| X001 | HighDemand | Nhu cầu tải cao |
| X002 | StopOK | Điều kiện cho phép chạy |
| X003 | Fault1 | Lỗi Pump 1 |
| X004 | Fault2 | Lỗi Pump 2 |
| X005 | Running1 | Feedback Pump 1 |
| X006 | Running2 | Feedback Pump 2 |
| X007 | Reset | Reset lỗi |
| X010 | Pref1 | Ưu tiên Pump 1 |
| X011 | Pref2 | Ưu tiên Pump 2 |

## 3.2. Output

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| Y000 | Pump1Cmd | Lệnh chạy Pump 1 |
| Y001 | Pump2Cmd | Lệnh chạy Pump 2 |
| Y002 | Alarm1 | Báo lỗi Pump 1 |
| Y003 | Alarm2 | Báo lỗi Pump 2 |
| Y004 | AllPumpsFailed | Cả hai bơm lỗi |
| Y005 | PrefConflict | Xung đột lựa chọn ưu tiên |

## 3.3. Internal relay M

| Địa chỉ | Tên biến |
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

## 3.4. Timer

| Timer | Chức năng | Preset | Thời gian |
| --- | --- | --: | --: |
| T0 | Feedback1Timer | K30 | 3 giây |
| T1 | Feedback2Timer | K30 | 3 giây |
| T2 | StaggerTimer | K50 | 5 giây |

FX3U sử dụng cơ sở thời gian 100 ms cho dải timer đang sử dụng.

- K30 = 30 × 100 ms = 3 giây.
- K50 = 50 × 100 ms = 5 giây.

Lưu ý quan trọng:

- X/Y của FX3U sử dụng hệ bát phân.
- M sử dụng số thập phân.
- T0–T191 thuộc dải timer cơ sở 100 ms theo tài liệu được sử dụng.
- Cần kiểm tra cấu hình latch của M0–M19 để bảo đảm hành vi cold start không retentive.

Nguồn FX3U: 42ccf0ec3a21, pp. 90–95 và 42ccf0ec3a21, pp. 100–103.

# 4\. IEC TON – Interface tiêu chuẩn

Bản ghi được tra cứu bằng MCP:

iec1996\_ton

Family: IEC 61131-3 (1996)

Nguồn: 63b123cc9026, pp. 40–41.

| Operand | Kiểu | Hướng | Chức năng |
| --- | --- | --- | --- |
| IN | BOOL | Input | Điều kiện kích hoạt timer |
| PT | TIME | Input | Thời gian đặt trước |
| Q | BOOL | Output | TRUE khi IN duy trì đủ PT |
| ET | TIME | Output | Thời gian đã trôi qua |

Nguyên lý:

- IN = TRUE: timer bắt đầu đếm.
- IN duy trì TRUE đủ PT: Q = TRUE.
- IN = FALSE: Q trở về FALSE và ET reset về 0.

### ET có được sử dụng trong mẫu không?

Không.

Mẫu sử dụng ba TON instance:

- Feedback1Timer
- Feedback2Timer
- StaggerTimer

Chương trình chỉ đọc .Q của từng timer.

.ET là output hợp lệ của IEC TON nhưng không được chương trình này sử dụng.

Đây là điểm cần lưu ý khi chuyển đổi sang các PLC khác.

# 5\. Chuyển đổi sang PLC khác

## 5.1. Mitsubishi FX5

Nguồn tham khảo:

31932c6bc71b, pp. 55–56

Các lệnh liên quan trong tài liệu:

- OUT
- OUT T
- SET
- RST

Hướng triển khai:

- Dựng lại các network trong GX Works3.
- Sử dụng named tags cho I/O và biến nội bộ.
- Giữ nguyên logic luân phiên, Lock, Feedback timeout và Reset.
- Kiểm tra lại timer device, timer base và latch configuration theo CPU FX5 cụ thể.

Không mặc định ánh xạ M0–M19 và T0–T2 của FX3U sang cùng địa chỉ trên mọi model FX5.

## 5.2. Siemens S7-1200

Nguồn:

2858fe1bb0a9, pp. 25–28

2858fe1bb0a9, pp. 81–95

Hướng triển khai:

| Thành phần FX3U | Hướng triển khai S7-1200 |
| --- | --- |
| X input | PLC input tags |
| Y output | PLC output tags |
| M internal | M memory hoặc DB |
| T0–T2 | Ba instance TON |
| PrevDemand | Biến lưu trạng thái scan trước |
| PrevReset | Biến lưu trạng thái scan trước |
| PrevPump1Cmd | Biến lưu trạng thái scan trước |
| PrevPump2Cmd | Biến lưu trạng thái scan trước |

Các điểm cần chú ý:

1. Khai báo PLC tags và ánh xạ I/Q theo CPU, module thực tế.
2. Dùng M hoặc DB cho trạng thái nội bộ.
3. Thực thi logic theo chu kỳ OB/FB.
4. Các biến nhớ cạnh phải tồn tại giữa các scan.
5. Khởi tạo các biến nhớ cạnh về FALSE khi cold start.
6. Cấu hình retentive theo yêu cầu vận hành.

Có thể sử dụng ba TON instance và đọc Q sau khi gọi timer.

Cú pháp gọi timer cụ thể cần xác minh trong phiên bản TIA Portal và thư viện đang sử dụng.

## 5.3. CODESYS / IEC 61131-3

File tham khảo:

program.st

Đây là bản ST theo profile CODESYS Standard.

Đặc điểm:

- Sử dụng symbolic I/O.
- Có ba TON instance.
- Gọi timer theo chu kỳ chương trình.
- Chỉ đọc Q.
- Không sử dụng ET.

Cần chú ý:

- Cấu hình startup không retentive để khớp hành vi cold start.
- Kiểm tra mapping I/O theo target.
- Kiểm tra timer implementation của runtime.
- Không tự động chuyển M0–M19 thành địa chỉ phần cứng CODESYS.

Tài liệu IEC về RETAIN:

63b123cc9026, p. 15.

Cấu hình persistence thực tế cần kiểm tra theo runtime và target CODESYS.

# 6\. Giới hạn và mức kiểm chứng

Mẫu hiện có các kiểm tra:

- ST và FX3U IL được kiểm tra bằng mô hình phần mềm.
- PLCopen XML được kiểm tra XSD.
- Có bộ testcases.
- Có kiểm tra mutation.

Tuy nhiên, chưa có bằng chứng xác nhận:

- Import và compile thành công trên GX Works3.
- Import và compile thành công trên TIA Portal.
- Import và compile thành công trên CODESYS target cụ thể.
- Chạy thử trên PLC vật lý.

Các tín hiệu E-stop, overload, dry-run và bảo vệ động cơ cần có giải pháp bảo vệ phần cứng độc lập.

# 7\. Danh sách nguồn

| doc\_id | Nội dung | Trang |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3U devices | 90–95 |
| 42ccf0ec3a21 | Mitsubishi FX3U timer | 100–103 |
| 42ccf0ec3a21 | Contacts, branches, coils | 185–193, 201–204 |
| 42ccf0ec3a21 | ALT/ALTP | 413–414 |
| 31932c6bc71b | Mitsubishi FX5 instructions | 55–56 |
| 2858fe1bb0a9 | Siemens S7-1200 process image | 25–28 |
| 2858fe1bb0a9 | Siemens memory and retentive configuration | 81–95 |
| 63b123cc9026 | IEC TON interface | 40–41 |
| 63b123cc9026 | IEC RETAIN | 15 |

**Ghi chú truy xuất MCP:** get\_instruction cho TON và map\_address cho X000 đã thực hiện thành công. get\_template và list\_sources gặp lỗi do checkout thiếu tracking/templates\_done.csv. Vì vậy, template ID và các file được xác định bằng cách đọc trực tiếp thư mục mẫu trong repository.

**Kết luận:** Nên lấy pump\_duty\_standby làm mẫu chuẩn để triển khai chức năng luân phiên hai bơm. Khi chuyển sang FX5, Siemens hoặc CODESYS, cần thiết kế lại binding I/O, bộ nhớ và timer theo CPU/runtime đích.
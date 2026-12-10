# Mẫu PLC luân phiên hai bơm Duty/Standby

## 1\. Mẫu chính thức trong PLC\_LIBRARY

Đã tìm thấy mẫu phù hợp với yêu cầu.

**Canonical template ID**

pump\_duty\_standby

**Đường dẫn**

30\_templates/G08\_system/pump\_duty\_standby/

| File | Nội dung |
| --- | --- |
| program.ladder.json | Ladder-IR 1.1, file nguồn chính |
| program.st | Chương trình Structured Text |
| program.fx3u.il | Instruction List dành cho Mitsubishi FX3U |
| program.plcopen.xml | PLCopen XML |
| siemens\_lad.md | Mô tả Ladder cho Siemens |
| testcases.json | Bộ tình huống kiểm thử |
| vendor\_system.md | Hướng dẫn chuyển đổi giữa các hãng |
| README.md | Mô tả hoạt động và bảng I/O |

Mẫu thuộc nhóm G08\_system, đã được kiểm tra ở mức software\_checked.

## 2\. Nguyên lý hoạt động

Hệ thống điều khiển hai bơm P1 và P2.

Có hai chế độ.

- Normal demand: Chỉ chạy một bơm, bơm còn lại dự phòng.
- High demand: Cho phép cả hai bơm hoạt động.

### Luân phiên tự động

Khi Pref1 = FALSE và Pref2 = FALSE:

1. Chu kỳ đầu tiên chọn P1.
2. Chu kỳ tiếp theo chọn P2.
3. Chu kỳ thứ ba chọn P1.
4. Tiếp tục luân phiên.

Các đầu vào ưu tiên:

| Pref1 | Pref2 | Hành vi |
| --- | --- | --- |
| 0 | 0 | Luân phiên tự động |
| 1 | 0 | Ưu tiên P1 |
| 0 | 1 | Ưu tiên P2 |
| 1 | 1 | Báo xung đột, khóa chạy |

Chế độ Pref chỉ chọn bơm duty cho chu kỳ mới, không làm tăng bộ đếm luân phiên Auto.

### High demand

Khi HighDemand = TRUE:

- Bơm duty được khởi động trước.
- Bơm standby được khởi động sau ít nhất 5 giây.
- Khi HighDemand trở về FALSE, bơm bổ sung dừng.
- Nếu bơm duty lỗi, quyền duty chuyển sang bơm còn khỏe.
- Lệnh khởi động bơm standby vẫn phải tuân thủ khoảng giãn 5 giây.

### Giám sát lỗi

Mỗi bơm có một timer giám sát feedback.

| Điều kiện | Xử lý |
| --- | --- |
| Fault1 = TRUE | Khóa P1 |
| Fault2 = TRUE | Khóa P2 |
| Có lệnh chạy nhưng mất feedback sau 3 giây | Khóa bơm tương ứng |
| P1 lỗi, P2 khỏe | Chuyển duty sang P2 |
| P2 lỗi, P1 khỏe | Chuyển duty sang P1 |
| Cả hai lỗi | AllPumpsFailed = TRUE |

Alarm1 và Alarm2 được giữ theo trạng thái khóa lỗi.

### Reset lỗi

Reset yêu cầu cạnh lên.

Điều kiện xóa khóa lỗi:

- Có cạnh lên Reset.
- Fault tương ứng đã hết.
- Timer giám sát không còn báo lỗi.

Giữ Reset liên tục không tạo thêm cạnh lên để xóa lỗi.

### Stop

StopOK = FALSE sẽ ngắt cả hai lệnh chạy.

Khi Stop được nhả, hệ thống không tự khởi động lại. Cần nhả rồi kích hoạt lại DemandRun để bắt đầu chu kỳ mới.

## 3\. Bảng địa chỉ Mitsubishi FX3U

### Input

| Địa chỉ | Tên | Chức năng |
| --- | --- | --- |
| X000 | DemandRun | Yêu cầu chạy |
| X001 | HighDemand | Nhu cầu chạy hai bơm |
| X002 | StopOK | Điều kiện cho phép chạy |
| X003 | Fault1 | Lỗi P1 |
| X004 | Fault2 | Lỗi P2 |
| X005 | Running1 | Feedback P1 |
| X006 | Running2 | Feedback P2 |
| X007 | Reset | Reset lỗi |
| X010 | Pref1 | Ưu tiên P1 |
| X011 | Pref2 | Ưu tiên P2 |

### Output

| Địa chỉ | Tên | Chức năng |
| --- | --- | --- |
| Y000 | Pump1Cmd | Lệnh chạy P1 |
| Y001 | Pump2Cmd | Lệnh chạy P2 |
| Y002 | Alarm1 | Báo lỗi P1 |
| Y003 | Alarm2 | Báo lỗi P2 |
| Y004 | AllPumpsFailed | Cả hai bơm lỗi |
| Y005 | PrefConflict | Xung đột ưu tiên |

### Internal relay

| Địa chỉ | Tên | Chức năng |
| --- | --- | --- |
| M0–M19 | Internal state | Các bit trạng thái |
| M4 | Lock1 | Khóa lỗi P1 |
| M5 | Lock2 | Khóa lỗi P2 |
| M9 | RequestActive | Chu kỳ đang hoạt động |
| M10 | ActiveDuty2 | P2 là duty |
| M11 | NextDuty2 | Bơm duty kế tiếp |
| M14 | Pump1NewStart | Cạnh khởi động P1 |
| M15 | Pump2NewStart | Cạnh khởi động P2 |

### Timer

| Timer | Chức năng | Thời gian |
| --- | --- | --: |
| T0 | Feedback P1 | 3 giây |
| T1 | Feedback P2 | 3 giây |
| T2 | Start staggering | 5 giây |

FX3U sử dụng timer T0–T191 với time base 100 ms trong phạm vi được tài liệu xác nhận.

Do đó:

- 3 giây tương ứng K30.
- 5 giây tương ứng K50.

Đây là giá trị preset theo đơn vị 100 ms của timer tương ứng.

Địa chỉ X/Y sử dụng hệ bát phân. Ví dụ X010 đứng sau X007.

**Nguồn:** 42ccf0ec3a21, pp. 90–103.

## 4\. IEC TON và ET

Giao diện IEC TON tiêu chuẩn gồm:

| Tham số | Hướng | Kiểu | Ý nghĩa |
| --- | --- | --- | --- |
| IN | Input | BOOL | Kích hoạt timer |
| PT | Input | TIME | Thời gian đặt |
| Q | Output | BOOL | Báo hết thời gian |
| ET | Output | TIME | Thời gian đã trôi qua |

Trong chương trình program.st, có ba instance:

```
Feedback1Timer : TON;
Feedback2Timer : TON;
StaggerTimer : TON;
```

Cách gọi:

```
Feedback1Timer(
    IN := (Pump1Cmd AND NOT Running1),
    PT := T#3000ms
);

Feedback2Timer(
    IN := (Pump2Cmd AND NOT Running2),
    PT := T#3000ms
);

StaggerTimer(
    IN := StaggerHold,
    PT := T#5000ms
);
```

**Điểm cần lưu ý**

- ET là output có sẵn trong giao diện TON IEC.
- Mẫu hiện tại chỉ sử dụng Q.
- Không có logic nào đọc ET.

Nguồn IEC TON: 63b123cc9026, pp. 40–41.

## 5\. Chuyển đổi sang các hãng khác

### Mitsubishi FX5

Tài liệu hướng dẫn trong vendor\_system.md đề xuất:

- Sử dụng GX Works3.
- Tạo PLC tag tương ứng với các biến của mẫu.
- Tái tạo logic từ Ladder-IR.
- Đối chiếu OUT, OUT T, SET, RST.

Nguồn FX5: 31932c6bc71b, pp. 55–56.

Địa chỉ vật lý và timer phải kiểm tra theo model FX5U cụ thể.

Không sử dụng nguyên địa chỉ M0–M19 và T0–T2 của FX3U khi chưa xác nhận cấu hình CPU đích.

### Siemens S7-1200

Hướng triển khai:

- Tạo PLC tags cho các tín hiệu I/O.
- Đưa logic vào FB/OB chạy tuần hoàn.
- Sử dụng ba instance TON độc lập.
- Duy trì các bit nhớ cạnh giữa các scan.

Các vùng địa chỉ:

- I: Process input.
- Q: Process output.
- M: Memory bit.
- DB: Data block.

Nguồn địa chỉ S7-1200: 2858fe1bb0a9, pp. 25–28, 81–95.

Nguồn IEC TON: 63b123cc9026, pp. 40–41.

Cần xác minh cú pháp instance timer và cấu hình startup trong phiên bản TIA Portal sử dụng.

### CODESYS / IEC

program.st hiện là bản tham khảo CODESYS Standard với symbolic I/O.

Ba instance TON được gọi tuần hoàn trong mỗi scan.

Cần xác minh:

- Mapping I/O theo target.
- Cấu hình retain/non-retain.
- Startup initialization.
- Chu kỳ task.
- Hành vi timer của runtime thực tế.

Nguồn IEC: 63b123cc9026, pp. 40–41.

## 6\. Những giới hạn cần biết

Mẫu hiện tại:

- Có cold start non-retentive.
- Không lưu trạng thái hoạt động sau mất điện.
- Chưa có PID điều khiển mức hoặc áp suất.
- Chưa xác nhận trên PLC Mitsubishi, Siemens hoặc CODESYS thật.
- Chưa kiểm chứng import/compile trực tiếp trên IDE của các hãng.

Các chức năng E-Stop, bảo vệ quá tải, chống chạy khô và liên động công suất phải được triển khai theo thiết kế an toàn của hệ thống thực tế.

* * *

## 7\. Danh sách nguồn kỹ thuật

| doc\_id | Nội dung | Trang |
| --- | --- | --- |
| 42ccf0ec3a21 | FX3U device, relay, timer | 90–103 |
| 42ccf0ec3a21 | FX3U Ladder instruction | 185–193, 201–204 |
| 42ccf0ec3a21 | ALT/ALTP | 413–414 |
| 31932c6bc71b | FX5 instructions | 55–56 |
| 2858fe1bb0a9 | Siemens S7-1200 memory | 25–28, 81–95 |
| 63b123cc9026 | IEC TON | 40–41 |

**Kết luận:** Mẫu pump\_duty\_standby là chương trình tham khảo hoàn chỉnh cho bài toán hai bơm luân phiên, có dự phòng, chạy tăng cường, giám sát feedback, khóa lỗi và chuyển đổi duty tự động. File nên dùng làm nguồn khi phát triển là program.ladder.json.
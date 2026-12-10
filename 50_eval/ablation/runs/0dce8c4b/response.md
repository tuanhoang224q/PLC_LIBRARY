# 1\. Mẫu PLC chuẩn

Mẫu phù hợp nhất trong PLC\_LIBRARY có ID chính thức

pump\_duty\_standby

Đường dẫn

30\_templates/G08\_system/pump\_duty\_standby/

Đây là mẫu điều khiển hai bơm luân phiên Duty/Standby, có xử lý lỗi, chuyển đổi bơm dự phòng và chạy tăng cường.

### Các file của mẫu

| File | Nội dung |
| --- | --- |
| README.md | Mô tả nguyên lý, I/O và giả định vận hành |
| program.st | Chương trình IEC 61131-3 Structured Text |
| program.ladder.json | Ladder-IR 1.1, profile analog\_v1 |
| program.fx3u.il | Chương trình Mitsubishi FX3U IL |
| program.plcopen.xml | PLCopen XML Ladder |
| siemens\_lad.md | Mô tả triển khai Siemens LAD |
| vendor\_system.md | Hướng dẫn chuyển đổi giữa các hãng PLC |
| testcases.json | Các trường hợp kiểm thử |

**File gốc có thẩm quyền về logic là program.ladder.json.**

Mẫu sử dụng chế độ khởi động cold\_nonretentive, tức trạng thái điều khiển được khởi tạo lại sau khi mất nguồn.

* * *

# 2\. Bảng địa chỉ Mitsubishi FX3U

## 2.1. Input

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| X000 | DemandRun | Yêu cầu chạy |
| X001 | HighDemand | Nhu cầu lưu lượng cao |
| X002 | StopOK | Điều kiện cho phép chạy |
| X003 | Fault1 | Lỗi bơm 1 |
| X004 | Fault2 | Lỗi bơm 2 |
| X005 | Running1 | Phản hồi bơm 1 đang chạy |
| X006 | Running2 | Phản hồi bơm 2 đang chạy |
| X007 | Reset | Reset lỗi |
| X010 | Pref1 | Ưu tiên bơm 1 |
| X011 | Pref2 | Ưu tiên bơm 2 |

## 2.2. Output

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| Y000 | Pump1Cmd | Lệnh chạy bơm 1 |
| Y001 | Pump2Cmd | Lệnh chạy bơm 2 |
| Y002 | Alarm1 | Báo lỗi bơm 1 |
| Y003 | Alarm2 | Báo lỗi bơm 2 |
| Y004 | AllPumpsFailed | Cả hai bơm lỗi |
| Y005 | PrefConflict | Hai lựa chọn ưu tiên cùng bật |

## 2.3. Internal relay M

Mẫu sử dụng M0–M19.

| Địa chỉ | Tên biến | Chức năng |
| --- | --- | --- |
| M0 | StaggerHold | Giữ trạng thái timer khởi động |
| M1 | StaggerGap | Khoảng nghỉ reset timer |
| M2 | StartReady | Cho phép khởi động |
| M3 | ResetRise | Phát hiện cạnh lên Reset |
| M4 | Lock1 | Khóa lỗi bơm 1 |
| M5 | Lock2 | Khóa lỗi bơm 2 |
| M6 | DemandRise | Cạnh lên DemandRun |
| M7 | NewCycle | Chu kỳ mới |
| M8 | AutoNewCycle | Chu kỳ luân phiên tự động |
| M9 | RequestActive | Yêu cầu chạy đang hoạt động |
| M10 | ActiveDuty2 | Bơm 2 đang là Duty |
| M11 | NextDuty2 | Bơm tiếp theo là bơm 2 |
| M12 | Desired1 | Yêu cầu chạy bơm 1 |
| M13 | Desired2 | Yêu cầu chạy bơm 2 |
| M14 | Pump1NewStart | Phát hiện bơm 1 vừa khởi động |
| M15 | Pump2NewStart | Phát hiện bơm 2 vừa khởi động |
| M16 | PrevPump1Cmd | Trạng thái lệnh bơm 1 scan trước |
| M17 | PrevPump2Cmd | Trạng thái lệnh bơm 2 scan trước |
| M18 | PrevDemand | DemandRun scan trước |
| M19 | PrevReset | Reset scan trước |

**Lưu ý về địa chỉ FX3U**

X/Y sử dụng hệ bát phân (octal), trong khi M/T sử dụng số thứ tự thập phân.

Ví dụ:

- X007 là địa chỉ X7.
- X010 là địa chỉ X bát phân 10, tương ứng giá trị số 8.
- X011 là địa chỉ X bát phân 11, tương ứng giá trị số 9.

Manual FX3U ghi dải X000–X367 và Y000–Y367. Số điểm I/O thực tế phụ thuộc CPU và cấu hình mở rộng. (42ccf0ec3a21, pp. 90–93)

M0–M499 thuộc vùng general-purpose, có cấu hình latch/non-latch. Với mẫu này, cần cấu hình M0–M19 không lưu giữ để phù hợp với giả định khởi động lạnh. (42ccf0ec3a21, pp. 90, 95–96)

* * *

# 3\. Nguyên lý điều khiển

## 3.1. Automatic duty alternation

Khi DemandRun xuất hiện cạnh lên hợp lệ:

| Chu kỳ | Duty | Standby |
| --- | --- | --- |
| Lần 1 | Pump 1 | Pump 2 |
| Lần 2 | Pump 2 | Pump 1 |
| Lần 3 | Pump 1 | Pump 2 |
| Lần 4 | Pump 2 | Pump 1 |

Việc luân phiên được quản lý bằng trạng thái nội bộ NextDuty2.

## 3.2. Preference inputs

Hai đầu vào lựa chọn ưu tiên:

- Pref1 = ON: chọn Pump 1.
- Pref2 = ON: chọn Pump 2.
- Cả hai OFF: sử dụng automatic alternation.
- Cả hai ON: phát PrefConflict, không chấp nhận khởi động.

Khi sử dụng lựa chọn ưu tiên đơn, chu kỳ không làm thay đổi thứ tự luân phiên tự động.

## 3.3. High-demand operation

Chế độ HighDemand cho phép chạy đồng thời hai bơm.

Trình tự:

1. Khởi động bơm Duty.
2. Chờ đủ 5 giây.
3. Khởi động bơm Standby.
4. Khi HighDemand OFF, bơm Standby dừng ngay.

Nếu bơm Duty gặp lỗi trong thời gian chờ, hệ thống chuyển Duty sang bơm còn lại ngay. Lệnh chạy bơm thứ hai vẫn phải chờ hoàn thành khoảng thời gian stagger.

## 3.4. Feedback timeout

Mỗi bơm có một timer giám sát phản hồi.

Điều kiện lỗi:

PumpCmd = TRUE AND RunningFeedback = FALSE

Nếu tình trạng này kéo dài 3 giây:

- Khóa bơm tương ứng.
- Bật Alarm tương ứng.
- Ngắt lệnh chạy bơm lỗi.
- Chuyển sang bơm còn lại nếu bơm đó khỏe.

Nếu cả hai bơm bị khóa, AllPumpsFailed bật.

## 3.5. Fault lockout và failover

Các bit khóa lỗi:

- M4 = Lock1.
- M5 = Lock2.

Khi bơm Duty lỗi, bơm Standby có thể tiếp quản trong cùng scan nếu đủ điều kiện.

Bơm đã lỗi không tự động tham gia trở lại cho đến khi được reset hợp lệ.

## 3.6. Edge-qualified reset

Reset sử dụng cạnh lên, không sử dụng trạng thái ON liên tục.

Điều kiện xóa Lock1:

- Có cạnh lên Reset.
- Fault1 = FALSE.
- Feedback1Timer.Q = FALSE.

Tương tự với bơm 2.

Do đó, giữ Reset trong lúc lỗi đang tồn tại rồi xóa lỗi sau đó sẽ không tự động reset. Người vận hành phải tạo một cạnh lên Reset mới.

## 3.7. Stop behavior

Các điều kiện hủy chu kỳ:

- DemandRun = FALSE.
- StopOK = FALSE.
- PrefConflict = TRUE.

StopOK = FALSE buộc cả hai lệnh bơm OFF.

Khi điều kiện chặn được khôi phục, DemandRun phải trải qua OFF rồi ON để tạo chu kỳ khởi động mới.

Mẫu không khôi phục trạng thái đang chạy sau khi mất nguồn.

* * *

# 4\. Timer sử dụng

Mẫu sử dụng ba timer.

| FX3U | Tên trong ST | Preset | Chức năng |
| --- | --- | --: | --- |
| T0 | Feedback1Timer | 3 giây | Giám sát phản hồi bơm 1 |
| T1 | Feedback2Timer | 3 giây | Giám sát phản hồi bơm 2 |
| T2 | StaggerTimer | 5 giây | Giãn cách khởi động |

### Cơ sở thời gian FX3U

| Timer | Time base | Đặc tính |
| --- | --: | --- |
| T0–T191 | 100 ms | General timer |
| T200–T245 | 10 ms | General timer |
| T246–T249 | 1 ms | Retentive |
| T250–T255 | 100 ms | Retentive |
| T256–T511 | 1 ms | General timer |

T0, T1 và T2 đều thuộc vùng 100 ms.

Nguồn Mitsubishi FX3U Hardware Manual. (42ccf0ec3a21, pp. 90, 100–102)

**Lưu ý về độ chính xác:** Mẫu sử dụng M1 để tạo một scan nghỉ khi reset TON sau khi timer hoàn thành. Vì vậy khoảng chờ thực tế có thể dài hơn 5 giây một vài scan. README giả định chu kỳ mô phỏng 100 ms.

* * *

# 5\. IEC TON interface

Theo tài liệu IEC 61131-3, giao diện chuẩn của TON gồm:

| Parameter | Kiểu | Ý nghĩa |
| --- | --- | --- |
| IN | BOOL | Điều kiện kích hoạt timer |
| PT | TIME | Thời gian đặt |
| Q | BOOL | Đầu ra báo timer hoàn thành |
| ET | TIME | Thời gian đã trôi qua |

Nguồn 63b123cc9026, pp. 40–41.

### TON trong mẫu pump\_duty\_standby

Ví dụ ST:

```
Feedback1Timer(
    IN := Pump1Cmd AND NOT Running1,
    PT := T#3000ms
);

Feedback2Timer(
    IN := Pump2Cmd AND NOT Running2,
    PT := T#3000ms
);

StaggerTimer(
    IN := StaggerHold,
    PT := T#5000ms
);
```

**Điểm cần phân biệt**

- .Q được chương trình sử dụng để phát hiện timeout và hoàn thành khoảng stagger.
- .ET là đầu ra có sẵn của TON.
- Mẫu hiện tại không đọc hoặc sử dụng .ET.

* * *

# 6\. Ghi chú chuyển đổi sang PLC khác

## 6.1. Mitsubishi FX5

Manual FX5 có các lệnh:

- OUT
- OUT T
- SET
- RST

Nguồn 31932c6bc71b, pp. 55–56.

Hướng triển khai:

- Tạo lại symbolic tags trong GX Works3.
- Chuyển logic Duty/Standby và các bit trạng thái.
- Kiểm tra lại timer base và preset.
- Kiểm tra cấu hình latch/non-latch.
- Kiểm tra địa chỉ I/O theo CPU FX5 thực tế.

Không có bằng chứng trong dữ liệu hiện tại xác nhận ánh xạ địa chỉ FX3U sang FX5 tương ứng hoàn toàn.

## 6.2. Siemens S7-1200

S7-1200 sử dụng hệ địa chỉ byte/bit.

Ví dụ:

| Địa chỉ | Kiểu |
| --- | --- |
| M26.7 | Memory bit |
| MB20 | Memory byte |
| MW30 | Memory word |
| I0.0 | Input bit |
| Q0.0 | Output bit |

Nguồn 2858fe1bb0a9, pp. 25–28, 82–83, 90–91.

Hướng triển khai:

- Dùng symbolic PLC tags.
- Ánh xạ I/Q theo cấu hình CPU và module trong TIA Portal.
- Chuyển các bit nhớ cạnh lên sang vùng M hoặc DB phù hợp.
- Cấu hình retention cho M, FB và DB theo yêu cầu khởi động.
- Sử dụng ba instance TON riêng.

IEC timer của S7-1200 được lưu dưới dạng cấu trúc DB, kích thước 16 byte mỗi timer. (2858fe1bb0a9, pp. 27–28)

Cú pháp TIA Portal cụ thể cần kiểm tra theo phiên bản và CPU.

## 6.3. CODESYS / IEC 61131-3

Có thể sử dụng trực tiếp program.st làm tài liệu tham khảo.

Các điểm cần triển khai:

- Tạo ba instance TON.
- Gọi mỗi instance một lần trong mỗi chu kỳ thực thi.
- Quản lý riêng các bit phát hiện cạnh.
- Khởi tạo fault latch và trạng thái điều khiển theo chế độ non-retentive.
- Ánh xạ I/O theo thiết bị thực tế.

Giao diện TON theo IEC được xác nhận tại 63b123cc9026, pp. 40–41.

Địa chỉ I/O, retention và độ phân giải timer cần kiểm tra trong IDE/runtime của thiết bị đích.

* * *

# 7\. Nguồn tài liệu

| doc\_id | Nội dung | Trang |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3U Hardware Manual | 90–102 |
| 42ccf0ec3a21 | FX3U instruction reference | 185–193, 201–204 |
| 42ccf0ec3a21 | ALT / ALTP | 413–414 |
| 63b123cc9026 | IEC 61131-3, TON interface | 40–41 |
| 31932c6bc71b | Mitsubishi FX5 instruction reference | 55–56 |
| 2858fe1bb0a9 | Siemens S7-1200 addressing và timer | 25–28, 82–83, 90–91 |

### Kết luận

Mẫu pump\_duty\_standby là một chương trình tham khảo tương đối đầy đủ cho hệ thống hai bơm.

Nó bao gồm automatic alternation, preference selection, high-demand, feedback timeout, fault lockout, failover, reset cạnh lên và start staggering.

Mức kiểm chứng của mẫu là software\_checked. Chưa có bằng chứng biên dịch và chạy trên PLC thật. Các bản chuyển đổi sang FX5, Siemens và CODESYS cần được kiểm tra trên đúng CPU và runtime trước khi vận hành.
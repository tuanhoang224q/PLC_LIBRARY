# T2 — Mitsubishi FX3U Pump Duty/Standby

## 1\. Canonical template

Đã xác định được template hoàn chỉnh trong thư viện PLC.

| Thuộc tính | Giá trị |
| --- | --- |
| Template ID | pump\_duty\_standby |
| Group | G08\_system |
| Schema | 1.1 |
| Profile | analog\_v1 |
| Scan model | top\_to\_bottom\_immediate |
| Startup | cold\_nonretentive |
| Canonical source | program.ladder.json |
| Native PLC | Mitsubishi FX3U |

### Các file liên quan

Thư mục 30\_templates/G08\_system/pump\_duty\_standby/.

| File | Nội dung |
| --- | --- |
| program.ladder.json | Nguồn Ladder chuẩn |
| program.fx3u.il | Mitsubishi FX3U Instruction List |
| program.st | Structured Text tham khảo |
| program.plcopen.xml | PLCopen XML |
| siemens\_lad.md | Hướng dẫn chuyển sang Siemens Ladder |
| vendor\_system.md | Ghi chú tương thích giữa các hãng |
| README.md | Mô tả chức năng và I/O |
| testcases.json | Các trường hợp kiểm thử |

## 2\. Mitsubishi FX3U I/O mapping

### Digital Inputs

| Address | Symbol | Chức năng |
| --- | --- | --- |
| X000 | DemandRun | Yêu cầu chạy |
| X001 | HighDemand | Nhu cầu cao |
| X002 | StopOK | Điều kiện cho phép chạy |
| X003 | Fault1 | Lỗi bơm 1 |
| X004 | Fault2 | Lỗi bơm 2 |
| X005 | Running1 | Phản hồi chạy bơm 1 |
| X006 | Running2 | Phản hồi chạy bơm 2 |
| X007 | Reset | Reset lỗi |
| X010 | Pref1 | Ưu tiên bơm 1 |
| X011 | Pref2 | Ưu tiên bơm 2 |

### Digital Outputs

| Address | Symbol | Chức năng |
| --- | --- | --- |
| Y000 | Pump1Cmd | Lệnh chạy bơm 1 |
| Y001 | Pump2Cmd | Lệnh chạy bơm 2 |
| Y002 | Alarm1 | Báo lỗi bơm 1 |
| Y003 | Alarm2 | Báo lỗi bơm 2 |
| Y004 | AllPumpsFailed | Cả hai bơm lỗi |
| Y005 | PrefConflict | Xung đột lựa chọn ưu tiên |

### Internal relays

| Address | Symbol | Chức năng |
| --- | --- | --- |
| M0 | StaggerHold | Giữ trạng thái giãn cách |
| M1 | StaggerGap | Khoảng giãn cách |
| M2 | StartReady | Cho phép khởi động |
| M3 | ResetRise | Cạnh lên Reset |
| M4 | Lock1 | Khóa lỗi bơm 1 |
| M5 | Lock2 | Khóa lỗi bơm 2 |
| M6 | DemandRise | Cạnh lên DemandRun |
| M7 | NewCycle | Chu kỳ mới |
| M8 | AutoNewCycle | Chu kỳ tự động mới |
| M9 | RequestActive | Yêu cầu đang hoạt động |
| M10 | ActiveDuty2 | Bơm 2 đang là Duty |
| M11 | NextDuty2 | Bơm 2 là Duty tiếp theo |
| M12 | Desired1 | Yêu cầu chạy bơm 1 |
| M13 | Desired2 | Yêu cầu chạy bơm 2 |
| M14 | Pump1NewStart | Phát hiện khởi động mới bơm 1 |
| M15 | Pump2NewStart | Phát hiện khởi động mới bơm 2 |
| M16 | PrevPump1Cmd | Trạng thái lệnh bơm 1 trước |
| M17 | PrevPump2Cmd | Trạng thái lệnh bơm 2 trước |
| M18 | PrevDemand | DemandRun trước |
| M19 | PrevReset | Reset trước |

## 3\. Native FX3U operating logic

### 3.1 Automatic duty alternation

Khi DemandRun xuất hiện cạnh lên:

- Chu kỳ đầu tiên chọn Pump 1 làm Duty.
- Chu kỳ tiếp theo chọn Pump 2.
- Các chu kỳ sau tiếp tục luân phiên.
- Bộ nhớ Duty được sử dụng để xác định bơm ưu tiên tiếp theo.

### 3.2 Preference inputs

| Pref1 | Pref2 | Kết quả |
| --- | --- | --- |
| OFF | OFF | Automatic alternation |
| ON | OFF | Ưu tiên Pump 1 |
| OFF | ON | Ưu tiên Pump 2 |
| ON | ON | PrefConflict, khóa yêu cầu chạy |

Lựa chọn ưu tiên chỉ áp dụng cho chu kỳ tương ứng.

### 3.3 High-demand operation

Khi HighDemand = ON:

1. Khởi động bơm Duty.
2. Chờ khoảng giãn cách khởi động.
3. Khởi động bơm Standby nếu vẫn có yêu cầu HighDemand.

Khi HighDemand = OFF, bơm bổ sung dừng.

### 3.4 Feedback timeout

Mỗi bơm có timer phản hồi riêng.

- Khi lệnh chạy ON nhưng Running feedback chưa ON, timer bắt đầu đếm.
- Nếu quá 3 giây, bơm bị khóa lỗi.
- Alarm tương ứng được kích hoạt.
- Lệnh chạy bơm lỗi bị ngắt.
- Nếu bơm còn lại khỏe, hệ thống chuyển sang sử dụng bơm đó.

### 3.5 Fault lockout and failover

Hai bit khóa lỗi:

- M4 — Lock1.
- M5 — Lock2.

Khi một bơm lỗi, hệ thống loại bơm đó khỏi lựa chọn Duty/Standby.

Nếu cả hai bơm bị khóa:

Y004 = ON

### 3.6 Edge-qualified reset

Reset sử dụng cạnh lên thông qua M3 ResetRise.

Chỉ xóa khóa lỗi khi:

- Có cạnh lên Reset mới.
- Fault đầu vào tương ứng đã OFF.
- Timer feedback tương ứng không còn báo timeout (Q = FALSE).

Giữ Reset liên tục không tạo thêm sự kiện reset.

### 3.7 Stop behavior

Yêu cầu chạy bị hủy khi xảy ra một trong các điều kiện:

- DemandRun = OFF
- StopOK = OFF
- PrefConflict = ON

Sau khi điều kiện dừng được giải phóng, cần đưa DemandRun xuống OFF rồi ON trở lại để bắt đầu chu kỳ mới.

### 3.8 Start staggering

Timer T2 kiểm soát khoảng cách khởi động.

Sau mỗi cạnh lên của lệnh chạy bơm:

- Bộ điều khiển kích hoạt stagger.
- Timer được sử dụng để trì hoãn lần khởi động tiếp theo.
- Có một scan reset gap.

Khoảng cách danh định là 5 giây. Thời gian thực tế có thể dài hơn do scan cycle.

## 4\. FX3U device ranges and timers

### Địa chỉ được sử dụng

| Device | Địa chỉ trong template | Kiểu đánh địa chỉ |
| --- | --- | --- |
| X | X000–X007, X010–X011 | Octal |
| Y | Y000–Y005 | Octal |
| M | M0–M19 | Decimal |
| T | T0–T2 | Decimal |

FX3U sử dụng hệ địa chỉ X/Y dạng octal. M và T sử dụng địa chỉ decimal.

Theo Mitsubishi FX3U Programming Manual, vùng M0–M499 thuộc nhóm general-purpose auxiliary relays. Cần kiểm tra cấu hình retain để bảo đảm phù hợp với startup cold\_nonretentive.

FX3U-16M chỉ có 8 digital inputs. Template cần 10 inputs nên phải sử dụng CPU có đủ số đầu vào, chẳng hạn dòng FX3U-32M, hoặc bổ sung module mở rộng.

Nguồn 42ccf0ec3a21, pp. 90-96.

### Timer allocation

| Timer | Chức năng | Operand | Thời gian |
| --- | --- | --- | --- |
| T0 | Feedback Pump 1 | K30 | 3 giây |
| T1 | Feedback Pump 2 | K30 | 3 giây |
| T2 | Start staggering | K50 | 5 giây |

FX3U T0–T191 sử dụng timer base 100 ms.

Do đó:

- K30 = 30 × 100 ms = 3 giây.
- K50 = 50 × 100 ms = 5 giây.

Nguồn 42ccf0ec3a21, pp. 100-103.

## 5\. IEC TON interface

IEC 61131-3 định nghĩa TON với bốn thành phần chính.

| Parameter | Data type | Ý nghĩa |
| --- | --- | --- |
| IN | BOOL | Timer enable |
| PT | TIME | Preset time |
| Q | BOOL | Timer elapsed output |
| ET | TIME | Elapsed time |

Nguồn 63b123cc9026, pp. 40-41.

### Phân biệt interface và cách sử dụng trong template

Template Structured Text khai báo ba TON instances.

| Instance | Mục đích | Q được sử dụng | ET được sử dụng |
| --- | --- | --- | --- |
| Feedback Timer 1 | Kiểm tra Pump 1 | Có | Không |
| Feedback Timer 2 | Kiểm tra Pump 2 | Có | Không |
| Stagger Timer | Giãn cách khởi động | Có | Không |

ET là output hợp lệ của IEC TON, nhưng sample không sử dụng output này.

Các TON instances được gọi một lần mỗi scan trong Structured Text.

## 6\. Cross-vendor porting notes

### Mitsubishi FX5

Tài liệu FX5/GX Works3 đề cập các instruction:

- OUT
- OUT T
- SET
- RST
- Edge/pulse instructions

Có thể xây dựng lại logic Duty/Standby bằng symbolic tags và instruction native của FX5.

Cần xác minh:

- CPU model.
- I/O assignment.
- Memory device ranges.
- Timer resolution.
- GX Works3 version và target configuration.

Không có bằng chứng xác nhận mapping địa chỉ FX3U sang FX5 được giữ nguyên.

Nguồn 31932c6bc71b, pp. 55-56.

### Siemens S7-1200

Các thành phần tương ứng:

| Mitsubishi | Siemens |
| --- | --- |
| X inputs | I process image |
| Y outputs | Q process image |
| M internal relays | M bits hoặc DB |
| T timers | IEC TON instances |
| FX3U ladder | TIA Portal LAD |

Siemens S7-1200 sử dụng IEC timer instances và DB theo cấu hình chương trình.

Địa chỉ I/Q phụ thuộc CPU, module và device configuration.

Cần kiểm tra retain configuration và timer instance trong TIA Portal.

File siemens\_lad.md cung cấp hướng dẫn xây dựng network. Đây chưa phải project TIA Portal có thể xác nhận import hoặc compile.

Nguồn 2858fe1bb0a9, pp. 25-28, 81-95.

### CODESYS / IEC 61131-3

Có thể sử dụng program.st làm tài liệu tham khảo để triển khai trong CODESYS.

Các điểm cần thực hiện:

- Sử dụng symbolic I/O variables.
- Khai báo TON instances.
- Gọi từng TON instance một lần mỗi scan.
- Kiểm tra physical I/O mapping.
- Kiểm tra retain/non-retain configuration.
- Kiểm tra runtime và target PLC.

Thư viện hiện chưa có tài liệu CODESYS runtime cụ thể để xác nhận mapping hoặc cấu hình IDE.

IEC TON interface được tham chiếu theo 63b123cc9026, pp. 40-41.

## 7\. Verification status

| Hạng mục | Trạng thái |
| --- | --- |
| Source checked | PASS |
| Software checked | PASS |
| Simulated | PASS |
| GX Works3 compiled | Chưa xác minh |
| TIA Portal compiled | Chưa xác minh |
| CODESYS compiled | Chưa xác minh |
| Hardware tested | Chưa thực hiện |

Các tín hiệu E-stop, overload, dry-run và power interlock cần được triển khai theo cấu hình an toàn thực tế của hệ thống và đưa vào các permissive/fault inputs tương ứng.

## 8\. Source references

| Document ID | Tài liệu | Trang |
| --- | --- | --- |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 90–96 |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 100–103 |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 185–204 |
| 42ccf0ec3a21 | Mitsubishi FX3U Programming Manual | 413–414 |
| 31932c6bc71b | Mitsubishi FX5 Reference | 55–56 |
| 2858fe1bb0a9 | Siemens S7-1200 System Manual V4.6 | 25–28, 81–95 |
| 63b123cc9026 | IEC 61131-3 | 40–41 |

**MCP retrieval status:** list\_sources gặp lỗi KeyError: groups, get\_template không tìm thấy tracking/templates\_done.csv, và search\_manual không thực hiện được do thiếu 60\_index/library.db. Nghiên cứu sử dụng các template và source text có page markers làm phương án truy xuất thay thế. Nếu cần khôi phục FTS, cần chạy python tools/index\_library.py --session Sxx --rebuild với session ID thực tế.

**Kết luận:** Template pump\_duty\_standby cung cấp đầy đủ logic Duty/Standby cho Mitsubishi FX3U, gồm automatic alternation, preference, high demand, feedback timeout, fault lockout, failover, reset và stagger. Đây là cơ sở phù hợp để phát triển các phiên bản FX5, Siemens S7-1200 và CODESYS sau khi xác minh cấu hình phần cứng và runtime của từng nền tảng.
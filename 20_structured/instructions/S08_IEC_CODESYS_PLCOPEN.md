# S08 · Giai đoạn 5.1, gói 2

40 bản ghi mới. 24 hàm, chữ ký và khối IEC Common Elements, 9 cấu trúc ST và 7 khối đọc PLCopen Motion Part 1 v2.0. Cộng với S07, thư viện có 91 bản ghi đã đối chiếu nguồn. Các biến thể ADD/SUB/MUL/DIV/CONCAT được định danh theo chữ ký đầu vào, để tra cứu theo đúng kiểu.

| Nguồn trong kho | Phạm vi |
|---|---|
| `63b123cc9026` | Trang PDF 25, 29–30, 39–41. NE, BCD, 14 dòng bảng thời gian, CTU/CTD/CTUD, TON/TOF/TP, RTC |
| `746a3f0dfafc` | Trang PDF 3–6. Gán, gọi FB, RETURN, IF, CASE, FOR, WHILE, REPEAT, EXIT |
| `adac5d8d5f77` | Trang PDF 73–79. Vị trí, vận tốc, mô-men, trạng thái, chuyển động, thông tin và lỗi trục |

### Đối chiếu CODESYS

| Mục | Bản trích IEC 1996 | CODESYS Standard 3.5.22.0 |
|---|---|---|
| CTU | R, PV/CV kiểu INT. Đếm tới giới hạn PVmax của triển khai. Q dựa trên CV ≥ PV. | RESET, PV/CV kiểu WORD. Tài liệu mô tả PV là giới hạn trên khi đếm. [CTU](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTU.html) |
| CTD | LD nạp PV. PV/CV kiểu INT. Q khi CV ≤ 0. | LOAD nạp PV. PV/CV kiểu WORD. Q khi CV = 0. [CTD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTD.html) |
| CTUD | R ưu tiên hơn LD. PV/CV kiểu INT. QD khi CV ≤ 0. | RESET/LOAD, PV/CV kiểu WORD, QD khi CV = 0. Trang hãng không nêu ưu tiên khi hai yêu cầu đồng thời, cần kiểm tra runtime. [CTUD](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTUD.html) |
| TON/TOF/TP | IN/PT, Q/ET. Dùng biểu đồ IEC để tra cạnh và trễ. | Cùng tên chân chính và kiểu BOOL/TIME. [TON](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TON.html), [TOF](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TOF.html), [TP](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TP.html) |
| RTC | Sơ đồ dùng IN, mô tả ghi EN. CDT hợp lệ trong thời gian cho phép. | Chữ ký dùng EN. Tài liệu mô tả CDT trở về mốc thời gian gốc ở cạnh xuống. [RTC](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Miscellaneous/RTC.html) |
| Cộng/trừ thời gian | Bảng 30 liệt kê các chữ ký TIME, DATE, TOD, DT. | Đối chiếu các cặp +/− trong bảng của hãng. CODESYS mô tả giá trị TIME/LTIME âm là không xác định. [ADD](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_add.html), [SUB](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_sub.html) |
| Tách DATE/TOD từ DT | DATE_AND_TIME_TO_DATE và DATE_AND_TIME_TO_TIME_OF_DAY. | DT_TO_DATE và DT_TO_TOD. [Chuyển kiểu ngày giờ](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_date_to.html) |

Không thay IEC CTU bằng profile CTU bão hòa tại PV của Giai đoạn 4. Với các khối Motion, kiểm tra cờ Valid và chân mở rộng E của bản cài. Tên/kiểu từ tài liệu PLCopen không mặc định là giao diện CODESYS SoftMotion.

Ví dụ LD là ký hiệu đấu chân. Các câu lệnh ST có ví dụ ST theo cú pháp riêng. Đã kiểm tra schema và nguồn, chưa biên dịch trên IDE hoặc chạy PLC.

Gói tiếp theo tập trung các khối PLCopen Motion điều khiển trục và đối chiếu SoftMotion có ghi phiên bản. Ba tài liệu nguồn vẫn INDEXED vì chỉ trích theo phạm vi ghi trên.

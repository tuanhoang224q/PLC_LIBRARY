# Siemens S7-1200 — Lệnh cơ bản, giai đoạn 5.4, gói 1

Bộ 56 bản ghi dựa trên *SIMATIC S7-1200 Programmable Controller System Manual V4.6*, mã tài liệu `2858fe1bb0a9`, trang PDF vật lý 193–224. Phạm vi gồm các mục 8.1–8.5.8 đến hết LIMIT. LAD được ghi là LD và SCL được ghi là ST. Các ví dụ LD mô tả rung, còn ví dụ ST dùng cú pháp SCL với các tag minh họa.

| Nhóm | Trang PDF | Số bản ghi |
|---|---:|---:|
| Bit logic | 193–200 | 18 |
| Timer | 201–208 | 12 |
| Counter | 209–214 | 3 |
| So sánh | 214–218 | 10 |
| Toán học | 218–224 | 13 |
| **Tổng** | **193–224** | **56** |

## Các mục bỏ qua

- Tiếp điểm thường mở và thường đóng (trang 193) có ký hiệu LAD đồ họa và tên mô tả, không có mnemonic của phần tử trong lớp văn bản. `NOT` ở trang 194 là phần tử đảo power flow riêng.
- Cuộn thường và cuộn đảo (trang 195) được bỏ qua. Trang này minh họa hai cuộn LAD bằng ký hiệu đồ họa và trình bày các hộp FBD tương ứng với ký hiệu `=` và `/=`.
- Mục 8.4.4 về Variant và mảng (trang 216–218) nằm ngoài phạm vi. Các lệnh thuộc mục này là `EQ_Type`, `NE_Type`, `EQ_ElemType`, `NE_ElemType`, `IS_NULL`, `NOT_NULL` và `IS_ARRAY`.

## Chi tiết riêng của S7-1200

- Mỗi IEC timer cần dữ liệu instance kiểu `IEC_Timer` trong DB. Ví dụ SCL gọi qua instance DB. Có thể bố trí cấu trúc timer trong global DB hoặc multi-instance DB để cấu hình Retain. `TIME` lưu theo mili giây dưới dạng DInt. Timer xử lý PT âm thành 0.
- TONR giữ thời gian đã đếm khi IN tắt và tiếp tục khi IN bật lại. Trên hộp TONR, R bằng 1 đưa thời gian đã đếm và Q về 0. Các cuộn TP, TON, TOF và TONR nằm cuối mạng LAD. Cuộn RT reset ELAPSED và cuộn PT nạp PRESET.
- PV và CV của counter hỗ trợ `SInt`, `Int`, `DInt`, `USInt`, `UInt`, `UDInt`. Với CTD, bản ghi lấy điều kiện Q từ mô tả riêng ở bảng 8-26 (CV ≤ 0), vì bảng 8-24 gộp Q với QU theo điều kiện CV ≥ PV.
- Với phép so sánh giá trị và phạm vi, chọn kiểu dữ liệu trên phần tử lệnh LAD/FBD. Các giá trị so sánh phải cùng kiểu theo bảng tương ứng. OK và NOT_OK kiểm tra Real hoặc LReal theo điều kiện hợp lệ nêu ở trang 216.
- Bộ bản ghi đã đối chiếu nguồn, chưa biên dịch trong TIA Portal và chưa chạy trên PLC.

## Gói 2 (S21)

Bộ 46 bản ghi dựa trên cùng tài liệu `2858fe1bb0a9`, trong phạm vi trang PDF vật lý 227–302, mục 8.6–8.10. LAD được ghi là LD, SCL là ST và FBD là FBD. Ví dụ LD mô tả rung, ví dụ ST dùng cú pháp SCL. Bộ bản ghi đã đối chiếu nguồn, chưa biên dịch trong TIA Portal và chưa chạy trên PLC.

| Nhóm | Trang PDF | Số bản ghi |
|---|---:|---:|
| Sao chép và điền dữ liệu (`data_transfer`) | 227–229, 235–236, 250–251 | 6 |
| Chuyển đổi (`conversion`) | 261–262, 266–269 | 7 |
| Điều khiển chương trình (`program_control`) | 273–277, 280–287 | 11 |
| Câu lệnh SCL (`st_statement`) | 288–294 | 9 |
| Logic từ và chọn giá trị (`word_logic`) | 294–299 | 9 |
| Dịch và quay bit (`shift`) | 300–301 | 4 |
| **Tổng** | **227–302** | **46** |

### Chưa trích – gói tùy chọn

- 8.6.2–8.6.3 Deserialize và Serialize.
- 8.6.5–8.6.8 SCATTER, GATHER và các biến thể.
- 8.6.10 Đọc và ghi vùng nhớ, gồm PEEK và POKE.
- 8.6.11 Lệnh Variant, 8.6.12 lệnh mảng và 8.6.13 lệnh cũ.
- 8.7.2 Bảng hàm chuyển đổi SCL và 8.7.6 chuyển đổi Variant.
- 8.8.5 ENDIS_PW.

MOVE_BLK_VARIANT trong 8.6.1 nằm ngoài danh sách lệnh của gói này.

### Chi tiết riêng của S7-1200

- MOVE_BLK xếp hàng và có thể xử lý ngắt trong khi sao chép. Phần tử cuối đã chuyển là đầy đủ và nhất quán tại đích. Sao chép tiếp tục sau khi OB ngắt kết thúc. UMOVE_BLK xếp hàng ngắt và xử lý sau khi hoàn tất sao chép.
- SCALE_X tính `OUT = VALUE × (MAX − MIN) + MIN`, với VALUE kiểu Real hoặc LReal nên nằm trong khoảng 0.0 đến 1.0. NORM_X tính `OUT = (VALUE − MIN) / (MAX − MIN)`, cho OUT kiểu Real hoặc LReal trong khoảng 0.0 đến 1.0 khi VALUE nằm giữa MIN và MAX và MAX > MIN. Ngoài khoảng đầu vào, phép tính có thể cho kết quả ngoài khoảng mong muốn.
- ROUND chọn số nguyên gần nhất và chọn số chẵn khi giá trị nằm đúng giữa hai số nguyên. TRUNC cắt phần thập phân theo hướng về 0.
- JMP và JMPN nhảy tới lệnh đầu tiên sau LABEL. Nhãn duy nhất trong khối, đích và điểm nhảy cùng khối. Có thể nhảy tiến hoặc lùi và nhiều điểm nhảy có thể dùng chung nhãn. GOTO trong SCL có thể nhảy từ bên trong vòng lặp, nhưng không thể nhảy vào thân vòng lặp.
- RE_TRIGR khởi động lại watchdog của scan hiện tại. Từ firmware 2.2, lệnh dùng được trong mọi OB và giới hạn kéo dài là 10 lần thời gian chu kỳ tối đa đã cấu hình. Khi hết hạn và có OB 80, CPU thực thi OB này. Khi không có OB 80, lần hết hạn thứ hai trong cùng scan đưa CPU về STOP.
- GET_ERROR trả cấu trúc chi tiết lỗi và GET_ERROR_ID trả mã lỗi. Khi đặt một trong hai lệnh trong khối, lỗi được xử lý cục bộ và CPU không ghi lỗi đó vào bộ đệm chẩn đoán. Lần gọi đầu đọc lỗi đầu tiên kể từ lúc bắt đầu khối, các lần sau đọc lỗi đầu tiên kể từ lần gọi trước. Mỗi lần gọi cho phép hệ thống bắt lỗi tiếp theo.

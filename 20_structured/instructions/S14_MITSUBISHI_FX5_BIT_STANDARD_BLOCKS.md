# Mitsubishi FX5 | Xử lý bit và khối chức năng chuẩn

S14 bổ sung 60 bản ghi từ manual JY997D55801-AC, mã tài liệu `31932c6bc71b`. Đây là gói thứ năm trong phạm vi FX5 của Giai đoạn 5.2.

| Nhóm | Mục mới | Trang PDF từ 1 |
| --- | ---: | --- |
| Logic word dạng hai toán hạng | 16 | 64–65, 286, 288, 293, 295, 300, 302, 307, 309 |
| Xử lý bit và reset dải | 12 | 314–323 |
| Tiếp điểm so sánh 32 bit không dấu | 18 | 58, 198–199 |
| Hàm và khối chuẩn | 14 | 1335, 1337, 1339, 1374–1387, 1391–1396 |

- `DXOR D10 D30` đọc cặp nguồn D10–D11 và cặp đích D30–D31 rồi ghi kết quả vào cặp đích. Cùng mnemonic có bản ghi ba toán hạng cho Ladder, ST và FBD/LD.
- `BSETP D30 K6` trong Ladder đặt bit 6 tại D30. ST gọi `BSETP(X0, 6, D30)`. `BRST(P)` và `BKRST(P)` cũng đặt địa chỉ đích trước chỉ số hoặc số lượng trong Ladder, sau chỉ số hoặc số lượng trong ST.
- `DTEST D10 K20 M20` sao chép bit 4 của D11 vào M20. `ORD>_U` so sánh theo miền 0 đến 4294967295.
- Nhóm chuẩn gồm `SEL`, `MIN`, `MAX`, `LIMIT`, hai khối chốt, hai khối phát hiện cạnh, ba bộ đếm và ba timer. Timer chuẩn của hãng trong gói này dùng bước 100 ms. Khai báo instance riêng cho từng khối.

## Kết quả và phạm vi

287 mục qua kiểm tra schema, chữ ký và nguồn. Năm gói đã đối chiếu ảnh PDF của 29/287 mục, gồm 6 mẫu ở S14. Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC.

Danh mục mở rộng ghi nhận 18 tiếp điểm so sánh 16 bit không dấu và 36 biến thể so sánh khối, gồm bản có dấu theo cạnh lên và các bản không dấu. Các nhóm này còn để tra ngay trong manual tại trang PDF 58–59, 195–197 và 208–213. Giai đoạn tiếp theo là 5.3, tập trung khác biệt của Mitsubishi FX3 và FX1/FX2 so với FX5.

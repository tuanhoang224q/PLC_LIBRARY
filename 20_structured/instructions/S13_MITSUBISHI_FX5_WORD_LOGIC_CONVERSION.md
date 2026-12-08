# Mitsubishi FX5 | Biến thể số học, logic word và chuyển đổi dữ liệu

Giai đoạn 5.2 gói 4 bổ sung 60 bản ghi có ví dụ Ladder và ST từ manual JY997D55801-AC, mã tài liệu `31932c6bc71b`. Mỗi bản ghi ghi rõ toán hạng, cách thực thi và trang nguồn.

| Nhóm | Mục mới | Trang PDF từ 1 | Phạm vi |
| --- | ---: | --- | --- |
| Số học | 28 | 218–253 theo từng lệnh, 281–285 | 4 biến thể cạnh lên của cộng/trừ có dấu, 16 biến thể cộng/trừ/nhân/chia không dấu, 8 biến thể tăng/giảm không dấu |
| Logic theo word | 16 | 287, 289, 294, 296, 301, 303, 308, 310 | AND, OR, XOR và XNOR 16/32 bit, dạng ba toán hạng |
| Chuyển đổi BCD | 8 | 324–331 | `BCD(P)`, `DBCD(P)`, `BIN(P)`, `DBIN(P)` |
| Đảo bit và đổi byte | 8 | 407–409, 423–424 | `CML(P)`, `DCML(P)`, `SWAP(P)`, `DSWAP(P)` |

- Hậu tố `P` chạy ở cạnh lên. Khi kết hợp không dấu, chữ `P` đứng trước `_U`, ví dụ `DIVP_U`.
- `DIV_U K7 K2 D30` ghi thương 3 ở D30 và số dư 1 ở D31. `DDIV_U` dùng cặp D30–D31 cho thương và D32–D33 cho số dư. Hai dạng cần số chia khác 0.
- `WAND D10 D14 D30` thực hiện AND từng bit của hai word nguồn và ghi kết quả vào D30. Trong ST, gọi `WAND(X0, D10, D14, D30)` và nhận kết quả ENO.
- `BCD` mã hóa số 1234 thành mẫu bit H1234. `BIN` giải mã H1234 về số 1234. Kiểm tra từng nhóm 4 bit nằm trong 0–9 trước khi giải mã.
- `DSWAPP D30` đổi hai byte trong từng word D30 và D31 một lần ở cạnh lên. Ví dụ D30 từ H1234 thành H3412 và D31 từ H5678 thành H7856.

227 mục FX5 đạt kiểm tra schema và nguồn. Kết quả đối chiếu 6 mẫu PDF của gói này nằm trong `tracking/s13_review_sample.json`. Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC.

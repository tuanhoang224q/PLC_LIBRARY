# Mitsubishi FX5 | So sánh và số học có dấu

Giai đoạn 5.2 gói 3 bổ sung 60 bản ghi. Mỗi JSON có ký hiệu, toán hạng, ví dụ và trang PDF nguồn theo JY997D55801-AC, mã tài liệu `31932c6bc71b`.

| Nhóm | Mục mới | Trang PDF (từ 1) | Cách dùng |
| --- | ---: | --- | --- |
| Tiếp điểm so sánh có dấu | 36 | 58, 195–199 | `LD` ở đầu rung, `AND` mắc nối tiếp và `OR` mắc song song. Các tiền tố `LDD`, `ANDD`, `ORD` dùng cho dữ liệu 32 bit. |
| So sánh khối có dấu | 12 | 59, 208–213 | `BKCMP` dùng dữ liệu 16 bit. `DBKCMP` dùng dữ liệu 32 bit. Mỗi cặp phần tử ghi một bit kết quả. |
| Cộng, trừ, nhân, chia có dấu | 12 | 218–219, 224–225, 230–231, 236–237, 240–241, 244–245, 248–249, 252–253 | Cộng/trừ theo mức. Nhân/chia có cả biến thể theo mức và theo cạnh lên `P`. |

Ví dụ so sánh bốn cặp số 32 bit. Dành D10–D17 và D30–D37 cho nguồn, M20–M23 cho kết quả.

```text
Ladder: X0 → DBKCMP<> D10 D30 M20 K4
ST:     eno_result := DBKCMP_NE(X0, D10, D30, 4, M20);
```

Trong Ladder, đích đứng trước số phần tử. Trong ST, số phần tử đứng trước đích và EN đứng đầu. Các lệnh so sánh gốc ở ST yêu cầu GX Works3 từ 1.035M theo manual. Ví dụ ST trong nhóm tiếp điểm dùng biểu thức tương đương với rung.

| Lệnh | Vùng đích khi bắt đầu từ D30 |
| --- | --- |
| `ADD`, `SUB` | D30 |
| `DADD`, `DSUB`, `MUL(P)` | D30–D31 |
| `DMUL(P)` | D30–D31 chứa 32 bit thấp, D32–D33 chứa 32 bit cao |
| `DIV(P)` | D30 chứa thương, D31 chứa số dư |
| `DDIV(P)` | D30–D31 chứa thương, D32–D33 chứa số dư |

Bốn lệnh cơ bản `ADD`, `SUB`, `MUL`, `DIV` dùng trong Ladder. Các hàm chuẩn cùng tên có chữ ký riêng trong ST. Ví dụ chia dùng số chia khác 0 và thương nằm trong miền biểu diễn của đích.

Kiểm tra schema và nguồn cho toàn bộ 167 mục FX5. Mẫu 6/60 mục mới được đối chiếu ảnh PDF trong `tracking/s12_review_sample.json`. Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC.

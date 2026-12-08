# S11 · Mitsubishi FX5, gói 2 Giai đoạn 5.2

59 bản ghi mới theo manual JY997D55801-AC, `doc_id=31932c6bc71b`. Tất cả số trang dưới đây là số thứ tự trang PDF. Gộp với S10, nhóm Mitsubishi FX5 có 107 bản ghi.

| Nội dung | Mục | Trang PDF |
|---|---:|---|
| Dịch bit và word, SFT đến WSFL(P) | 22 | 165–184 |
| Master control và kết thúc/dừng sequence | 5 | 185–194 |
| So sánh xuất ba bit, CMP/DCMP/ZCP/DZCP | 16 | 200–207 |
| Tăng/giảm tại chỗ có dấu, 16/32 bit | 8 | 281–285 |
| MOV/DMOV/BMOV/FMOV và dạng P | 8 | 403–406, 413–416 |

### Các điểm cần giữ khi sinh chương trình

- CMP/DCMP dùng `d` khi s1 > s2, `d+1` khi bằng và `d+2` khi s1 < s2. Với ZCP/DZCP, ba bit lần lượt phản ánh s3 ở dưới, trong và trên dải. Dải giữa gồm cả hai biên. Ba bit giữ kết quả trước nếu lệnh không chạy. Nếu ứng dụng cần phân biệt dữ liệu cũ và mới, dùng điều kiện hợp lệ hoặc reset có chủ đích.
- Hậu tố `_U` chọn so sánh không dấu. Biến thể `P` thực thi một lần theo cạnh lên. Các biến thể tăng/giảm trong gói này là dạng có dấu.
- Với các lệnh dịch SFTR/SFTL/WSFR/WSFL, Ladder dùng `s,d,n1,n2`, ST dùng `EN,s,n1,n2,d`. `n2` không vượt `n1`. Nguồn điền và dãy đích của phép dịch không được chồng lấn.
- BMOV chuyển một dãy phần tử, FMOV điền cùng một giá trị. Cả hai dùng `s,d,n` trong Ladder và `EN,s,n,d` trong ST. BMOV có quy tắc riêng khi nguồn và đích chồng lấn.
- MC/MCR phân vùng thực thi. Trạng thái khi MC OFF phụ thuộc loại thiết bị và một số lệnh điều khiển vẫn chạy. END và FEND được mô tả ở Ladder. STOP tác động toàn CPU và đưa ngõ ra Y về trạng thái reset.

59 mục qua kiểm tra schema, chữ ký và nguồn, trong đó 6 mục chọn ngẫu nhiên được đối chiếu trực tiếp ảnh PDF. Các ví dụ chưa qua biên dịch GX Works3 hoặc kiểm thử PLC.

Gói kế tiếp ưu tiên các tiếp điểm so sánh và so sánh khối chưa làm ở trang PDF 195–199, 208–213, rồi cộng/trừ/nhân/chia nhị phân ở trang 214–253. [Manual Mitsubishi FX5](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d55801/jy997d55801ac.pdf)

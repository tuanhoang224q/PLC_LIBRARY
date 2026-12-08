# S10 · Mitsubishi FX5, gói 1 Giai đoạn 5.2

48 bản ghi từ chương 6 của manual JY997D55801-AC, `doc_id=31932c6bc71b`, trang PDF vật lý 120–164. Ký hiệu và thứ tự thực thi Ladder đối chiếu với JY997D55701-M, `doc_id=51d7829ad405`, trang PDF 44–45 cho các mục liên quan.

| Nhóm | Mục |
|---|---:|
| Tiếp điểm cơ bản và tiếp điểm xung, gồm xung phủ định | 18 |
| Ghép khối, giữ kết quả và biến đổi kết quả logic | 8 |
| OUT/SET/RST thông thường, coil xung, đảo trạng thái | 8 |
| Timer thường và timer tích lũy | 6 |
| Counter C và long counter LC | 2 |
| Annunciator | 6 |

- Timer FX5 chọn độ phân giải theo lệnh. OUT dùng 100 ms, OUTH dùng 10 ms và OUTHS dùng 1 ms. Ví dụ 1 giây tương ứng preset 10, 100, 1000. T về 0 khi rung OFF, còn ST giữ thời gian đã đếm. Bảng thiết lập và phần xử lý ghi cận dưới khác nhau, nên mẫu dùng từ 1 đến 32767 và ghi chú K0 cần kiểm tra riêng.
- OUT C và OUT LC tăng theo cạnh lên. Bảng FX5 ghi preset không dấu 16 bit cho C và 32 bit cho LC. ST dùng OUT_C cho cả hai, phân biệt Coil. Đếm LC có dấu hoặc tốc độ cao theo cấu hình dùng UDCNTF và sẽ nằm ở gói khác.
- Tiếp điểm phủ định xung cho TRUE ở các chu kỳ ngoại trừ cạnh đã chỉ định. PLS/PLF ghi một bit xung, còn MEP/MEF chuyển toàn bộ kết quả logic phía trước thành xung. ALT đảo theo chu kỳ khi điều kiện ON, ALTP đảo theo cạnh lên.
- ANB/ORB chỉ ghi ví dụ Ladder theo hỗ trợ của manual. LD/LDI/AND/ANI/OR/ORI có biểu thức ST tương đương. Các ví dụ dùng cú pháp FX5 của manual và cần xác minh với CPU/project trước khi biên dịch. Bộ chuyển Ladder-IR của giai đoạn 4 có profile FX3U riêng.

Kiểm tra S10 gồm schema, tính duy nhất, kiểm tra SHA-256 và trang nguồn, cùng 5/48 mục lấy mẫu đối chiếu PDF. Chưa chạy GX Works3 hoặc PLC.

Gói tiếp theo bắt đầu từ các lệnh Sequence sau trang PDF 164 và các lệnh cơ bản theo thứ tự nguồn, ưu tiên so sánh, chuyển dữ liệu và số học. Tham chiếu [manual FX5 JY997D55801-AC](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d55801/jy997d55801ac.pdf).

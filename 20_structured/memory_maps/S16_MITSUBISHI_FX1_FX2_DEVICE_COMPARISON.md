# Mitsubishi FX1 và FX2 | Timer, bộ đếm và vùng latch

Bảng gói 2 đối chiếu 57 vùng thuộc các nhóm M, S, T, C và D. FX1S và FX1N có hồ sơ riêng. FX2N và FX2NC dùng chung hồ sơ trong phạm vi bảng dưới đây. Các thông số I/O và mở rộng tra theo manual của đúng CPU.

| Nội dung | FX1S | FX1N | FX2N / FX2NC |
| --- | --- | --- | --- |
| Timer thông thường | T0–T31 bước 100 ms. T32–T62 bước 100 ms khi M8028 OFF, 10 ms khi ON. T63 bước 1 ms. | T0–T199 bước 100 ms. T200–T245 bước 10 ms. | Cùng các dải thời gian của FX1N. T192–T199 là routine timer 100 ms. |
| Timer tích lũy | Manual liệt kê đến T63, đều là timer thường. | T246–T249 bước 1 ms. T250–T255 bước 100 ms. Giữ giá trị bằng tụ sau mất nguồn. | Cùng địa chỉ và độ phân giải của FX1N. Manual phần cứng cho thấy nguồn dự phòng bằng pin. |
| Bộ đếm nội 16 bit | C0–C15 thường, C16–C31 EEPROM. | C0–C15 thường, C16–C31 EEPROM, C32–C199 giữ bằng tụ. | C0–C99 thường, C100–C199 latch mặc định. Hai vùng có thể đổi latch qua tham số. |
| Bộ đếm nội 32 bit | Phạm vi đếm nội trong bảng dùng bộ đếm 16 bit. | C200–C219 thường, C220–C234 giữ bằng tụ. | C200–C219 thường, C220–C234 latch mặc định. Hai vùng có thể đổi latch qua tham số. |
| Bộ đếm tốc độ cao | C235–C255, EEPROM, phụ thuộc ngõ vào và chế độ đếm. | C235–C255, EEPROM, phụ thuộc ngõ vào và chế độ đếm. | C235–C255, có tham số latch. Xác nhận dải, số kênh đồng thời và cách gán ngõ vào trước khi chuyển. |
| Relay M/S | M384–M511 và S0–S127 EEPROM. | M384–M511 và S0–S127 EEPROM. M512–M1535 và S128–S999 giữ bằng tụ. | M500–M1023 và S500–S999 latch mặc định theo tham số. M1024–M3071 latch cố định. |
| Thanh ghi D | D0–D127 thường. D128–D255 EEPROM. | D0–D127 thường. D128–D255 EEPROM, D256–D7999 giữ bằng tụ. | D0–D199 thường, D200–D511 latch mặc định theo tham số, D512–D7999 latch cố định. |

Trên FX1S, `T32 K100` tương ứng **10 giây khi M8028 OFF** và **1 giây khi M8028 ON**. Khi chuyển sang FX5U, xác định điều kiện đổi bước trong chương trình cũ rồi chọn `OUT T` hoặc `OUTH T` tương ứng. Hành vi routine cần kiểm tra tham số của CPU đích. Với bộ đếm 32 bit, đối chiếu chiều đếm và preset trước khi dùng LC. [Bảng timer của Mitsubishi](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d88101/jy992d88101e.pdf#page=88) · [Hướng dẫn chuyển đổi FX3–FX5](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d66201/jy997d66201p.pdf#page=108)

Manual phần cứng FX1S và FX1N nêu dữ liệu thiết bị EEPROM được lưu khi tắt nguồn sau khi PLC đã bật ít nhất 5 phút. Riêng vùng giữ bằng tụ của FX1N có mức tối đa 10 ngày ở 25 °C và cần 30 phút cấp nguồn để sạc lại theo manual. [FX1S Hardware Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d83901/jy992d83901p.pdf#page=34) · [FX1N Hardware Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d89301/jy992d89301r.pdf#page=50)

## Cách xử lý khác biệt giữa tài liệu hãng

- `T250–T255` của FX2N/FX2NC. Bảng Device & Common dùng nhãn giữ bằng tụ, còn bảng phần cứng FX2N và FX2NC chỉ ra pin dự phòng cho cả T246–T249 và T250–T255. Hồ sơ dùng phân loại theo bảng phần cứng. [FX2N Hardware Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d66301/jy992d66301s.pdf#page=144) · [FX2NC Hardware Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d76401/jy992d76401m.pdf#page=135) · [Device & Common](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d26001/jy997d26001l.pdf#page=51)
- `D512–D7999` của FX2NC. Bảng hướng dẫn thay thế ghi `variable`, còn Device & Common nêu latch cố định cho cả FX2N và FX2NC. Bảng phần cứng FX2NC đặt vùng này ngoài nhóm latch đổi bằng tham số. Hồ sơ dùng latch cố định. [Device & Common](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d26001/jy997d26001l.pdf#page=97) · [FX2NC Hardware Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy992d76401/jy992d76401m.pdf#page=136) · [Hướng dẫn thay thế FX2NC](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d48001/jy997d48001a.pdf#page=43)

57/57 vùng khớp biên địa chỉ và 6/57 mẫu ngẫu nhiên đã đối chiếu ảnh PDF. Báo cáo `tracking/s16_memory_map_validation.json` lưu trang cho từng vùng, các kiểm tra bổ sung và hash SHA-256. Bảng chưa được xác minh bằng GX Works hoặc PLC.

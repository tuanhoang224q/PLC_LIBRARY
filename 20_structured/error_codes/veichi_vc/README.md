# VEICHI VC — Mã lỗi S30

Nguồn duy nhất: doc_id 8d9225e42bea, trang PDF vật lý.

- Appendix E tr.375–376: 37 mã thập phân có nghĩa, gồm mã 0 (không lỗi). Bỏ qua Reserved 1–9, 46–59, 71.
- Appendix D tr.374: 19 mã hex có nghĩa; bỏ qua 0x21, 0x25 (Reserved).
- Appendix B tr.361, 363, 365: 9 bản ghi bit lỗi nhận (bit 3/4/5 của SD105/125/145). Code giữ nguyên nhãn Bit 3/4/5 trong bảng, radix text; phân biệt thanh ghi bằng id và name. Bit 0–2 là trạng thái hoàn thành, bit 6–15 Reserved.
- Tổng 65 JSON. Severity phân loại theo tác động bảng; vendor_defined khi không xác định. Không suy diễn ô Description trống hay reset.

## Thanh ghi và cờ liên quan

Tr.39–41, 341–342, 357–358: SD3/SD03 giữ mã hệ thống nghiêm trọng nhất, SM3 báo lỗi hệ thống. SD20–SD24 FIFO 5 mã lỗi thực thi gần nhất (chỉ push khi mã mới khác SD20); SD20 giữ mã sau khi SM20 reset. Appendix B tr.357 chỉ hiện SD20–SD23, tr.40 xác nhận SD24. SM21 báo overflow chỉ số element, SM22 báo tham số bất hợp lệ; SD25/26 lưu số module/chip I/O sai, giá trị ban đầu 255. Chúng là cờ/chỉ số chẩn đoán, không phải bảng mã độc lập. SM190–193 là cờ bus/RTC (tr.347–348); SM140–171 cờ lỗi station 0–31 (tr.347).

Tr.346, 361, 363, 365: SD113/133/153 là mã lỗi Modbus PORT0/1/2 theo Appendix B; SM126/136 báo lỗi PORT1/2. SD134/154 cũng được ghi Error code for Modbus master station, giá trị 0 khi không lỗi. Appendix D nói tới detailed error code element nhưng không gán rõ địa chỉ; không tự khẳng định SD134/154 là thanh ghi chi tiết. Tr.200 còn dùng SD113 (SD123) cho inter-character timeout, cần rà PDF.

## Mâu thuẫn cần rà PDF

- Tr.39 dẫn Appendix F cho System error codes, thực tế Appendix E tr.375–376.
- Tr.202–203 bảng MODRW dùng mã thập phân: 17 Reserved so với Appendix D 0x11 lỗi frame; 26 CRC/LRC so với 0x20 (32 decimal); 28–30 so với 0x22–0x24; 32/33/34 về non-modifiable/password so với 0x26/0x27. Không coi hai bảng là cùng không gian mã hoặc tự sửa cách đánh số. MODRW ngoài phạm vi Appendix A/B/D/E; chưa tạo bản ghi riêng.
- Tr.375 mã 24 ghi EEPROM read/read; tr.376 mã 65–69, 72–78 có ô Description trống trong text, cần xem ô gộp trên PDF.
- Tr.358 SD34 ghi nhỏ hơn 100 và nhỏ hơn 1000 đều bị quy về giới hạn khác nhau; không suy diễn miền clamp.

Chưa thử phần cứng, chưa rà hình PDF. Format có thể xóa toàn bộ dữ liệu và chương trình (tr.41).

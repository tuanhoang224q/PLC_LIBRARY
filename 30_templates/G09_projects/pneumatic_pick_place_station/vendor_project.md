# Chuyển đổi trạm gắp đặt khí nén theo hãng

Giữ thứ tự network trong IR, một task tuần hoàn, cold start không lưu. Ánh xạ I/O theo bảng README. Xác minh CPU/module, nguồn điện và mạch khí thực tế trước khi đấu nối.

## S7-1200

- Dùng I0.0-I1.7 và Q0.0-Q1.3 theo bảng dự án nguồn `6c11a7ce365e`, trang PDF 1, 3, 5, 7; bổ sung PressureOK tại I2.0 nếu module có chân tương ứng. Giữ M tương đương trong README; bước và cạnh chuyển dùng vùng M mới. Cấu hình M/DB không lưu theo cold start, nguồn `2858fe1bb0a9`, trang 82.
- Dùng các instance TON IEC độc lập, mỗi instance gọi một lần/scan, PT 8 s, 300 ms hoặc 1 s theo IR. Đọc Q sau khi gọi. Nguồn `2858fe1bb0a9`, trang 201-206.
- Dùng DINT cho bộ đếm trong DB, ADD khi Complete và so sánh ngưỡng bão hòa. Nguồn `2858fe1bb0a9`, trang 214, 219-220. Kiểm tra enable và giữ giá trị khi không có lệnh.
- Tái tạo network từ `siemens_lad.md`; cấu hình startup, kiểm tra các instance DB và build trên TIA Portal.

## Mitsubishi FX3U

- X/Y cơ số tám, M0-M47 relay nội, D0-D5 chứa ba DINT. Đối chiếu bảng thiết bị và vùng không lưu `42ccf0ec3a21`, trang 90-109; cấu hình khởi tạo theo IR và exporter.
- T0-T9 cơ sở 100 ms, K80; T10/T11 K3; T12 K10. Nguồn `42ccf0ec3a21`, trang 100-103.
- Tiếp điểm, nhánh, coil theo `42ccf0ec3a21`, trang 185-204; SET/RST trang 216-217. Giữ thứ tự hủy chu trình vì lỗi trước điều kiện chuyển.
- DADD, DMOV, so sánh số nguyên 32 bit theo `42ccf0ec3a21`, trang 251-253, 273-276, 656-657. Dùng danh sách mnemonic `program.fx3u.il` để nhập/chuyển Ladder theo khả năng IDE.

## Mitsubishi FX5U

- Tái tạo tag và network trong GX Works3. OUT, OUT T, SET, RST theo `31932c6bc71b`, trang 55-56; DADD theo trang 230-231. Xác nhận lệnh so sánh, chuyển dữ liệu và vùng nhớ với manual của CPU đích trước khi tái tạo phần bão hòa.
- Đối chiếu cấu hình địa chỉ, thời cơ sở timer và vùng không lưu trên CPU đích; giữ thời gian vật lý PT và quan hệ IN/Q.

## CODESYS

- Tham khảo ST và PLCopen XML sinh từ IR, sử dụng một task tuần hoàn. Đối chiếu thư viện Standard, TON và ánh xạ thiết bị của runtime. TON và ADD theo IEC `63b123cc9026`, trang 40-41 và 26.
- Bit trạng thái, nhớ cạnh, Alarm và DINT giữ giữa scan nhưng không lưu qua cold start. Kiểm tra thực thi có điều kiện, thứ tự network, kiểu toán hạng và khởi tạo trong IDE.

Các hướng dẫn chỉ phục vụ chuyển đổi phần mềm. Dừng khẩn, khóa liên động phần cứng, chống rơi và giữ tải khi mất khí phải độc lập với PLC điều khiển.

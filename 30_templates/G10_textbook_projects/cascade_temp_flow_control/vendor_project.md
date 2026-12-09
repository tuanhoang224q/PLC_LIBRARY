# Ánh xạ dự án cascade

Giữ thứ tự rung, hai timer lấy mẫu và một timer giám sát độc lập, gọi mỗi scan. Tag và địa chỉ đề xuất trong README. Adapter AI/AO chịu trách nhiệm chuẩn hóa dòng và diagnostic theo module thực tế.

## S7-1200

- Tạo I0.0-I0.4, Q0.0-Q0.7, M0.0-M1.7 và DB tag DINT/IEC TON riêng theo bảng README. Cấu hình process image, DB không lưu, tránh byte system/clock memory; `2858fe1bb0a9` trang PDF 81-95.
- Dựng IEC TON PT T#1000ms/T#100ms theo `2858fe1bb0a9` trang 201-206. Tái tạo các network trong siemens_lad.md; giữ điều kiện EN cho DIV và thứ tự tracking. NORM_X/SCALE_X là lựa chọn chuẩn hóa analog khi triển khai adapter, trang 268-269. Kiểm tra phép chia DINT cắt về 0, kiểu toán hạng và LIMIT trên CPU đích.

## Mitsubishi FX3U

- X000-X004, Y000-Y007, M0-M15, T0-T2, D0-D53 theo bảng; X/Y cơ số tám, DINT chiếm cặp D. T0-T2 cơ sở 100 ms, K10/K1/K10; `42ccf0ec3a21` trang 90-105. Không dùng vùng tạm exporter M7000-M7679, D7000-D7999.
- Mnemonic LD/LDI/ANB/ORB/OUT theo trang 185-204; DMOV trang 251-253; DADD/DSUB/DMUL/DDIV trang 273-282; so sánh DINT và DLIMIT trang 656-665; M8000/M8002 trang 827/867. Exporter giữ thương DINT và EN; không sửa tay IL. Kiểm tra vùng dữ liệu không lưu và thực thi cold start.

## Mitsubishi FX5U

- Tạo project GX Works3 với cùng tag và cấu hình I/O theo CPU/module thật. Dùng OUT/tiếp điểm, timer theo `31932c6bc71b` trang 55-56, 138-140. Kiểm tra cơ sở timer và vùng thiết bị; không nhập nguyên mnemonic FX3U. Tái tạo phép toán DINT và giới hạn theo instruction được IDE hỗ trợ, xác minh phép chia và EN trước chạy.

## CODESYS

- Dùng program.st hoặc program.plcopen.xml làm cơ sở, gắn task 100 ms và tag thiết bị, biến không RETAIN/PERSISTENT. IEC TON IN/PT/Q theo `63b123cc9026` trang 40-41. Kiểm tra toán hạng DINT, giới hạn, chia nguyên và thứ tự cập nhật.

## Nghiệm thu sa bàn

Kiểm tra cực tính, raw ngoài dải hai kênh, trip cao-cao/reset, Manual Apply, bumpless, chu kỳ thật, mất nguồn và stop. Chỉnh định slave trước master; bảo vệ cứng độc lập và cơ cấu fail-close bắt buộc cho thiết bị gia nhiệt thật. Chưa xác nhận import/build IDE hoặc chạy trên PLC.

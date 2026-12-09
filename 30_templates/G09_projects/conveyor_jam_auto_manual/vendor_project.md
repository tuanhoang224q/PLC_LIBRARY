# Ánh xạ vendor - conveyor_jam_auto_manual

## Siemens S7-1200

Theo PDF nguồn `316d537c3afb` trang 1, giữ địa chỉ I0.0-I0.7, Q0.0-Q0.3, M0.0/M0.1/M0.2/M0.5 và DB1/DB2. Bảng README ghi từng biến và các bit M2.0-M3.2 bổ sung. Không cấu hình retain cho vùng M của mẫu. Dùng contact thường mở/đóng và coil thường; TON IEC mỗi instance một lần mỗi scan, IN theo r06/r09, PT = T#3s/T#15s, dùng Q. Nguồn `2858fe1bb0a9` trang 82, 88-89 (vùng M và I/Q/M), 201-206 (TON).

## Mitsubishi FX3U

Theo bảng README: X000-X007, Y000-Y003 (địa chỉ octal), M0-M14 vùng không lưu với cấu hình phù hợp, T0/T1 timer 100 ms. OUT T0 K30, OUT T1 K150; timer thường reset khi điều kiện rung FALSE. Dùng LD/LDI, AND/ANI, OR/ORI, ANB/ORB và OUT theo bản xuất. Nguồn `42ccf0ec3a21` trang 90-95, 100-103, 185-203. Kiểm tra cấu hình không retain và kiểu timer trong GX Works.

## Mitsubishi FX5U

Có thể chuyển logic BOOL và timer thường sang FX5U; OUT T với cơ sở 100 ms, K30/K150. Tra cấu hình device/retention và gán I/O theo CPU thực tế trước khi chuyển, kiểm tra thứ tự thực thi và reset timer. Nguồn `31932c6bc71b` trang 138-140.

## CODESYS

Dùng BOOL và hai instance Standard.TON; IN, PT, Q theo IEC, mỗi instance được gọi một lần mỗi scan. PT = T#3s/T#15s. Ánh xạ I/O theo thiết bị, không đặt RETAIN/PERSISTENT cho trạng thái. Dùng bản ST hoặc PLCopen XML xuất tự động làm tài liệu chuyển đổi. Nguồn `63b123cc9026` trang 40-41.

Các bản xuất được kiểm thử mô hình phần mềm; chưa xác nhận import, build hoặc chạy trên PLC vật lý.

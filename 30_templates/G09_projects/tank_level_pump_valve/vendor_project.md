# Ánh xạ theo hãng

Dùng bảng biến trong README. Các địa chỉ là ví dụ cấu hình; kiểm tra I/O thực tế, loại tín hiệu và vùng nhớ không lưu. Giữ thứ tự rung R1-R32, nhất là ảnh tải scan trước ở R9/R10 và ghi tải sau MCR.

## Siemens S7-1200

Giữ I0.0-I0.7, Q0.0-Q0.5, M0.0-M1.3 theo bảng gốc; I1.0-I1.2 và M1.4 trở đi dùng cho biến bổ sung. Tạo tag BOOL, tiếp điểm thường mở/đóng, nhánh nối tiếp/song song và coil thường. TON IEC gọi mỗi scan bằng instance DB riêng DB_FillTimer, DB_DrainTimer, PT T#120s và T#180s. Dùng Q của instance hoặc tag Q kết nối trực tiếp ở rung lỗi sau TON. Cấu hình không retentive cho các bit và instance. Tham chiếu f68fdb80e0e9 trang 1-2; 2858fe1bb0a9 trang 81-95, 201-206.

## Mitsubishi FX3U

X/Y bát phân, X000-X007 rồi X010-X012; Y000-Y005, M0-M23 không lưu; xác nhận tham số latch trên PLC. Dùng LD/LDI, AND/ANI, OR/ORI, ANB/ORB, OUT theo IL xuất. T0/T1 cơ sở 100 ms: OUT T0 K1200, OUT T1 K1800. Tiếp điểm T0/T1 biểu diễn Q. Tham chiếu 42ccf0ec3a21 trang 90-103, 185-193, 202-204.

## Mitsubishi FX5U

Dùng cùng bảng địa chỉ ví dụ, tiếp điểm/OUT/OUT T theo manual 31932c6bc71b trang 54-55. Kiểm tra cấu hình timer và đơn vị thời gian thực tế trong GX Works3 trước khi chuyển preset; yêu cầu chức năng là 120 s và 180 s. Kiểm tra vùng latch và ánh xạ module. Không coi IL FX3U là file dự án GX Works3.

## CODESYS

Khai báo BOOL và hai instance TON của thư viện Standard, gọi IN/PT mỗi scan, dùng Q ở rung lỗi sau lời gọi. PT T#120s/T#180s. Ánh xạ I/O theo thiết bị, dùng file PLCopen XML hoặc ST xuất để tham khảo và kiểm tra import. Không dùng RETAIN/PERSISTENT cho các trạng thái. Tham chiếu 63b123cc9026 trang 40-41 (TON IEC).

Tất cả ánh xạ chưa được biên dịch trên IDE hãng hoặc nạp PLC. Mạch bảo vệ phần cứng độc lập bắt buộc khi triển khai thực tế.

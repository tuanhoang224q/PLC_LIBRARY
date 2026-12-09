# Ánh xạ dự án khởi động motor đảo chiều

Giữ thứ tự mạng của Ladder-IR. Sáu timer được gọi mỗi scan, kể cả khi IN FALSE. Các địa chỉ trong README là đề xuất; xác nhận với cấu hình phần cứng thực tế.

## S7-1200

- Ánh xạ I0.0-I1.1, Q0.0-Q0.5, M0.0-M2.4 và M10.0-M10.2 theo README; kiểm tra trùng vùng system/clock memory. Chọn bit M và DB instance không lưu, khởi tạo FALSE khi cold start (`2858fe1bb0a9`, PDF 81-91).
- Dùng sáu IEC TON instance riêng: PT T#5s, T#1s cho bốn watchdog và T#3s cho còi; đọc Q sau lời gọi trong OB chu kỳ (`2858fe1bb0a9`, PDF 201-206). Tái tạo mạng theo siemens_lad.md.
- HMI chỉ ghi ba bit M10.0-M10.2 dạng xung. Đọc Ready, CoastActive, Fault, RemoteSelect và trạng thái lệnh/phản hồi để hiển thị.

## Mitsubishi FX3U

- X/Y cơ số tám; M0-M20 không lưu theo cấu hình. T0-T5 cơ sở 100 ms, dùng K50, K10 cho bốn watchdog và K30 (`42ccf0ec3a21`, PDF 90-103). Tiếp điểm, OUT và kết nối nhánh theo PDF 185-204.
- X012-X014 trong bản IL xuất là proxy sa bàn. Với HMI thật, dùng M21-M23 còn trống cho ba xung và thay các tiếp điểm tương ứng trong bản triển khai riêng. HMI đọc M15, M14, M10, X007 và trạng thái lệnh/phản hồi. Giữ vùng không lưu, không sửa tay bản xuất thư viện.

## Mitsubishi FX5U

- Dùng GX Works3, ánh xạ tag/I/O theo CPU thực tế. Tiếp điểm và OUT theo `31932c6bc71b`, PDF 55-56; timer theo PDF 138-139, chọn cơ sở thời gian đạt 5000/1000/3000 ms. Xác nhận timer, vùng nhớ và tham số không lưu trên đích trước khi biên dịch. Không giả định tất cả địa chỉ FX3U áp dụng trực tiếp.

## CODESYS / IEC 61131-3

- Dùng program.st hoặc program.plcopen.xml làm đầu vào triển khai, gắn I/O trong cấu hình thiết bị. Sáu IEC TON instance độc lập, PT T#5s, T#1s, T#3s tương ứng; gọi mỗi scan và đọc Q sau lời gọi (`63b123cc9026`, PDF 40-41).
- Không cấu hình RETAIN cho biến của mẫu; giữ bộ nhớ cạnh qua các scan và đặt lại khi cold start. HMI ghi các biến lệnh dạng xung; chỉ đọc các biến trạng thái.

## Nghiệm thu sa bàn

Kiểm tra mạch cứng dừng khẩn, quá tải, CB, khóa chéo điện/cơ khí, tiếp điểm phản hồi, quyền điều khiển và thời gian dừng thực tế trước vận hành. Các tệp xuất chỉ được kiểm thử phần mềm bằng công cụ thư viện; chưa import/compile IDE hoặc chạy PLC thật. Tất cả số trang là số trang PDF trong kho.

# Hướng dẫn ánh xạ dự án DOL

Giữ thứ tự rung của Ladder-IR; hai timer được gọi mỗi scan, kể cả khi IN FALSE. Lỗi được tổng hợp trước coil KM và các đèn sau coil. Bảng biến trong README là ánh xạ đầy đủ đề xuất.

## S7-1200

- Dùng I0.0-I0.6, I1.1 và Q0.0, Q0.3-Q0.5 theo bản nguồn `aa1f01fc1069`, trang 1-2. M0.0-M0.6 theo vai trò tương ứng; M0.7, M2.0-M3.5 bổ sung, M1.2/M1.3 cho xung HMI, MW12 cho INT StartCount. Kiểm tra vùng trùng, địa chỉ module và system/clock memory. Nguồn `2858fe1bb0a9`, trang 81-91.
- HMI chỉ ghi M1.2/M1.3 dạng xung; đọc Ready M2.0, Running M2.1, Fault M0.4, Remote M0.6, MW12. Không ghi các bit nội khác. Chọn vùng M và DB không retentive, khởi tạo FALSE/0 khi cold start (trang 82).
- Hai IEC TON instance riêng, PT T#1s, đọc Q sau lời gọi trong mỗi scan (trang 201-206). So sánh INT < 99 và ADD 1 có điều kiện NewStart (trang 214, 219-220). Tái tạo mạng LAD theo siemens_lad.md; xác minh cấu hình startup và chu kỳ OB.

## Mitsubishi FX3U

- Dùng bảng X/Y/M/D/T trong README, X/Y cơ số tám. Vùng M0-M21 và D0 không lưu, kiểm tra tham số PLC. Nguồn `42ccf0ec3a21`, trang 90-96.
- T0/T1 có cơ sở 100 ms, đặt K10 (trang 100-103). Tiếp điểm, nhánh và coil theo trang 185-204. So sánh D0 < K99, ADD K1 theo điều kiện cạnh NewStart (trang 273-276, 656-657). Khởi tạo D0 bằng xung đầu scan M8002 (trang 867).
- X010/X011 trong IL là proxy sa bàn. Khi dùng HMI thật, ánh xạ hai lệnh vào M22/M23 còn trống, thay tiếp điểm X010/X011 tương ứng trong bản project triển khai; giữ các bit HMI không lưu. HMI chỉ đọc M8, M9, M4, M6 và D0. Không sửa tay tệp xuất của thư viện.

## Mitsubishi FX5U

- Dùng GX Works3 với tag tương ứng, ánh xạ I/O và vùng bit/word theo CPU thực tế. Kho chưa xác nhận ánh xạ địa chỉ FX3U trực tiếp cho mọi model FX5. Dùng OUT và tiếp điểm theo bảng lệnh `31932c6bc71b`, trang 55-56; hai timer độc lập theo trang 138-139, chọn cơ sở thời gian để đạt 1000 ms.
- Dùng CMP với ba bit kết quả riêng nếu cần biểu diễn điều kiện nhỏ hơn, ADD 16-bit có điều kiện NewStart; nguồn `31932c6bc71b`, trang 200-201, 218-219. Khởi tạo vùng không lưu, lệnh HMI và bộ đếm như hợp đồng IR. Xác nhận địa chỉ và timer trong cấu hình đích.

## CODESYS / IEC 61131-3

- Dùng program.st hoặc program.plcopen.xml làm đầu vào triển khai. Gắn I/O qua cấu hình thiết bị, HMI ghi hai biến lệnh dạng xung và đọc bốn bit trạng thái. Hai TON instance không lưu, PT T#1s, gọi mỗi scan, đọc Q sau lời gọi. Nguồn IEC `63b123cc9026`, trang 40-41.
- Giữ dữ liệu nhớ cạnh qua các scan, khởi tạo FALSE/0 khi cold start, giữ phép cộng có điều kiện và giới hạn 99. Kiểm tra ánh xạ vật lý, kiểu dữ liệu, thư viện và cấu hình runtime trong IDE.

## Nghiệm thu trên sa bàn

Xác nhận chiều NC của E-stop/Stop/quá tải, phản hồi KM, thời gian đóng/nhả, quyền Local/Remote, xung HMI và cắt năng lượng độc lập. Tệp xuất đã kiểm tra theo công cụ repo; chưa xác nhận import/compile trong IDE hoặc chạy trên PLC. Các trang là số trang PDF vật lý trong kho.

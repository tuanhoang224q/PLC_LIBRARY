# Ánh xạ dự án theo hãng

Áp dụng bảng địa chỉ đề xuất trong README. Dòng Base là wild, hai kênh đo được adapter chuẩn hóa REAL L/phút và chất lượng BOOL. HMI ghi RatioRequest, chọn Auto/Manual và đọc RatioSet, PigmentSP, ActualRatio kèm RatioValid.

## Siemens S7-1200

Dùng I0.0..I0.7, Q0.0..Q0.6 và M0.0..M1.1 theo README. REAL bố trí MD20..MD56, bước 4 byte; có thể dùng DB tag tượng trưng khi triển khai. TON BaseTimer 3 s và RatioTimer 10 s với instance riêng; thực hiện theo thứ tự rung trong siemens_lad.md. Dùng tiếp điểm và coil, SET/RESET theo thứ tự ưu tiên, phép so sánh REAL và phép toán MOVE, MUL, DIV, ADD, SUB với EN như IR. Nguồn `2858fe1bb0a9` PDF 81-95, 196-220, 227-229. Dữ liệu không retentive, gọi chu kỳ 100 ms.

## Mitsubishi FX3U và FX5U

FX3U dùng X000..X007, Y000..Y006, M0..M9, D0..D19 theo README. REAL dùng cặp D; không ghi đè nửa cặp. IL xuất tự động dùng vùng tạm M7000..M7679 và D7000..D7999, kiểm tra vùng nhớ CPU. T0 K30, T1 K100 với cơ số 100 ms; M8000 và M8002 dùng theo logic khởi tạo exporter. LD/LDI, OUT, SET/RST; DECMP, DEMOV, DEADD/DESUB/DEMUL/DEDIV theo file IL. Nguồn `42ccf0ec3a21` PDF 90-105, 133-134, 185-204, 489-492, 507-510, 827, 867.

FX5U dùng các tag/địa chỉ tương ứng, kiểm tra cấu hình thiết bị và cơ số timer trên CPU đích; chuyển logic OUT và TON theo `31932c6bc71b` PDF 55-56, 138-140. File IL dành cho FX3U; cần chuyển sang lệnh tương ứng của GX Works3 và xác minh REAL, timer và vùng tạm trước khi tải.

## CODESYS

Dùng program.st hoặc PLCopen XML, map I/O trong thiết bị đích bằng tag. TON instance riêng theo IEC `63b123cc9026` PDF 40-41, PT T#3s và T#10s; task 100 ms, biến không RETAIN. Thực hiện rung theo thứ tự, giữ EN của DIV và ưu tiên Trip. Kiểm tra cú pháp, import và chạy thử theo phiên bản runtime cụ thể.

Cả ba nền tảng cần kiểm tra tín hiệu NC khỏe, van mất điện đóng và chất lượng đo. MCR phần mềm không thay thế mạch an toàn cứng.

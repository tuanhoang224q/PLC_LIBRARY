# Ghi chú tích hợp hãng – runtime_hour_meter

Mọi cấu hình dưới đây thuộc adapter triển khai, tách khỏi Ladder-IR `cold_nonretentive`. Snapshot cần đủ `Hours`, `HoursSinceService`, `Seconds` và dấu hợp lệ. Khi khởi động, adapter đọc snapshot đã xác minh, đặt `RestoreHours`, `RestoreSinceService`, `RestoreSeconds`, giữ `RestoreReq` TRUE đúng scan đầu, sau đó hạ. Nếu không có bản lưu tin cậy, chạy từ 0 và báo nhu cầu kiểm tra bảo trì ở tầng HMI.

## Mitsubishi FX3U

- Theo `42ccf0ec3a21` trang PDF **90–91**, D0–D199 là vùng general có thể cấu hình latch, D200–D511 mặc định latch có thể đổi, D512–D7999 là vùng latch cố định của FX3U. Theo trang **45–46**, khả năng lưu của loại battery-backed phụ thuộc pin và có thể bị xóa bởi logic khởi tạo. Khi bố trí vùng lưu riêng, dành tối thiểu 5 word liên tiếp không chồng với D0–D15 và vùng scratch D7000–D7999 của exporter. Chọn vùng có latch phù hợp, xác minh pin và tham số tại CPU thật.
- Timer T0 là timer thường 100 ms, bộ đặt K nằm trong dải 1–32767, nên `TON 1000 ms` chuyển sang `OUT T0 K10` (`42ccf0ec3a21` trang PDF **100–101**). DINT ghép hai D word, số học DINT dùng `DADD` và chuyển giá trị dùng `DMOV` (`42ccf0ec3a21` trang PDF **91**, **251–253**, **273–276**). Việc bão hòa trước ADD nằm trong logic của mẫu.
- Bản IL sinh có khởi tạo dữ liệu output khi cold start. Nếu cần giữ giá trị qua mất điện, adapter phải giữ bản sao **riêng**, rồi đưa giá trị đó vào `Restore*` tại thời điểm hợp lệ. Cơ chế `M8002` dùng khi scan khởi tạo có trong `42ccf0ec3a21` trang PDF **867**. Không trộn bộ nhớ lưu với biến của exporter.

## Mitsubishi FX5 / FX5U

- FX5U có cấu hình latch cho `M500–M7679`, `D200–D7999` theo phần Latch Range và CPU Parameter. Cần đặt dải và loại latch theo dự án, không dựa vào giả định rằng địa chỉ FX3U tự giữ nguyên khi chuyển CPU (`6ea6d6739f2f`, trang PDF **129–131**).
- Lệnh timer `OUT T` và tiếp điểm Q/timer trong bảng lệnh cần được dựng và kiểm lại theo CPU, task và thiết lập thời gian của FX5 (`31932c6bc71b`, trang PDF **138–139**). Chuyển thông số thời gian bằng đơn vị chính xác trước khi thay timer thật.

## Siemens S7-1200

- Đặt snapshot trong global DB có **optimized block access**, đánh dấu `Retain` cho từng tag DINT/INT cần giữ. Với DB standard access, thuộc tính Retain được áp dụng chung theo khối; với instance DB của FB optimized, có các lựa chọn `Retain`, `Non-retain`, `Set in IDB` (`2858fe1bb0a9`, trang PDF **82**).
- Warm restart duy trì dữ liệu retentive, khởi tạo lại vùng không giữ. Memory reset có thể xóa cả dữ liệu retentive (`2858fe1bb0a9`, trang PDF **62–64**). Gọi tầng restore đúng một lần khi startup, và xây dựng timer TON với instance riêng theo network sinh.

## CODESYS / IEC 61131-3

- IEC 61131-3 có cú pháp `VAR RETAIN` và ví dụ biến giữ qua khởi động, với điều kiện runtime hỗ trợ (`63b123cc9026`, trang PDF **15–17**, **20**). Đặt snapshot ở vùng `VAR RETAIN`, đọc snapshot vào cổng restore khi ứng dụng khởi động.
- Tên cụ thể, vòng đời và ngữ nghĩa `VAR PERSISTENT` của CODESYS: **chưa có nguồn trong kho**. Cần tra tài liệu runtime/target trước khi dùng. `program.st` sinh ra theo profile không khai báo biến retentive.

## Veichi VC1S / VC1

- `Saving Range` trong System Block chọn nhóm M/S/C/D giữ giá trị. Khi mất nguồn, vùng được chọn được lưu vào EEPROM, và khi lên nguồn PLC kiểm tra bản sao để khôi phục (`8d9225e42bea`, trang PDF **28–31**). Chọn dải D riêng cho snapshot và kiểm tra phạm vi cho model đang dùng. Với dữ liệu 32 bit, cách sắp thứ tự word D/R trong manual VC khác cách khai báo FX3U, nên phải kiểm lại khi viết adapter (`8d9225e42bea`, trang PDF **53** và `42ccf0ec3a21` trang PDF **91**).

## Chu kỳ lưu và kiểm chứng

Văn bản tham khảo ở trên không định lượng số chu kỳ ghi EEPROM/flash cho thiết kế này, vì vậy **chưa có nguồn trong kho** cho tuổi thọ ghi cụ thể. Adapter nên ghi snapshot có kiểm tra toàn vẹn theo chính sách checkpoint và điều kiện mất nguồn của PLC đích, tránh chủ động ghi flash theo mỗi scan. Không dùng logic giờ chạy này thay mạch bảo vệ cơ khí/điện hoặc bộ ghi thời gian có chứng nhận.

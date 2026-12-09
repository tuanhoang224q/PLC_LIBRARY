# Ánh xạ dự án theo PLC

## Adapter analog

Raw là INT có dấu 0..27648 ứng với 4..20 mA. SignalOK là trạng thái chẩn đoán, phải FALSE khi mất dây hoặc ngoài dải nếu module kẹp giá trị. Giá trị raw dưới 0 hoặc trên 27648 cũng gây SensorFault. Cấu hình và hiệu chuẩn theo module thật. Không gán thanh ghi module chưa xác định.

## Siemens S7-1200

- Địa chỉ đề xuất theo README: I0.0..I1.0, Q0.0..Q0.7, MW10, MD12..MD48, M0.0..M1.2. Kiểm tra Device Configuration và vùng nhớ không chồng lấn. Các tag analog là giá trị adapter đã chuẩn hóa. Nguồn `2858fe1bb0a9`, trang 81-95.
- Gọi LowDelay, HighDelay, ProgressTimer một lần mỗi scan, IEC TON PT 300 ms, 300 ms, 2 s; đọc Q sau khi gọi. Nguồn `63b123cc9026`, trang 40-41. Task 100 ms, trạng thái không giữ khi cold start.
- Có thể dùng NORM_X/SCALE_X cho phần scale nếu giữ hành vi giữ PV khi lỗi và kiểm tra dải, ENO. Nguồn `2858fe1bb0a9`, trang 268-269. Network sinh trong siemens_lad.md chưa build TIA.

## Mitsubishi FX3U

- Theo bindings, dùng X000..X010, Y000..Y007 (cơ số tám), M0..M10, T0..T2, D0 và các cặp REAL D2..D20. Timer 100 ms với K3, K3, K20. Nguồn `42ccf0ec3a21`, trang 90-105.
- IL sinh tự động sử dụng LD/LDI, ANB/ORB, OUT, SET/RST, FLT, DECMP và toán REAL DEADD/DESUB/DEMUL/DEDIV. Nguồn `42ccf0ec3a21`, trang 185-193, 201-204, 489-492, 507-510, 519-520. Dành riêng vùng tạm M7000..M7679 và D7000..D7999; khởi tạo RawSpan 27648, không lưu trạng thái.
- Ví dụ FX3U-4AD mode 4 có dải 0..4000 tương ứng 4..20 mA, theo `0c230f03bb59`, trang 98. Adapter phải chuyển về dải giả định 0..27648 và bảo toàn chẩn đoán; không coi 27648 là dải native của module.

## Mitsubishi FX5U

- Port logic và tên tag sang GX Works3, cấu hình timer và vùng không giữ. Nguồn `31932c6bc71b`, trang 55-56, 138-140 (OUT và timer). Xác nhận time base, lệnh REAL và dải analog của module cụ thể; IL FX3U là tài liệu tham khảo.

## CODESYS

- Tham khảo program.st và program.plcopen.xml, gán I/O theo thiết bị và task 100 ms. Instance IEC TON với IN/PT/Q theo `63b123cc9026`, trang 40-41. Các biến trạng thái không RETAIN/PERSISTENT, đọc Q sau gọi.
- Xác nhận kiểu INT có dấu, REAL, scale, diagnostic và thứ tự scan. Chưa import/compile trên target.

## Nghiệm thu sa bàn

Kiểm tra cực tính, mất dây, ngưỡng, lọc, trip mức cao, timeout, reset, đổi chế độ và khởi động lạnh. Mạch dừng khẩn và bảo vệ độc lập bằng phần cứng; logic này dùng cho học tập.

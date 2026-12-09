# Ánh xạ dự án theo PLC

## Hợp đồng adapter VFD

| Tag | Kiểu | Ý nghĩa |
|---|---|---|
| DrvRun | BOOL ra | Cho phép chạy, FALSE ưu tiên dừng |
| FreqRef | INT ra | 0,01 Hz; 1000..5000 khi chạy, 0 khi dừng |
| DrvRunning | BOOL vào | Feedback chạy |
| DrvFault | BOOL vào | TRUE khi lỗi |
| CommOK | BOOL vào | Adapter khỏe |

Adapter nằm ngoài 44 rung. Với AO, chuyển 0..5000 sang 0..27648 nếu VFD được cài 4-20 mA tương ứng 0..50 Hz; kiểm tra lại dải, đơn vị và hiệu chuẩn theo thiết bị. Run là tín hiệu riêng. Không dùng AO = 0 thay cho lệnh STOP. Với truyền thông, chọn map và watchdog theo manual đúng model VFD; chưa xác định thiết bị nên không gán thanh ghi hoặc mã lệnh giả định. Adapter phải chặn lệnh chạy khi mất liên lạc, phản hồi lỗi và bảo đảm dừng độc lập bằng mạch cứng. Tín hiệu lỗi NC từ phần cứng được đảo thành DrvFault TRUE.

## Siemens S7-1200

- Dựa I/O của Project_05 (doc_id `9d6386c3bf57`, trang 1, 3, 5, 7 và README nguồn), dùng I0.0 EStopOK, I0.1 Reset, I0.2 Auto, I0.4 OverloadOK; I1.0 DrvRunning, đảo I1.1 cho DrvFault, I1.2 SumpOK, I1.3 Start, I1.4 StopOK, I1.7 HighSwitchOK; Q0.2 DrvRun, Q0.6 Alarm. IW64 ví dụ AI, QW64 ví dụ AO do adapter xử lý, MD20 Pressure. M0.0..M1.1 theo bảng README là đề xuất; trạng thái, timer, tham số còn lại dùng DB riêng. Kiểm tra địa chỉ theo Device Configuration.
- Tạo một FB/task tuần hoàn, gọi ba instance IEC TON một lần mỗi scan: FeedbackTimer PT 1 s, LowTimer PT 10 s, TickTimer PT 100 ms. Tôn trọng thứ tự rung và đọc Q sau gọi; các timer và bit tự giữ phải không retentive khi cold start. Nguồn `2858fe1bb0a9` trang 81-95 (scan, vùng nhớ và kiểu), `63b123cc9026` trang 40-41 (IEC TON).
- NORM_X/SCALE_X có thể thay phần scale nếu giữ kiểm tra raw/ENO và hành vi giữ PV lỗi; nguồn `2858fe1bb0a9` trang 268-269. Mẫu IR có DIV EN RawSpan > 0.
- Trên thiết bị thật dùng PID_Compact thích hợp CPU/firmware, PV = Pressure, SP = 6 bar, giới hạn ra tương ứng 10..50 Hz (20..100% nếu dùng thang phần trăm), chế độ tay và tracking/tuning theo manual. Chọn chu kỳ gọi xác định, không bê nguyên thông số PI sa bàn. Tham khảo `8a53125452ab` trang 245-261. Giữ các khóa lỗi, MCR, reset và dốc bên ngoài bộ điều khiển. File siemens_lad.md là mô tả network sinh tự động, chưa build TIA.

## Mitsubishi FX3U

- Bảng README và bindings trong IR dùng X000..X012, Y000..Y005, M0..M9, T0..T2, D0..D28. X/Y cơ số tám; D 16 bit, REAL dùng cặp D liền nhau. T0/T1/T2 cơ sở 100 ms: K10/K100/K1 tương ứng. Đối chiếu `42ccf0ec3a21` trang 90-105, 133-134; cấu hình vùng không giữ và kiểm tra khởi tạo cold start.
- File program.fx3u.il do exporter sinh, sử dụng LD/LDI/ANB/ORB/OUT, so sánh, ADD/SUB, FLT, INT, DECMP, DEADD/DESUB/DEMUL/DEDIV và LIMIT. Nguồn `42ccf0ec3a21` trang 185-193, 201-204, 273-282, 338-339, 489-492, 507-510, 519-520, 656-657, 663-665. Không ghi đè vùng tạm M7000/D7000 và M7679 mà exporter dùng. Khởi tạo RawSpan bằng giá trị cố định 27648.
- Trên FX3U thật, xem FNC88 PID trong `42ccf0ec3a21` trang 478-481. Chọn vùng tham số theo manual Analog Control, chu kỳ lấy mẫu, chế độ tay và tuning thực tế; không tự suy ra map tham số từ PI minh họa. Giữ interlock/STOP bên ngoài PID.
- Cấu hình module AI/AO và adapter VFD theo model thật, chuẩn hóa raw ngoài Ladder-IR nếu cần. Không suy đoán thanh ghi module.

## Mitsubishi FX5U

- Port sang GX Works3 theo cùng tên tag và logic; thiết lập timer thường không lưu. Manual FX5 `31932c6bc71b` trang 55-56 và 138-140 mô tả OUT/OUT T và timer. Xác nhận time base, vùng nhớ, lệnh số học REAL, khối PID và mapping analog theo CPU/module cụ thể trước khi build. Không dùng trực tiếp vùng tạm hoặc IL FX3U cho FX5U khi chưa đối chiếu.

## CODESYS

- Dùng program.st hoặc program.plcopen.xml để tham khảo, tạo tag I/O và task 100 ms theo mô hình; các biến trạng thái không RETAIN/PERSISTENT. Dùng instance IEC TON với IN/PT/Q theo `63b123cc9026` trang 40-41; giữ một lần gọi mỗi scan.
- Xác nhận mapping thiết bị, thời gian thực, chuyển đổi REAL -> INT cắt phần lẻ, giá trị 4-20 mA và diagnostic module. Import/compile trên đúng target chưa được thực hiện.

## Nghiệm thu sa bàn

Kiểm tra cực tính I/O, feedback mất/khôi phục, sensor ngoài dải, ngưỡng áp cao/thấp và reset, dốc hai chiều, dừng ở mọi chế độ và mất nguồn. Đo thời gian thật và thử cơ chế watchdog/STOP của VFD. Mạch an toàn cứng độc lập là bắt buộc; software_checked chỉ xác nhận mô hình kho.

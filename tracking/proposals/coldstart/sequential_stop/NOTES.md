# Đề xuất chặn cold start — sequential_stop

## Thay đổi

- Sao chép mẫu từ 30_templates/G02_timer_counter/sequential_stop vào tracking/proposals/coldstart/sequential_stop.
- Thêm bit Initialized, BOOL không lưu, mặc định FALSE, gán M5 trên FX3U.
- Rung r1 chỉ tạo StartPulse nếu StartPB AND NOT StartPrev AND Initialized. Rung r2 ghi nhận StartPrev. Rung r2_init sau đó đặt Initialized = (StartPB OR NOT StartPB) để mở cổng từ scan tiếp theo. Phép OR hai tiếp điểm đối nhau tương đương TRUE trong Ladder-IR 1.0.
- Start giữ TRUE ngay scan đầu được ghi nhận nhưng không tạo StartPulse, nên Run và ba đầu ra Motor không bật. Phải nhả Start rồi nhấn lại mới được khởi động.
- Xuất đồng bộ program.st, program.fx3u.il, program.plcopen.xml và siemens_lad.md từ program.ladder.json bằng tools/ladder_ir.py. Đã đối chiếu cả bốn tệp với kết quả exporter: MATCH.
- testcases.json thêm ca cold-start gồm scan đầu Start TRUE, giữ Start, nhả Start, nhấn lại. Bảy ca chạy bình thường được thêm một scan lấy mẫu Start FALSE trước lần nhấn Start nhằm giữ mốc timer. README.md bản sao được cập nhật.

## Kết quả kiểm

Ngày 2026-12-11, chỉ chạy validator trực tiếp trên bản sao, không chạy --self-test.

- Lệnh: python tools/plc_validate.py tracking/proposals/coldstart/sequential_stop/program.ladder.json --testcases tracking/proposals/coldstart/sequential_stop/testcases.json
  - valid=true, ok=true; 10/10 testcase đạt, 0 thất bại. Test cold-start đạt.
  - lint: error=0, warning=0, info=3. Ba L011 liên quan đọc trạng thái scan trước (Initialized, StartPrev, Motor3) là chủ đích.
  - Validator chạy mô hình ST-subset và FX3U IL-subset.
- Lệnh: python tools/plc_validate.py tracking/proposals/coldstart/sequential_stop/program.st --testcases tracking/proposals/coldstart/sequential_stop/testcases.json
  - valid=true, ok=true; 10/10 testcase đạt, 0 thất bại, ST parser không báo lỗi.

## Rủi ro cần xác minh trên PLC đích

- Cơ chế dựa trên trạng thái cold_nonretentive. Trước khi triển khai, phải xác minh Initialized (M5), StartPrev (M1), Run (M4), Drain (M3), timer và lệnh Motor được khởi tạo khi PLC vào RUN. Đặc biệt kiểm tra STOP/RUN, warm restart và cấu hình vùng nhớ. Nếu CPU giữ các bit qua STOP/RUN, cần thêm cơ chế reset first-scan riêng của nền tảng (ví dụ M8002 ở FX3U).
- Chưa import/compile trên GX Works, CODESYS hay TIA Portal; chưa kiểm trên PLC thật. Cần kiểm tra cấu hình output khi STOP, thực tế scan/timer, I/O và trạng thái sau mất nguồn.
- Motor FALSE là lệnh phần mềm, chưa khẳng định máy đã an toàn về cơ khí. E-stop, quá tải, contactor và năng lượng tích trữ cần biện pháp độc lập theo đánh giá rủi ro và SAFETY.md (S-01, S-07, S-22).

Không git commit hoặc push. Mẫu gốc và approvals.csv được giữ nguyên.

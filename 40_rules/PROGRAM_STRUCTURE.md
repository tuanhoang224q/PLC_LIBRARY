# Cấu trúc chương trình

Mức kiểm chứng của bộ quy tắc: tối đa **software_checked**. Xem [README](README.md) để biết mức ưu tiên và phạm vi.

## P-01 — Thứ tự scan

- **Mức:** MUST
- **Quy tắc:** Xác định ảnh input và thứ tự thực thi theo runtime; tổ chức mạng input chuẩn hóa, trạng thái/lỗi, điều kiện, lệnh, output cuối. Ghi rõ khác biệt do task/ngắt.
- **Lý do:** Ảnh I/O và thời điểm cập nhật phụ thuộc CPU.
- **Nguồn:** 8d9225e42bea, trang PDF 27, 28
- **Kiểm:** manual — Rà thứ tự rung và task

## P-02 — Không trộn kiểu ghi coil

- **Mức:** MUST
- **Quy tắc:** Không trộn normal với SET/RESET trên cùng BOOL; SET/RESET trạng thái nội bộ có thứ tự reset ưu tiên đã nêu.
- **Lý do:** Kết quả phụ thuộc thứ tự ghi.
- **Nguồn:** repo_convention — [G01_basic/latch_set_reset](../30_templates/G01_basic/latch_set_reset/README.md)
- **Kiểm:** lint — L002

## P-03 — Cặp SET RESET rõ

- **Mức:** SHOULD
- **Quy tắc:** Mỗi bit latch phải có đường SET và RESET, hoặc giải thích ngoại lệ khởi tạo một lần.
- **Lý do:** Tránh trạng thái giữ ngoài ý muốn.
- **Nguồn:** repo_convention — [G01_basic/latch_set_reset](../30_templates/G01_basic/latch_set_reset/README.md)
- **Kiểm:** lint — L003

## P-04 — Khởi tạo nguội rõ ràng

- **Mức:** MUST
- **Quy tắc:** Khai initial, cold-start và trạng thái bước Idle; cấu hình vùng không lưu và output startup/STOP phù hợp target.
- **Lý do:** S7-1200 khởi tạo vùng non-retentive và ảnh output khi STARTUP.
- **Nguồn:** 2858fe1bb0a9, trang PDF 64
- **Kiểm:** testcase — Scan đầu và reset trạng thái

## P-05 — Retentive có chủ đích

- **Mức:** MUST
- **Quy tắc:** Chỉ lưu recipe, bộ đếm hoặc dữ liệu được duyệt; khai cơ chế restore/validation riêng. IR hiện dùng retentive=false; không lưu lệnh chạy.
- **Lý do:** IEC cho phép RETAIN nếu runtime hỗ trợ.
- **Nguồn:** 63b123cc9026, trang PDF 15
- **Kiểm:** manual — Danh sách vùng lưu, cold/warm restart

## P-06 — Dựng cạnh bằng bit nhớ

- **Mức:** MUST
- **Quy tắc:** Tạo xung từ input và trạng thái scan trước; cập nhật bit nhớ sau khi dùng; chặn Start giữ từ lúc cấp điện theo S-07.
- **Lý do:** Xung chỉ tồn tại một scan.
- **Nguồn:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Kiểm:** testcase — Giữ input nhiều scan; nhả và nhấn lại

## P-07 — Timer phi retentive

- **Mức:** MUST
- **Quy tắc:** TON gọi mỗi scan, kể cả IN FALSE; FALSE reset ET/Q theo profile; khai time base và sai số scan.
- **Lý do:** Không giữ thời gian cũ sau khi điều kiện mất.
- **Nguồn:** repo_convention — [00_conformance/on_delay](../30_templates/00_conformance/on_delay/program.ladder.json)
- **Kiểm:** testcase — IN FALSE giữa chừng; đạt preset

## P-08 — Một lần gọi FB

- **Mức:** MUST
- **Quy tắc:** Mỗi instance TON/CTU gọi một lần mỗi scan; dùng instance khác cho chức năng khác.
- **Lý do:** FB có trạng thái riêng, gọi lặp làm thay đổi kết quả.
- **Nguồn:** repo_convention — [00_conformance/count_three](../30_templates/00_conformance/count_three/program.ladder.json)
- **Kiểm:** lint — L007

## P-09 — Đọc kết quả FB sau lời gọi

- **Mức:** MUST
- **Quy tắc:** Đọc Q sau rung gọi instance trong scan, trừ hợp đồng dùng kết quả scan trước đã được chứng minh và profile hỗ trợ.
- **Lý do:** Tránh lệch scan không chủ ý.
- **Nguồn:** repo_convention — [00_conformance/on_delay](../30_templates/00_conformance/on_delay/program.ladder.json)
- **Kiểm:** lint — L008

## P-10 — Máy tuần tự one-hot

- **Mức:** MUST
- **Quy tắc:** Dùng Idle và bit bước one-hot cuối scan; khóa chuyển tiếp chồng nhau, kiểm timeout, không đọc trạng thái giữa cặp SET/RST từ task khác.
- **Lý do:** Hai bước đồng thời có thể phát lệnh mâu thuẫn.
- **Nguồn:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Kiểm:** property — Đúng một bước cuối scan

## P-11 — Pipeline analog

- **Mức:** MUST
- **Quy tắc:** Kiểm raw/validity, scale, lọc, so sánh và hysteresis nếu cần; nêu sample time hiệu dụng; trip khẩn không bị trì hoãn ngoài yêu cầu.
- **Lý do:** Tránh dùng dữ liệu lỗi và rung dao động.
- **Nguồn:** repo_convention — [G10_textbook_projects/ultrasonic_hopper_level_station](../30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/README.md)
- **Kiểm:** testcase — Biên raw, nhiễu, hysteresis, mất tín hiệu

## P-12 — Driver trừu tượng

- **Mức:** MUST
- **Quy tắc:** Tách logic máy khỏi driver truyền thông/drive/motion; định nghĩa Req/Busy/Done/Error, đơn vị và timeout, rồi ánh xạ lệnh hãng riêng.
- **Lý do:** IR không triển khai giao thức hay FB motion thật.
- **Nguồn:** repo_convention — [G05_comm/rtu_master_poll_cycle](../30_templates/G05_comm/rtu_master_poll_cycle/README.md)
- **Kiểm:** testcase — Handshake, Busy, Error, timeout

## P-13 — Tách khối lỗi

- **Mức:** SHOULD
- **Quy tắc:** Tập trung điều kiện phát hiện, chốt, mã lỗi, Ack và Reset; ưu tiên trip trước điều khiển tải.
- **Lý do:** Dễ kiểm tra nguyên nhân dừng và tránh xóa lỗi sớm.
- **Nguồn:** repo_convention — [G08_system/alarm_first_out](../30_templates/G08_system/alarm_first_out/README.md)
- **Kiểm:** testcase — Nhiều lỗi đồng thời; Ack; Reset

## P-14 — Đích numeric và kiểu

- **Mức:** MUST
- **Quy tắc:** Kiểm INT/DINT/REAL, dải chuyển đổi, wrap, vùng word chồng lấn; nhiều ghi numeric chỉ khi thứ tự có chủ đích và test được. EN FALSE giữ đích theo analog_v1.
- **Lý do:** Khác biệt số học và địa chỉ có thể gây lỗi.
- **Nguồn:** repo_convention — [00_conformance/analog_real_math](../30_templates/00_conformance/analog_real_math/README.md)
- **Kiểm:** manual — validate IR, biên số, bảng word

## P-15 — Output khai báo phải có điều khiển

- **Mức:** SHOULD
- **Quy tắc:** Mọi output khai báo cần nơi ghi rõ; loại bỏ output thừa hoặc ghi lý do.
- **Lý do:** Tránh lệnh không được thực thi.
- **Nguồn:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Kiểm:** lint — L005

## P-16 — Bỏ biến dư

- **Mức:** SHOULD
- **Quy tắc:** Bỏ biến không dùng hoặc giải thích nếu là giao diện dành trước.
- **Lý do:** Giảm nhiễu khi kiểm tra chương trình.
- **Nguồn:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Kiểm:** lint — L006

## P-17 — Thứ tự ghi đọc xác định

- **Mức:** MUST
- **Quy tắc:** Biến đọc trước lần ghi đầu tiên phải có initial rõ hoặc hợp đồng dùng giá trị scan trước.
- **Lý do:** Tránh đọc trạng thái cũ ngoài chủ ý.
- **Nguồn:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Kiểm:** lint — L011

## P-18 — Dừng SFC đúng phương thức

- **Mức:** SHOULD
- **Quy tắc:** Khi target FX5 dùng SFC, phân biệt end step kết thúc chu kỳ và lệnh kết thúc block để dừng không phụ thuộc trạng thái; đối chiếu phương án an toàn riêng.
- **Lý do:** Manual phân biệt hai phương thức kết thúc SFC.
- **Nguồn:** 51d7829ad405, trang PDF 115
- **Kiểm:** manual — Rà logic kết thúc block theo target

## Mẫu tham chiếu

| Mẫu | Nội dung |
|---|---|
| [motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md) | Coil và permissive |
| [one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md) | Cạnh lên |
| [step_sequence](../30_templates/G03_sequence/step_sequence/README.md) | One-hot, watchdog |
| [threshold_alarm_hysteresis](../30_templates/G04_analog/threshold_alarm_hysteresis/README.md) | Hysteresis |
| [rtu_master_poll_cycle](../30_templates/G05_comm/rtu_master_poll_cycle/README.md) | Adapter truyền thông |
| [axis_move_absolute_handshake](../30_templates/G07_motion/axis_move_absolute_handshake/README.md) | Adapter motion |
| [auto_manual_mode](../30_templates/G08_system/auto_manual_mode/README.md) | Chế độ |
| [runtime_hour_meter](../30_templates/G08_system/runtime_hour_meter/README.md) | Khôi phục dữ liệu |

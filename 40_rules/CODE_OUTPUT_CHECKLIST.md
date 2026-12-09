# Checklist trước khi trả code

Mức kiểm chứng của bộ quy tắc: tối đa **software_checked**. Xem [README](README.md) để biết mức ưu tiên và phạm vi.

## C-01 — Xác nhận yêu cầu

- **Mức:** MUST
- **Quy tắc:** Hỏi đủ CPU, IDE, I/O, điện áp, logic NC/NO, trình tự, chu kỳ, đơn vị, trạng thái lỗi và an toàn; áp dụng S-16 trước khi chốt code.
- **Lý do:** Thiếu dữ liệu làm sai ánh xạ và phản ứng lỗi.
- **Nguồn:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Kiểm:** manual — Checklist yêu cầu và giả định đã xác nhận

## C-02 — Tra nguồn đúng profile

- **Mức:** MUST
- **Quy tắc:** Tra manual và mẫu gần nhất; ghi doc_id + trang PDF 1-based cho tri thức lấy từ nguồn; ghi thiết kế thêm, không có nguồn khi chưa xác minh.
- **Lý do:** Ngăn dùng nhầm lệnh hoặc trang.
- **Nguồn:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Kiểm:** manual — Đối chiếu trang trích

## C-03 — Đầu ra ST và Ladder

- **Mức:** MUST
- **Quy tắc:** Cung cấp ST và Ladder cùng ngữ nghĩa, bảng I/O và chú thích target; nếu ngoài phạm vi IR thì nêu rõ phần chưa hỗ trợ, không xuất logic gần đúng.
- **Lý do:** Đảm bảo đối chiếu hai biểu diễn.
- **Nguồn:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Kiểm:** manual — Đối chiếu ST, IR và bản Ladder

## C-04 — Validate trước bàn giao

- **Mức:** MUST
- **Quy tắc:** Dùng validate_code cho IR với lint và testcase, hoặc ladder_ir.py validate và plc_lint.py; chạy mô phỏng ST/IL qua evaluate_templates khi phù hợp. Sửa lỗi và rà warning/info.
- **Lý do:** Schema không chứng minh logic vận hành.
- **Nguồn:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Kiểm:** manual — Kết quả thực của các lệnh kiểm tra

## C-05 — Test tình huống lỗi

- **Mức:** MUST
- **Quy tắc:** Thêm testcase scan đầu, Stop, lỗi sensor/drive, timeout, reset, Start giữ, interlock và biên analog theo phạm vi. Chứng minh invariant tải quan trọng.
- **Lý do:** Happy path không đủ để kiểm chứng bảo vệ.
- **Nguồn:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Kiểm:** testcase — Ca lỗi và thuộc tính theo từng máy

## C-06 — Công bố giả định và cold start

- **Mức:** MUST
- **Quy tắc:** Ghi địa chỉ đề xuất, cực tính, đơn vị, retentive, time base, giá trị safe, quy trình khởi động và phần phải xác nhận trên target.
- **Lý do:** Giảm rủi ro triển khai sai.
- **Nguồn:** repo_convention — [G08_system/runtime_hour_meter](../30_templates/G08_system/runtime_hour_meter/README.md)
- **Kiểm:** manual — README hoặc phần bàn giao

## C-07 — Mức kiểm chứng trung thực

- **Mức:** MUST
- **Quy tắc:** Chỉ ghi software_checked nếu đã chạy kiểm phần mềm thành công; ghi rõ chưa import/build IDE, chưa chạy PLC thật; nếu chưa chạy thì nêu chưa kiểm.
- **Lý do:** Không đánh đồng mô hình với thiết bị thực.
- **Nguồn:** repo_convention — [G10_textbook_projects/ratio_blending_control](../30_templates/G10_textbook_projects/ratio_blending_control/README.md)
- **Kiểm:** manual — Log thực thi và phạm vi kiểm

## C-08 — Nguồn và điểm cần duyệt

- **Mức:** MUST
- **Quy tắc:** Trích nguồn từng quyết định kỹ thuật, liệt kê phần thiết kế thêm, warning chưa xử lý và điều kiện người dùng cần xác nhận.
- **Lý do:** Giúp người duyệt kiểm tra nguồn và giới hạn.
- **Nguồn:** repo_convention — [G10_textbook_projects/cascade_temp_flow_control](../30_templates/G10_textbook_projects/cascade_temp_flow_control/README.md)
- **Kiểm:** manual — Bảng nguồn và kết quả kiểm

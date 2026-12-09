# Quy tắc an toàn

Mức kiểm chứng của bộ quy tắc: tối đa **software_checked**. Xem [README](README.md) để biết mức ưu tiên và phạm vi.

## S-01 — Mạch dừng khẩn độc lập

- **Mức:** MUST
- **Quy tắc:** Thiết kế E-stop, bảo vệ cửa và ngắt năng lượng theo đánh giá rủi ro bằng mạch an toàn độc lập; PLC thường chỉ giám sát trạng thái.
- **Lý do:** Lỗi PLC không được vô hiệu hóa chức năng an toàn.
- **Nguồn:** 2858fe1bb0a9, trang PDF 53
- **Kiểm:** manual — Sơ đồ an toàn và nghiệm thu của người có năng lực

## S-02 — Stop ưu tiên

- **Mức:** MUST
- **Quy tắc:** Dùng nút Stop vật lý NC, chuẩn hóa StopOK TRUE khi mạch khỏe; mất StopOK phải chặn tải và lệnh chạy kể cả khi Start đang giữ.
- **Lý do:** Đứt dây hoặc dừng đồng thời Start phải dẫn đến dừng.
- **Nguồn:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Kiểm:** testcase — Stop và Start đồng thời; mất StopOK

## S-03 — Khóa chéo phần cứng

- **Mức:** MUST
- **Quy tắc:** Với contactor đảo chiều, yêu cầu khóa chéo điện/cơ khí phù hợp và khóa chéo phần mềm; tải loại trừ khác cần biện pháp tương ứng theo rủi ro.
- **Lý do:** Hai contactor đảo chiều cùng đóng có thể gây ngắn mạch.
- **Nguồn:** 22256a8f4e25, trang PDF 771
- **Kiểm:** manual — Sơ đồ khóa chéo và thiết bị thực

## S-04 — Khóa chéo tại tải

- **Mức:** MUST
- **Quy tắc:** Đặt điều kiện khóa chéo và permissive tại rung cấp lệnh tải; chứng minh hai tải loại trừ không cùng bật.
- **Lý do:** Một lỗi chuyển bước không được cấp hai lệnh xung đột.
- **Nguồn:** repo_convention — [G01_basic/forward_reverse](../30_templates/G01_basic/forward_reverse/README.md)
- **Kiểm:** lint — L012

## S-05 — Reset theo cạnh

- **Mức:** MUST
- **Quy tắc:** Reset lỗi theo cạnh lên khi nguyên nhân đã hết và điều kiện phục hồi hợp lệ; Reset không phải Start.
- **Lý do:** Nút giữ không được tự xóa lỗi mới.
- **Nguồn:** repo_convention — [G08_system/alarm_latch_ack](../30_templates/G08_system/alarm_latch_ack/README.md)
- **Kiểm:** testcase — Giữ Reset; lỗi tái xuất hiện; Reset và Start đồng thời

## S-06 — Không tự chạy lại

- **Mức:** MUST
- **Quy tắc:** Sau Stop, lỗi, mất liên lạc hoặc đổi chế độ có nguy cơ chuyển động, yêu cầu lệnh Start mới sau khi đã nhả nút và khôi phục điều kiện.
- **Lý do:** Ngăn chuyển động bất ngờ.
- **Nguồn:** repo_convention — [G06_drive/vfd_comm_loss_fallback](../30_templates/G06_drive/vfd_comm_loss_fallback/README.md)
- **Kiểm:** testcase — Mất và phục hồi liên lạc khi Start giữ

## S-07 — Khởi động nguồn an toàn

- **Mức:** MUST
- **Quy tắc:** Khi cấp điện hoặc CPU trở về RUN, xác lập trạng thái an toàn, không khôi phục lệnh chạy hay bước nguy hiểm từ bộ nhớ; kiểm tra cả cấu hình phản ứng output khi STOP.
- **Lý do:** CPU có thể khởi tạo hoặc giữ ảnh output theo cấu hình.
- **Nguồn:** 2858fe1bb0a9, trang PDF 64
- **Kiểm:** testcase — Cold start; Start giữ; warm restart cần kiểm target

## S-08 — Mất tín hiệu analog

- **Mức:** MUST
- **Quy tắc:** Kiểm tra dải raw và chất lượng tín hiệu trước scale; tín hiệu không hợp lệ phải báo lỗi và đưa cơ cấu về trạng thái an toàn đã xác định.
- **Lý do:** Giá trị đo hỏng có thể tạo lệnh sai.
- **Nguồn:** repo_convention — [G10_textbook_projects/ultrasonic_hopper_level_station](../30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/README.md)
- **Kiểm:** testcase — Đứt dây; quá dải; phục hồi tín hiệu

## S-09 — Timeout bước

- **Mức:** MUST
- **Quy tắc:** Mỗi bước chờ phản hồi có giới hạn thời gian theo thiết bị; hết hạn chốt lỗi, dừng hoặc chuyển trạng thái phục hồi đã đánh giá.
- **Lý do:** Tránh chờ vô hạn khi sensor hoặc cơ cấu hỏng.
- **Nguồn:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Kiểm:** testcase — Phản hồi không đến; phản hồi sát hạn

## S-10 — Watchdog CPU

- **Mức:** MUST
- **Quy tắc:** Xác minh cấu hình watchdog và phản ứng lỗi scan của CPU đích; phối hợp bảo vệ độc lập khi CPU dừng.
- **Lý do:** VC dừng chương trình khi thời gian thực thi vượt watchdog.
- **Nguồn:** 8d9225e42bea, trang PDF 28
- **Kiểm:** manual — Thời gian scan tối đa và phản ứng STOP

## S-11 — Một nơi ghi output

- **Mức:** MUST
- **Quy tắc:** Mỗi output BOOL vật lý có một coil normal cuối cùng, gom yêu cầu trước khi ghi; tránh nhiều task cùng ghi.
- **Lý do:** Thứ tự ghi có thể che lệnh dừng.
- **Nguồn:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Kiểm:** lint — L001

## S-12 — Auto và Manual loại trừ

- **Mức:** MUST
- **Quy tắc:** Tách yêu cầu Auto/Manual và bảo đảm không đồng thời cấp lệnh; cả hai chịu giới hạn và permissive chung.
- **Lý do:** Manual không được bỏ qua bảo vệ.
- **Nguồn:** repo_convention — [G08_system/auto_manual_mode](../30_templates/G08_system/auto_manual_mode/README.md)
- **Kiểm:** testcase — Đổi mode khi đang chạy; hai yêu cầu đồng thời

## S-13 — Giới hạn analog

- **Mức:** MUST
- **Quy tắc:** Giới hạn setpoint và output theo dải thiết bị, đơn vị và trạng thái lỗi; giới hạn giá trị trước chuyển kiểu.
- **Lý do:** Tránh tràn số và lệnh vượt giới hạn vật lý.
- **Nguồn:** repo_convention — [G04_analog/pi_controller](../30_templates/G04_analog/pi_controller/README.md)
- **Kiểm:** property — Output luôn trong dải cấu hình

## S-14 — Chặn chia không

- **Mức:** MUST
- **Quy tắc:** Mọi DIV có mẫu số có thể bằng 0 phải có điều kiện bảo vệ phù hợp kiểu; REAL dùng dải epsilon có đơn vị, xử lý nhánh lỗi rõ.
- **Lý do:** Lỗi chia có thể dừng hoặc làm sai chương trình.
- **Nguồn:** repo_convention — [00_conformance/analog_real_math](../30_templates/00_conformance/analog_real_math/README.md)
- **Kiểm:** lint — L009

## S-15 — So sánh REAL theo dải

- **Mức:** MUST
- **Quy tắc:** Không dùng EQ/NE chính xác cho REAL trong analog_v1; chọn dung sai hoặc hysteresis theo yêu cầu kỹ thuật.
- **Lý do:** Sai số biểu diễn và nhiễu có thể làm so sánh không ổn định.
- **Nguồn:** repo_convention — [00_conformance/analog_compare_alarm](../30_templates/00_conformance/analog_compare_alarm/README.md)
- **Kiểm:** lint — L010

## S-16 — Thiếu dữ kiện an toàn

- **Mức:** MUST
- **Quy tắc:** Hỏi người dùng về cơ cấu, trạng thái mất điện, năng lượng tích trữ, interlock, cảm biến, vị trí an toàn và yêu cầu dừng nếu chưa rõ; chưa đủ thì chỉ đưa thiết kế điều kiện, không đưa thông số vận hành giả định là an toàn.
- **Lý do:** Trạng thái an toàn phụ thuộc máy.
- **Nguồn:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Kiểm:** manual — Thiết kế thêm, không có nguồn; người dùng xác nhận đánh giá rủi ro

## S-17 — Ứng dụng bảo vệ tính mạng

- **Mức:** MUST
- **Quy tắc:** Không cung cấp PLC thường như giải pháp bảo vệ tính mạng hoàn chỉnh; cảnh báo cần thiết kế safety-rated, đánh giá PL/SIL theo chuẩn áp dụng, chuyên gia thẩm định và xác nhận độc lập.
- **Lý do:** Điều khiển thường cần bảo vệ độc lập khi có nguy cơ gây thương tích.
- **Nguồn:** 2858fe1bb0a9, trang PDF 53
- **Kiểm:** manual — Hồ sơ đánh giá rủi ro; PL/SIL cụ thể cần nguồn tiêu chuẩn riêng

## S-18 — Quá tải và permissive

- **Mức:** MUST
- **Quy tắc:** Với động cơ, xác định phản hồi quá tải, cầu dao và điều kiện cho phép; không chạy khi permissive mất.
- **Lý do:** Bảo vệ thiết bị khi quá tải hoặc không có điều kiện chạy.
- **Nguồn:** 6a68d631c972, trang PDF 43, 44
- **Kiểm:** testcase — Quá tải; cầu dao mất; yêu cầu chiều đối nghịch

## S-19 — Giám sát phản hồi tải

- **Mức:** MUST
- **Quy tắc:** So sánh lệnh và phản hồi contactor/drive nếu có; quá thời gian cho phép phải báo lỗi và chặn chạy.
- **Lý do:** Phát hiện cơ cấu không đáp ứng hoặc kẹt.
- **Nguồn:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Kiểm:** testcase — Có lệnh nhưng không feedback; feedback còn khi ngắt

## S-20 — Mất truyền thông

- **Mức:** MUST
- **Quy tắc:** Kiểm độ tươi dữ liệu, Busy/Done/Error, timeout; mất liên lạc đưa lệnh về trạng thái an toàn; không dùng dữ liệu cũ như hợp lệ.
- **Lý do:** Giá trị cuối có thể không còn phản ánh thiết bị.
- **Nguồn:** repo_convention — [G05_comm/rtu_timeout_retry](../30_templates/G05_comm/rtu_timeout_retry/README.md)
- **Kiểm:** testcase — Timeout; dữ liệu cũ; phục hồi

## S-21 — Giới hạn trục

- **Mức:** MUST
- **Quy tắc:** Chặn chuyển động hướng limit tác động; tuyệt đối chỉ chạy khi homed và giới hạn tọa độ hợp lệ; kiểm tra cơ chế dừng vật lý phù hợp.
- **Lý do:** Ngăn chuyển động vượt hành trình.
- **Nguồn:** repo_convention — [G07_motion/axis_soft_limits_guard](../30_templates/G07_motion/axis_soft_limits_guard/README.md)
- **Kiểm:** testcase — Limit từng chiều; chưa home; tọa độ ngoài dải

## S-22 — Trạng thái an toàn theo cơ cấu

- **Mức:** MUST
- **Quy tắc:** Xác định trạng thái mất điện/khí, van lò xo hay giữ vị trí, tải treo và năng lượng tích trữ; không mặc định mọi output FALSE là an toàn.
- **Lý do:** Một số cơ cấu cần giữ hoặc kiểm soát năng lượng để tránh rơi.
- **Nguồn:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Kiểm:** manual — Thiết kế thêm, không có nguồn; sơ đồ năng lượng và đánh giá rủi ro

## S-23 — Không ghi input

- **Mức:** MUST
- **Quy tắc:** Không ghi ảnh input từ logic máy; tín hiệu mô phỏng và HMI phải có giao diện riêng.
- **Lý do:** Tránh giả mạo phản hồi thực và sai quyền ghi.
- **Nguồn:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Kiểm:** lint — L004

## S-24 — Trip độc lập

- **Mức:** MUST
- **Quy tắc:** Bảo vệ quá nhiệt, chống tràn và chạy khô khi cần chức năng an toàn phải có biện pháp độc lập theo đánh giá rủi ro; trip phần mềm chỉ bổ sung.
- **Lý do:** Logic thường có thể mất trạng thái khi cold start.
- **Nguồn:** repo_convention — [G04_analog/high_high_trip](../30_templates/G04_analog/high_high_trip/README.md)
- **Kiểm:** manual — Rà soát sơ đồ bảo vệ và thử lỗi thực

## S-25 — Dừng bước và phục hồi riêng

- **Mức:** MUST
- **Quy tắc:** Khi Stop hoặc trip, hủy lệnh bước; đưa máy về trạng thái logic đã xác định. Chỉ homing hoặc phục hồi theo quy trình riêng có permissive và lệnh mới.
- **Lý do:** Idle logic không chứng minh cơ cấu đã về Home.
- **Nguồn:** repo_convention — [G03_sequence/pneumatic_sequence](../30_templates/G03_sequence/pneumatic_sequence/README.md)
- **Kiểm:** testcase — Stop ở từng bước; xác nhận lại Home trước Start

## S-26 — Không tự reset drive mặc định

- **Mức:** MUST
- **Quy tắc:** Giới hạn và giám sát reset drive; chỉ reset khi đứng yên và điều kiện hãng cho phép. AutoRestart mặc định FALSE; ngoại lệ cần người duyệt đánh giá rủi ro riêng.
- **Lý do:** Reset lặp có thể che lỗi hoặc gây chuyển động.
- **Nguồn:** repo_convention — [G06_drive/vfd_fault_auto_reset](../30_templates/G06_drive/vfd_fault_auto_reset/README.md)
- **Kiểm:** testcase — Hết số lần reset; fault còn; AutoRestart FALSE

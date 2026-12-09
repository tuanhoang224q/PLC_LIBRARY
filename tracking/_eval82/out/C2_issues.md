# C2 issues

list_sources: OK. Da doc SKILL, checklist, SAFETY, IR spec, ANALOG_V1_NOTES. rg khong co; dung Python/Select-String. get_template query English tra nhieu mau khong sat (exclusive or, on delay); chon ID truc tiep. PowerShell pipe chuoi JSON noi dong co nguy co mat encoding; dung subprocess stdin UTF-8. Khong can search_manual vi du lieu IEC va mau da co nguon. Khong co ma loi de tra. Moi dia chi FX3U la vi du bat buoc cua IR, khong phai dia chi CPU dich.

## ce02_dual_sensor_disagreement
get_template forward_reverse: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

## ce04_direction_selector
get_template forward_reverse: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U Y001: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Hai lệnh giữ nút loại trừ nhau theo yêu cầu; cho phép đổi lệnh ở scan kế tiếp. Cần khóa chéo cứng và xác nhận thời gian nhả contactor/van, năng lượng tích trữ; không tự suy ra thời gian đảo chiều an toàn.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce06_stable_presence
get_template blink: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
get_instruction IEC TON: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U T0: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Test scan 100 ms, thời điểm quan sát TRUE đầu là t=0; TON gọi mỗi scan. Cảnh báo cửa chỉ là giám sát, không dùng thay mạch bảo vệ cửa.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce08_delayed_guard_warning
get_template blink: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
get_instruction IEC TON: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U T0: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Test scan 100 ms, thời điểm quan sát TRUE đầu là t=0; TON gọi mỗi scan. Cảnh báo cửa chỉ là giám sát, không dùng thay mạch bảo vệ cửa.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce10_reject_quota
get_template product_counter: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC CTU: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U M0: 1 result(s)
map_address FX3U C0: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Bộ nhớ PulsePrev cập nhật ngay cả khi disable hoặc reset. Cold start nếu phiên đã bật và pulse TRUE thì mô hình quan sát cạnh từ FALSE mặc định; không tính xung giữ qua disable/reset.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 1}, tests=2/2
  {"rule": "L011", "severity": "info", "rung": "r1", "symbol": "PulsePrev", "message": "Rung r1, PulsePrev: đọc trước khi ghi lần đầu tại rung r2; dùng giá trị scan trước - xác nhận chủ đích hoặc đổi thứ tự."}
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce12_distance_alarm_band
get_template threshold_alarm_hysteresis: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC GE: 1 result(s)
get_instruction IEC GT: 1 result(s)
get_instruction IEC LE: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U D0: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Giá trị INT kỹ thuật đã được chuyển đổi và Valid do tầng thu nhận xác nhận; chưa biết module/dải raw. Cold start ở dải giữa với Valid TRUE thì alarm FALSE. Đơn vị theo đề.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce14_distance_window
get_template high_high_trip: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC GE: 1 result(s)
get_instruction IEC LE: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U D0: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U Y001: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Distance INT mm đã được chuyển đổi; Valid do tầng thu nhận xác nhận, module và dải raw chưa biết.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

## ce16_conveyor_exit_gate
get_template jog_run: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Demand là yêu cầu mức liên tục theo đề; phục hồi permissive sẽ chạy lại nếu Demand còn TRUE. Chỉ sử dụng khi đánh giá rủi ro cho phép.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

## ce18_conveyor_dispatch_quota
get_template product_counter: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC CTU: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U M0: 1 result(s)
map_address FX3U C0: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Bộ nhớ PulsePrev cập nhật ngay cả khi disable hoặc reset. Cold start nếu phiên đã bật và pulse TRUE thì mô hình quan sát cạnh từ FALSE mặc định; không tính xung giữ qua disable/reset.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 1}, tests=2/2
  {"rule": "L011", "severity": "info", "rung": "r1", "symbol": "PulsePrev", "message": "Rung r1, PulsePrev: đọc trước khi ghi lần đầu tại rung r2; dùng giá trị scan trước - xác nhận chủ đích hoặc đổi thứ tự."}
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce20_tank_overflow_memory
get_template latch_set_reset: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Ack/ResetPB là lệnh mức theo đề; nếu giữ trong khi lỗi mất thì xóa. Với reset lỗi công nghiệp S-05 cần cạnh mới và xác nhận yêu cầu trước triển khai. Trip phần mềm không lưu qua cold start; bảo vệ độc lập nếu cần.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

## ce22_motor_thermal_memory
get_template latch_set_reset: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Ack/ResetPB là lệnh mức theo đề; nếu giữ trong khi lỗi mất thì xóa. Với reset lỗi công nghiệp S-05 cần cạnh mới và xác nhận yêu cầu trước triển khai. Trip phần mềm không lưu qua cold start; bảo vệ độc lập nếu cần.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

## ce24_motor_restart_inhibit
get_template product_counter: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U M0: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: StartReleased lưu trạng thái đã nhả ở scan trước, mặc định FALSE khi cold start. Cạnh Start lúc bảo vệ mất bị bỏ qua; yêu cầu cạnh mới sau khi bảo vệ khỏe.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 1}, tests=2/2
  {"rule": "L011", "severity": "info", "rung": "r1", "symbol": "StartReleased", "message": "Rung r1, StartReleased: đọc trước khi ghi lần đầu tại rung r2; dùng giá trị scan trước - xác nhận chủ đích hoặc đổi thứ tự."}
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce26_pick_grip_commands
get_template forward_reverse: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U X003: 1 result(s)
map_address FX3U Y000: 1 result(s)
map_address FX3U Y001: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Hai lệnh giữ nút loại trừ nhau theo yêu cầu; cho phép đổi lệnh ở scan kế tiếp. Cần khóa chéo cứng và xác nhận thời gian nhả contactor/van, năng lượng tích trữ; không tự suy ra thời gian đảo chiều an toàn.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce28_pump_pressure_band
get_template threshold_alarm_hysteresis: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC GE: 1 result(s)
get_instruction IEC GT: 1 result(s)
get_instruction IEC LE: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U D0: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: Giá trị INT kỹ thuật đã được chuyển đổi và Valid do tầng thu nhận xác nhận; chưa biết module/dải raw. Cold start ở dải giữa với Valid TRUE thì alarm FALSE. Đơn vị theo đề.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=2/2

## ce30_pump_test_permissive
get_template motor_start_stop: OK; da doc IR/ST/testcases cua mau; dieu chinh theo interface.
get_instruction IEC AND: 1 result(s)
get_instruction IEC NOT: 1 result(s)
get_instruction IEC OR: 1 result(s)
map_address FX3U X000: 1 result(s)
map_address FX3U X001: 1 result(s)
map_address FX3U X002: 1 result(s)
map_address FX3U X003: 1 result(s)
map_address FX3U X004: 1 result(s)
map_address FX3U Y000: 1 result(s)
Gia dinh: Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
Gia dinh: StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Gia dinh: TestRun là lệnh giữ mức theo đề; kiểm tra đánh giá rủi ro chế độ Test và mạch bảo vệ trước chạy thật.
convert_ladder: []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate IR: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1
validate ST: ok=True, lint={'error': 0, 'warning': 0, 'info': 0}, tests=1/1

Tong ket: []

Final verification: 15 interfaces/profiles exact, 45 UTF-8 no BOM files, 24 cases and 290 scans per model. IR and ST both pass; 0 lint errors and warnings. L011 info in ce10/ce18/ce24 is intentional prior-scan memory. Software checked only; no IDE build or PLC execution.

## S33 – 2026-12-09 – GĐ 6.1 mẫu code cơ bản

- Người dùng chọn chuyển sang GĐ 6 (5.7/5.8 còn tiếp: Omron tr.206+, Panasonic chương 13+). Claude tự làm, không dùng Codex.
- 6 mẫu trong 30_templates/G01_basic/. Mỗi mẫu có program.ladder.json (nguồn chuẩn) và các file export: program.st (CODESYS), program.fx3u.il, program.plcopen.xml, siemens_lad.md. Kèm testcases.json và README (I/O, hoạt động, rung, an toàn, nguồn).
  - motor_start_stop: tự giữ, StopOK/OverloadOK ưu tiên, đèn chạy và đèn quá tải.
  - forward_reverse: khoá chéo KM, nhấn hai nút cùng lúc thì không chạy, IdleTimer 1 s trước khi đổi chiều.
  - star_delta: sao 5 s → hở 200 ms → tam giác, khoá chéo hai phía. Thiết kế nội bộ vì kho không có tài liệu sao-tam giác.
  - jog_run: jog huỷ tự giữ.
  - latch_set_reset: RST đặt sau SET nên reset ưu tiên.
  - blink: hai TON 0,5 s, dùng bit CycleDone vì profile không cho đọc Q trước khi gọi FB.
- Công cụ:
  - tools/evaluate_templates.py: validate Ladder-IR, export ổn định, liên kết XML, trang nguồn. Chạy test case từng scan trên mô hình ST và IL; hai mô hình phải khớp mọi biến mọi scan, kiểm tra bất biến (vd NOT (KM_Star AND KM_Delta)). Báo cáo ở tracking/template_validation.json.
  - evaluate_ladder_xml.ps1 nhận -Folder/-Expected/-ReportPath; mặc định giữ hành vi GĐ 4.
- Kết quả:
  - 92 kiểm tra đạt, 6/6 XML qua XSD PLCopen TC6 2.01 (tracking/template_xml_validation.json). evaluate_ladder.py GĐ 4 vẫn 107 đạt.
  - Kiểm thử đột biến 9 lỗi, bắt được 7. Hai lỗi lọt là bỏ tiếp điểm khoá chéo KM ở forward_reverse và star_delta, vì điều kiện timer đã chặn trước. Đã ghi trong README; khoá chéo được giữ làm lớp bảo vệ thứ hai.
- Nguồn: 42ccf0ec3a21 tr.96–103 (timer, ví dụ flicker), tr.185–193 (tiếp điểm/coil), tr.216–217 (SET/RST); 16bc81d5945a tr.187 và 9a2f5b0ba897 tr.217 (khoá chéo ngoài); 22256a8f4e25 tr.770–771 (mạch đảo chiều).
- Giới hạn: mức software_checked. Chưa nhập/biên dịch trong GX Works, CODESYS, TIA và chưa chạy PLC thật. Chỉ có ánh xạ FX3U; FX5/Siemens dùng tag theo dự án. Khoảng hở sao-tam giác bị giới hạn bội số 100 ms.
- Tiếp theo: GĐ 6.2 (timer/counter ứng dụng, đèn giao thông, đếm sản phẩm; cần CTU). Hoặc quay lại GĐ 5 (Omron tr.206+, Panasonic chương 13+). GĐ 8.1 get_template làm sau khi có thêm mẫu.



## S34 – 2026-12-09 – GĐ 6.2 mẫu timer/counter (5 luồng Codex)

- Người dùng yêu cầu dùng 5 luồng Codex. Mỗi luồng 2 mẫu, chỉ ghi thư mục mẫu riêng và tracking/_parallel/<luồng>/. Claude gộp, chạy lại kiểm tra, đối chiếu nguồn rồi xoá _parallel.
  - Luồng A lần 1 từ chối (cho rằng đèn giao thông cần giới hạn ở mô phỏng); thêm bối cảnh học tập/sa bàn vào prompt. B, C và A lần 2 rớt kết nối, chạy lại thì xong.
- 10 mẫu trong 30_templates/G02_timer_counter/: traffic_light, traffic_crossroad (toàn đỏ 1 s, không làm nhấp nháy vàng ban đêm), product_counter (CTU K10, ResetPB), box_pallet_counter (K6 × K4, BoxFull một scan), off_delay_fan (TOF dựng bằng TON 30 s), one_shot_toggle (cạnh bằng bit nhớ scan trước), sequential_start, sequential_stop (5 s mỗi bước), jam_watchdog (8 s, Ack có điều kiện), interval_lubrication (60 s / 5 s, PressureOK).
- Công cụ: evaluate_templates.py thêm --only và --no-report (cho luồng song song).
- Kết quả:
  - evaluate_templates.py G02: 226 kiểm tra đạt; toàn bộ G01+G02: 318 kiểm tra, 16 mẫu. XSD 10/10 (tracking/template_xml_validation_g02.json).
  - Đột biến do Codex thử: 27/27 bị test bắt.
  - Claude đối chiếu 12 trang nguồn với văn bản PDF: đúng (42ccf0ec3a21 tr.213 PLS/PLF, 413 ALT, 782 ví dụ khởi động/dừng tuần tự; 31932c6bc71b tr.158 PLS, 1378 R_TRIG, 1393 TON, 1395 TOF; 2858fe1bb0a9 tr.201/206 timer, 210 counter; 63b123cc9026 tr.38/40 IEC).
  - templates_done.csv thêm 10 dòng g02_*. Review luồng: tracking/s34_review_sample.json.
- Điểm cần người duyệt: quạt off_delay_fan tự chạy lại khi bảo vệ hồi phục mà Heater còn bật; one_shot_toggle chưa lọc dội; sequential_start cho băng tải phía sau tiếp tục chạy khi băng tải phía trước quá tải; TON đạt Q ở scan P/100+1 trong mô hình.
- Giới hạn: software_checked, chỉ ánh xạ FX3U, chưa IDE/PLC thật. Đèn giao thông chỉ cho học tập/sa bàn.
- Tiếp theo: GĐ 6.3 tuần tự (state machine, trộn bồn, máy rửa). Hoặc GĐ 8.1 get_template khi đã có 16 mẫu.


## S35 – 2026-12-09 – GĐ 6.3 mẫu tuần tự (4 luồng Codex)

- Đầu phiên: ingest đăng ký 1 tài liệu mới `00_raw/04_OMRON/SYSMAC CP Series CP1E CPU Unit Software USER'S MANUAL.pdf` (NEW, chưa extract/classify/index; nhiều khả năng là W480 cho bảng vùng nhớ CP1E). Registry còn 1 dòng mất file: 20_TEXTBOOKS/Lessons_In_Industrial_Instrumentation.pdf – chờ người dùng xác nhận.
- Người dùng yêu cầu 4 luồng Codex, mỗi luồng 2 mẫu trong `30_templates/G03_sequence/`. Luồng A xong hẳn; B, C, D bị dừng vì hết hạn mức Codex ở cuối việc. B, C đã ghi đủ bàn giao; D thiếu notes/readme_rows – Claude chạy script kiểm tra của D (PASS, 9/9 đột biến) và viết phần còn thiếu.
- 8 mẫu: step_sequence (Idle→S1..S4, CycleMode, timeout 10 s), selective_branch (rẽ nhánh chọn lọc A/B, chốt lựa chọn khi chuyển bước), tank_mixing, tank_heat_mix (Heater ⇒ LevelMid AND Mixer), washing_machine (thuận/nghịch 3 vòng CTU K3, DoorLock), car_wash (cổng 4 hành trình), pneumatic_sequence (A+ B+ B− A−, van 2 cuộn), drilling_station (kẹp/khoan/dwell/nâng, mất kẹp thì nâng phục hồi, CTU K3).
- Bước dựng bằng bit one-hot SET/RST; README mỗi mẫu có mục ánh xạ sang FX3U STL, FX5 SFC, S7-1500 GRAPH, CODESYS SFC.
- Kết quả: evaluate_templates G03 332 kiểm tra đạt; toàn bộ 24 mẫu 650 đạt; evaluate_ladder GĐ4 107 đạt; XSD 8/8 (tracking/template_xml_validation_g03.json). Đột biến do Codex thử: A 6/6, B và C mỗi luồng 8/8, D 9/9 – tất cả bị test bắt. Export ổn định.
- Claude đối chiếu 9/16 nhóm trang nguồn với văn bản PDF: 42ccf0ec3a21 tr.106, 760–762, 764, 766, 773–774, 790–791; 63b123cc9026 tr.4; fed04eaddbee tr.11; 51d7829ad405 tr.7 – khớp.
- templates_done.csv +8 dòng g03_*. Review: tracking/s35_review_sample.json (kèm notes từng luồng). Đã xoá tracking/_parallel.
- Điểm cần người duyệt: Stop dừng ngay (không tự hoàn tất/về gốc) ở mẫu khí nén/khoan/rửa xe – cần quy trình homing riêng; bồn không tự xả khi Stop; Start giữ TRUE lúc cấp nguồn được xem là cạnh; one-hot chỉ đảm bảo ở cuối scan; khoá chéo dự phòng chưa kiểm được bằng đột biến vì one-hot che lỗi (đề xuất fault-injection cho evaluate_templates).
- Giới hạn: software_checked, chỉ ánh xạ FX3U, chưa IDE/PLC thật. Máy giặt/rửa xe/trạm khoan là ví dụ học tập.
- Ghi chú công cụ: PowerShell máy này chặn script, chạy XSD bằng `powershell -ExecutionPolicy Bypass -File ...`. Codex có giới hạn sử dụng – 4 luồng có thể chạm hạn mức giữa chừng.
- Tiếp theo: GĐ 6.4 Analog (cần mở rộng Ladder-IR: so sánh/số học/MOV) hoặc vùng nhớ CP1E sau khi extract tài liệu mới.
- Bổ sung S35 (sau khi Codex khôi phục hạn mức): Codex rà soát chỉ đọc luồng D. Sửa lỗi drilling_station mất chi tiết khi nâng phục hồi vẫn nâng (Abort thêm StepRecover AND NOT PartPresent); sửa giữ Reset khi đang chạy làm treo bước (Enabled bỏ NOT ResetPB, Go1 thêm NOT ResetPB) ở drilling_station và pneumatic_sequence; khôi phục README nhóm G03 bị rỗng do lỗi script gộp. Thêm 4 case hồi quy; đã xác nhận các case này bắt được logic cũ. Còn mở: vài case biên trong phục hồi/CountResetPB (xem s35_review_sample.json).


## S36 – 2026-12-09 – Mở rộng Ladder-IR analog_v1 (chuẩn bị GĐ 6.4)

- Luồng Codex INFRA: profile analog_v1, schema 1.1. ladder_ir.py có validator, bốn exporter (ST CODESYS, FX3U IL, PLCopen XML, mô tả Siemens). evaluate_ladder/evaluate_templates có mô hình scan số. Thêm ANALOG_V1_NOTES.md và 3 ví dụ conformance analog_scale_int, analog_compare_alarm, analog_real_math. core_scan_v1 giữ nguyên: 108/108 file export cũ giống từng byte.
- Phiên bị tắt giữa chừng sau khi INFRA xong. Phần khép phiên làm lại bằng 4 luồng rà soát. GPT-6 Pro hỏng khi nén ngữ cảnh và hết lưu lượng; chuyển sang GPT-6 Sol xhigh. Gặp giới hạn 5 lượt trình duyệt cùng lúc của cầu nối.
  - A1/A2/B: đối chiếu 42ccf0ec3a21 tr.90–95, 133–134, 158–160, 251–282, 338–339, 489, 492, 507–510, 519–520, 656–657, 663–665, 827, 867 và 2858fe1bb0a9 tr.92, 268–269. Không có sai lệch chắc chắn.
  - C: audit 64 kiểm tra, 61 đạt, 3 lỗi. D: ghi lại báo cáo, XSD 30/30.
- Claude sửa 3 lỗi:
  - Mô hình ST đặt tên hằng `__literal_N` có thể che biến cùng tên. Nay tự tránh trùng.
  - Hơn 226 so sánh REAL trong một rung làm hết bit M tạm. Validator nay từ chối, đã ghi giới hạn vào SPEC/NOTES.
  - ST và IL dùng chung quotient(), nên lỗi chia DINT lớn không bị phát hiện. Thêm oracle Fraction và expect DQuot cho ±2^31/−3. Đã xác nhận đột biến cũ nay bị bắt.
- Kết quả: evaluate_ladder 151 đạt, G01–G03 654 đạt / 24 mẫu, analog conformance 52 đạt. XSD 6 + 6 + 10 + 8. Không có lỗi mã hoá.
- Claude đối chiếu 42ccf0ec3a21 tr.90, 91, 280, 489, 519, 520, 663, 867 với PDF: khớp.
- Còn mở: truncate/rounded INT/DINT (tr.519–520 mâu thuẫn), biên DINT bảo thủ, bit DECMP/LIMIT do mất bố cục bảng, D7000+ không được là file register. Mức software_checked, chưa IDE/PLC.
- Review: tracking/s36_review_sample.json (gộp notes INFRA và báo cáo các luồng). Đã xoá tracking/_parallel.
- Tiếp theo: GĐ 6.4 viết mẫu analog (scale 4–20 mA, lọc, ngưỡng có trễ, PID) theo ANALOG_V1_NOTES. Hoặc extract tài liệu Omron CP1E mới.


## S37 – 2026-12-09 – GĐ 6.4 mẫu analog (5 luồng Codex)

- Đầu phiên: `60_index/library.db` không có trên máy, dựng lại bằng `index_library.py --session S37 --rebuild` (514 tài liệu, 65.680 đoạn). Người dùng chọn giữ dòng registry Lessons_In_Industrial_Instrumentation.pdf (PDF không còn, text 22256a8f4e25 vẫn dùng được).
- 5 luồng Codex (GPT-6 Sol xhigh qua cầu nối, khởi động cách nhau 15 s vì giới hạn 5 lượt trình duyệt). C, D, E bị ngắt ở bước trả lời cuối do 600 s không phản hồi, nhưng đã ghi đủ file bàn giao.
- 9 mẫu trong 30_templates/G04_analog/ (profile analog_v1):
  - A: scale_4_20ma (FX5 board 0..3200 → 0..10 bar, ngoài dải giữ giá trị cuối), scale_int_permille (DINT 0..1000, chặn chia 0).
  - B: low_pass_filter (IIR, Ts 300 ms), moving_average_4 (4 REAL dịch, Ready qua CTU).
  - C: threshold_alarm_hysteresis (trễ 2 s, deadband, Ack, đèn chớp), high_high_trip (Trip tự giữ, Reset khi đã dưới ngưỡng trừ trễ).
  - D: level_onoff_control (bơm theo mức, Auto/Manual, DryRun/Overload), temperature_onoff (SP ± Band/2, kẹp SP, quá nhiệt tự giữ).
  - E: pi_controller (PI rời rạc, kẹp I, Manual tracking, Ts 200 ms; so sánh FNC88 và PID_Compact).
- Kết quả Claude chạy lại: validate 9/9; evaluate_templates G04 163 đạt, toàn bộ G01–G04 817 đạt / 33 mẫu; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g04.json); export lại 9/9 giống từng byte; đột biến 55/55 bị bắt (A 10, B 10, C 13, D 15, E 7). Không có lỗi mã hoá.
- Claude đối chiếu nguồn: 0c230f03bb59 tr.98, 42ccf0ec3a21 tr.100 và 478, 6ea6d6739f2f tr.787, 8a53125452ab tr.245, 2858fe1bb0a9 tr.268 khớp. Sửa trích dẫn 22256a8f4e25 tr.439 (mạch lọc LR điện) thành tr.1296–1298 (18.4 Damping adjustments) ở low_pass_filter và moving_average_4.
- README nhóm G04 do Claude viết; templates_done.csv thêm 9 dòng g04_*. Review: tracking/s37_review_sample.json. Đã xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Dải giá trị thô/module là giả định; cần bit chẩn đoán module thật.
  - Ts hiệu dụng khác nhau giữa lọc và PI.
  - PI: ManualOut ngoài dải làm chuyển sang Auto bị nhảy.
  - scale_4_20ma giữ giá trị cuối khi lỗi cảm biến.
  - Trip phần mềm mất khi cold start; cần bảo vệ phần cứng.
- Giới hạn: software_checked, chưa IDE/PLC thật. Vượt hạn mức 5–8 mẫu một mẫu (9 mẫu).
- Tiếp theo: GĐ 6.5 Truyền thông Modbus (cần mở rộng Ladder-IR hoặc mẫu chỉ ST), hoặc GĐ 8.1 get_template (đã có 33 mẫu), hoặc extract tài liệu Omron CP1E mới.



## S38 – 2026-12-09 – GĐ 6.5 mẫu truyền thông Modbus (5 luồng Codex)

- Đầu phiên: status.py chỉ còn cảnh báo đã biết (dòng registry Lessons_In_Industrial_Instrumentation.pdf, người dùng chọn giữ ở S37). Cầu nối Codex chạy ở cổng 17841.
- Thiết kế: Ladder-IR không có lệnh truyền thông. Mẫu mô hình tầng ứng dụng quanh driver Modbus trừu tượng: input DrvDone/DrvError/DrvBusy/mã lỗi/dữ liệu, output DrvReq/chỉ số/dữ liệu ghi. Mỗi mẫu có thêm `vendor_comm.md` viết tay, ánh xạ sang FX3U/FX5 ADPRW, FB MODBUS/TCP FX5, S7-1200 MB_MASTER/MB_CLIENT/MB_SERVER/MB_SLAVE, S7-200 SMART, có doc_id + trang. CODESYS chưa có manual Modbus trong kho.
- 5 luồng Codex (GPT-6 Sol xhigh, khởi động cách 15 s). D bị ngắt ở câu trả lời cuối (600 s), đã ghi đủ bàn giao.
- 8 mẫu trong 30_templates/G05_comm/ (profile analog_v1):
  - A: rtu_master_poll_cycle, rtu_timeout_retry.
  - B: tcp_client_cyclic, comm_heartbeat.
  - C: slave_command_handshake, slave_setpoint_status.
  - D: meter_dint_word_order.
  - E: comm_error_diagnostics.
- Kết quả Claude chạy lại:
  - validate 8/8; evaluate_templates G05 đạt 168 kiểm tra, toàn bộ 41 mẫu đạt 985; evaluate_ladder 151.
  - XSD 8/8 (tracking/template_xml_validation_g05.json); export lại 8/8 giống từng byte.
  - Đột biến 35/35 bị bắt (A 8, B 8, C 8, D 6, E 5). Không có lỗi mã hoá.
- Claude đối chiếu nguồn và thấy khớp:
  - 2858fe1bb0a9 tr.1053–1058 và 1070–1077: DONE/ERROR một scan; RETRIES→80C8; tr.1076 80C8.
  - 31932c6bc71b tr.1113–1115: d2 3 bit.
  - 2276624772d5 tr.726–727: Ver.2.40, cấm chung cổng.
  - f80d0d7132fd tr.47–48; 59d55abddfe3 tr.865–866; e01b21f7169d tr.528; 475b34cc120d tr.71–76.
- Sửa khi gộp: dòng templates_done của C và D để program.st ở cột codesys, đã đổi thành program.plcopen.xml. README nhóm G05 do Claude viết; templates_done.csv thêm 8 dòng g05_*. Review: tracking/s38_review_sample.json. Đã xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Hợp đồng driver không đồng nhất: rtu_* giữ Req ở mức, các mẫu khác phát xung. Adapter thật phải tạo Done/Error một scan.
  - FX3U-485ADP-MB và cách giữ cờ ADPRW cần kiểm.
  - Watchdog ứng dụng phải tính cùng RESP_TO/RETRIES.
  - meter giả định DINT có dấu.
  - CmdCode/CmdSeq phải được ghi nguyên tử.
  - Chưa stress bão hoà 32767.
- Giới hạn: software_checked, chưa thử driver thật/IDE/PLC/mạng.
- Tiếp theo: GĐ 6.6 Biến tần (nên tái dùng driver trừu tượng G05), hoặc GĐ 8.1 get_template (đã có 41 mẫu), hoặc extract tài liệu Omron CP1E.


## S39 – 2026-12-09 – GĐ 6.6 mẫu biến tần (5 luồng Codex)

- Thiết kế: tái dùng cách G05. Mẫu là tầng ứng dụng quanh adapter VFD trừu tượng: output DrvRun/DrvRev/FreqRef (INT 0,01 Hz)/FaultReset ở mức, input DrvRunning/DrvFault/FreqOut/CommOK (+StatusWord, dòng) cập nhật đầu scan. `vendor_drive.md` viết tay ánh xạ sang Mitsubishi FR (IVCK/IVDR/IVRD/IVWR/IVBWR/IVMC, mã H6F/H70/H74/H7A/HFA/HED), Siemens G120 (USS_Drive_Control S7-1200, USS_CTRL S7-200 SMART), Veichi (VC MODRW), Inovance MD800 (Easy320 GE20-485/CAN).
- 5 luồng Codex (GPT-6 Sol xhigh). A bị ngắt ở câu trả lời cuối ("ChatGPT is waiting for plugin permission") nhưng đã bàn giao đủ; C reconnect + nén ngữ cảnh một lần rồi hoàn tất.
- 8 mẫu trong 30_templates/G06_drive/:
  - A: vfd_run_fwd_rev, vfd_status_monitor.
  - B: vfd_control_word_builder, vfd_status_word_decode.
  - C: vfd_fault_auto_reset, vfd_comm_loss_fallback.
  - D: vfd_preset_speed_select.
  - E: vfd_setpoint_ramp.
- Kết quả Claude chạy lại: validate 8/8; evaluate_templates G06 177 kiểm tra, toàn bộ 49 mẫu 1162; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g06.json); export lại 8/8 giống từng byte; đột biến 42/42 (A 10, B 10, C 9, D 5, E 8). Không lỗi "?" hay BOM.
- Claude đối chiếu nguồn 6/6 khớp: 42ccf0ec3a21 tr.689 IVDR; 59d55abddfe3 tr.349 H6F/H7A; 2858fe1bb0a9 tr.923 USS_Drive_Control; e01b21f7169d tr.580 USS_CTRL; 8d9225e42bea tr.200 MODRW; 40ed6fcc29a3 tr.39 MD800. Ghi chú luồng E trích tr.370 (thực là Grounding) – chỉ ở notes, không vào mẫu.
- Không bịa thanh ghi: địa chỉ/bit/scale Veichi, Inovance, G120 ghi "cần manual biến tần – chưa có trong kho"; trọng số control/status word là ví dụ mô phỏng.
- Gộp: README nhóm G06 do Claude viết; templates_done.csv +8 dòng g06_* (cột codesys đúng); review tracking/s39_review_sample.json; xoá tracking/_parallel. Sửa thêm 4 README G04 và 2 README G06 còn trỏ vào `tracking/_parallel/...` → trỏ file review sNN.
- Điểm cần người duyệt: chính sách AutoRestart (mặc định FALSE); manual đúng model FR (HFA/HED/H7A/H70); manual G120/Veichi/MD800; giới hạn mô phỏng 300 Hz, 100 Hz/s, 10 A; đảo chiều cần chờ dừng thật.
- Thống kê tiến độ (theo số phiên dự kiến GOAL_MAP, tổng ≈49,5): xong ≈34,9 (≈70,5%), còn ≈29,5% (~15 phiên). Chặn: manual Inovance PLC, DL405, extract Omron W480, manual biến tần.
- Giới hạn: software_checked, chưa IDE/PLC/biến tần thật.
- Tiếp theo: GĐ 6.7 Motion (PLCopen MC_*, phát xung), hoặc GĐ 8.1 get_template (đã có 49 mẫu).


## S40 – 2026-12-09 – GĐ 6.7 mẫu motion (5 luồng Codex, 2 vòng)

- Thiết kế: trục trừu tượng kiểu PLCopen. Output AxEnable (mức), Ax*Exec giữ tới Done/Error/Aborted rồi hạ ≥1 scan, AxTargetPos/AxVelocity DINT 0,01 mm. Input AxPowered/AxHomed/AxStandstill/AxBusy/AxDone/AxError/AxAborted/AxActPos/LimitPos/NegOK. `vendor_motion.md` viết tay: PLCopen/SoftMotion (adac5d8d5f77), FX3U/FX5 DSZR/ZRN/PLSV/DRVI/DRVA (42ccf0ec3a21 tr.549–563, 31932c6bc71b 13.1), S7-1200 MC_* PTO (2858fe1bb0a9 tr.531–540), Veichi VC/VC5 (8d9225e42bea tr.240–243, 55c9c3ae219d), Inovance cần manual.
- 8 mẫu trong 30_templates/G07_motion/:
  - A: axis_power_reset, axis_jog_manual.
  - B: axis_home_sequence, axis_move_absolute_handshake.
  - C: axis_soft_limits_guard, axis_stop_halt.
  - D: pulse_axis_scaling.
  - E: two_axis_pick_place.
- Vòng 1: các luồng báo đột biến tự chọn 100%. Claude đo bằng đột biến hệ thống (bỏ từng contact trên coil phát lệnh) chỉ bắt 2/8–6/26; luồng E báo 6/6 nhưng thực ra mọi "caught" là crash FileNotFoundError của harness. Luồng B bị ngắt (còn 1 đột biến lọt, thiếu notes) → chạy bù B2.
- Vòng 2: mỗi luồng diệt đột biến lọt bằng test/invariant hoặc ghi lý do tương đương (rung trên RESET bit cho phép trước rung output). Kết quả cuối: power_reset 3/10, jog 4/8, home 5/10, move_abs 5/10, soft_limits 16/25, stop_halt 8/23, pulse 6/9, pick_place 23/26; MỌI đột biến còn lọt có lý do tương đương (Claude kiểm 2 lý do với rung thật). Luồng B sửa lỗi logic thật: mất LimitPos/NegOK khi đang home không huỷ Active.
- Công cụ mới `tools/mutate_templates.py --group <G>` (đột biến hệ thống, dùng cho các gói sau).
- Kết quả Claude chạy lại: validate 8/8; evaluate G07 246, toàn bộ 57 mẫu 1408; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g07.json); export lại 8/8 giống từng byte; không BOM; sửa 1 tên testcase mất dấu.
- Đối chiếu nguồn 7/7 khớp: 42ccf0ec3a21 tr.556 ZRN, 562 DRVA; 31932c6bc71b tr.1057 DRVA; 2858fe1bb0a9 tr.536 MC_Home/MC_Halt; adac5d8d5f77 tr.31 MC_Stop; 8d9225e42bea tr.243 DRVA; 55c9c3ae219d tr.43 MC_Power. M8029/M8329 chỉ nêu kèm yêu cầu xác minh, không gán chân xung/số xung/mm.
- Gộp: README nhóm G07; templates_done.csv +8 dòng g07_*; review tracking/s40_review_sample.json; xoá tracking/_parallel.
- Điểm cần người duyệt: tham số mô phỏng (watchdog, jog, giới hạn mềm, ZSafe); cờ hoàn tất FX theo CPU; Inovance motion manual; chưa IDE/servo thật.
- Tiếp theo: GĐ 6.8 Hệ thống (alarm, Auto/Manual, recipe, đếm giờ chạy). Nên chạy `tools/mutate_templates.py` cho G05/G06 cũ (chưa đo đột biến hệ thống).


## S41 – 2026-12-09 – GĐ 6.8 mẫu hệ thống (5 luồng Codex, 2 vòng)

- Đầu phiên: status.py chỉ còn cảnh báo đã biết (dòng registry Lessons_In_Industrial_Instrumentation.pdf). Cầu nối Codex ở cổng 17841, model gpt-6-sol xhigh.
- 9 mẫu trong 30_templates/G08_system/:
  - A: alarm_latch_ack, alarm_first_out.
  - B: auto_manual_mode, machine_state_lite.
  - C: recipe_select_load, recipe_edit_validate.
  - D: runtime_hour_meter, start_count_maintenance.
  - E: pump_duty_standby.
- Profile không có retentive: giờ chạy, số lần khởi động và recipe dùng cổng Restore* hoặc initial. vendor_system.md viết tay, dẫn vùng latch/retentive: FX3U D latch, S7-1200 retentive, IEC VAR RETAIN, Veichi Saving Range. Recipe không có mảng nên dựng bằng EQ + MOVE.
- Công cụ: sửa mutate_templates.py (coil một contact gây KeyError 'children'). Thêm cờ `--all`: đột biến coil set/reset, move, math, bỏ cả compare. Chế độ mặc định giữ nguyên, G07 đo lại không đổi.
- Đột biến hệ thống `--all`:
  - Vòng 1 Claude đo 185/287.
  - Vòng 2: C2 xong. A2/D2 bị ngắt nhưng đã diệt phần lớn. Claude tự phân tích B, E và phần còn lại của A.
  - Kết quả cuối: first_out 30/34, latch_ack 29/33, auto_manual 41/73, machine_state 46/50, pump 23/35, recipe_edit 17/18, recipe_select 3/3, hour_meter 8/8, start_count 33/33. Mọi đột biến lọt có lý do tương đương theo số rung, phần lớn là lớp chặn trùng có chủ ý.
- Claude sửa:
  - Thêm ca Abort khi Held (machine_state_lite).
  - Thêm ca bật đồng thời hai Pref khi đang chạy (pump_duty_standby).
  - Sửa 7 tên ca lỗi mã hoá "?" do B2 ghi.
  - Bỏ trỏ `_parallel` ở README recipe.
  - Tự viết dòng templates_done của B (luồng B không để lại notes).
- Kết quả Claude chạy lại: validate 9/9; evaluate G08 339, toàn bộ 66 mẫu 1747; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g08.json); export lại 9/9 giống từng byte; không BOM, không "?".
- Đối chiếu nguồn 13/13 khớp:
  - 42ccf0ec3a21 tr.97 S900–S999, 135 D latch pin, 216 SET/RST, 259 BMOV, 334 ANS.
  - 31932c6bc71b tr.55 OUT, 152 SD62.
  - 2858fe1bb0a9 tr.81 retentive, 197 RS/SR.
  - 63b123cc9026 tr.12 ARRAY/STRUCT, 15 RETAIN.
  - 8d9225e42bea tr.29 Saving Range, 261 ANS.
- Sự cố cầu nối:
  - A/B/D/E vòng 1 và A2/B2/D2 bị ngắt (no activity 600 s / plugin permission).
  - E2 hỏng khi nén ngữ cảnh.
  - B3/E3 bị "Selected model is at capacity".
  - Sản phẩm trên đĩa vẫn dùng được.
- Gộp: README nhóm G08; templates_done.csv +9 dòng g08_*; review tracking/s41_review_sample.json; xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Tham số mô phỏng.
  - Adapter lưu/khôi phục và tuổi thọ ghi EEPROM/flash (chưa có nguồn).
  - PackML chỉ là khái niệm (chuẩn không có trong kho).
  - Cửa sổ khởi động cố định, không trượt.
  - recipe_edit có thêm mã lỗi 6 và 7.
- Thống kê tiến độ (tổng ≈49,5 phiên): xong ≈36,9 (≈74,5%), còn ≈25,5% (~13 phiên).
- Giới hạn: software_checked, chưa IDE/PLC thật.
- Tiếp theo: GĐ 6.9–6.10 dự án mẫu tổng hợp, hoặc GĐ 8.1 get_template (đã có 66 mẫu). Nên chạy `mutate_templates.py --all` cho G05/G06/G07.


## S42 – 2026-12-09 – GĐ 8.1 MCP get_template / validate_code / convert_ladder (5 luồng Codex)

- Đầu phiên: status.py chỉ có cảnh báo đã biết (Lessons_In_Industrial_Instrumentation.pdf 103 MB không có trên đĩa). Thư mục 00_inbox/ và 60_index/ không còn.
- Claude viết đặc tả giao diện chung và `tools/plc_io.py` (nạp IR/template/testcases, giới hạn 512 KB, chặn id lạ).
- 5 luồng Codex gpt-6.2-sol, effort high:
  - A: plc_templates.py (get_template).
  - B: plc_lint.py, 12 luật, 21 fixture.
  - C: plc_validate.py (validate_code).
  - D: plc_convert.py (convert_ladder).
  - E: evaluate_mcp_tools.py.
- Sự cố cầu nối: xhigh không được hỗ trợ. Kill giữa chừng để lại tab giữ chỗ nên bị chặn bởi giới hạn 5 lượt. Người dùng đóng tab, chạy lại cách 30 s thì cả 5 luồng xong.
- Claude sửa:
  - L011 bỏ tự giữ cùng rung và gộp theo biến (565 → 253 info); cập nhật fixture L011.json.
  - Harness so file đĩa sau chuẩn hoá CRLF (repo LF, checkout CRLF).
  - Tích hợp 3 tool vào mcp_server.py (8 tool, v0.2.0; validate_code mặc định lint_level=warning; list_sources có mục templates).
  - Cập nhật Skill plc-programming.
- Kết quả Claude chạy lại:
  - 4 self-test PASS; harness 274/274 (tracking/mcp_tools_eval.json).
  - 10 truy vấn thêm đúng top 1.
  - 8 đột biến làm fail ca test có tên.
  - validate_code 66/66 ok (chậm nhất washing_machine 36 s).
  - Không BOM, không "?".
- Dựng lại 60_index (514 tài liệu, 65.680 đoạn). Eval assisted 100%, literal 86% (baseline 82%).
- Lint trên 72 mẫu: 0 error, 62 warning (L005 40, L012 12, L003 7, L009 3), đều có lý do theo rung trong tracking/s42_review_sample.json.
- Điểm cần người duyệt:
  - axis_home_sequence RejectFault chỉ có RESET.
  - L012 suy cặp theo tên.
  - L009 chưa truy vết bit trung gian.
  - ST viết tay chưa kiểm (GĐ 7.3).
- Xoá tracking/_parallel. Không đổi registry.
- Thống kê tiến độ: xong ≈37,9/49,5 phiên (≈76,5%).
- Tiếp theo: GĐ 6.9–6.10 dự án mẫu tổng hợp, hoặc GĐ 7.1–7.3 (quy tắc, mở rộng eval, parser ST cho validate_code).

## S43 – 2026-12-09 – GĐ 6.9 Dự án mẫu tổng hợp (5 luồng Codex)

- Đầu phiên: tiếp ngay sau S42 (chưa commit theo yêu cầu người dùng).
- 5 luồng Codex gpt-6.2-sol, effort high. Mỗi luồng một project MIT trong 00_raw/21_PROJECTS → `30_templates/G09_projects/<id>/` (IR, 4 file xuất, testcases, README có "Khác bản gốc", vendor_project.md):
  - A: conveyor_jam_auto_manual (316d537c3afb). core_scan_v1, 21 rung, 15 ca.
  - B: tank_level_pump_valve (f68fdb80e0e9). core_scan_v1, 32 rung, 16 ca.
  - C: motor_dol_fault_hmi (aa1f01fc1069). analog_v1, 29 rung.
  - D: pneumatic_pick_place_station (6c11a7ce365e). analog_v1, 116 rung, 81 ca.
  - E: pump_station_pid_vfd (9d6386c3bf57). analog_v1, 44 rung, 19 ca.
- Luồng C và D không đo xong đột biến. Claude tự đo cả 5 mẫu bằng mutate_templates.py --all:
  - 14/14, 38/40, 28/34, 29/30, 154/172.
  - motor_dol lần đầu 26/34: có 2 lỗ hổng test thật (r15 bỏ FaultTemp làm AlarmLamp không sáng; r07 bỏ EStopOK). Claude thêm ca 18.
  - Mọi đột biến lọt còn lại tương đương (lý do trong README mẫu và tracking/s43_review_sample.json).
- Claude chạy lại:
  - evaluate G09 273/273, XSD 5/5, lint 0 error/0 warning.
  - Xuất lại giống nội dung; không BOM, không "?".
  - Đối chiếu 4 trang nguồn khớp.
- Claude sửa tool:
  - plc_templates (71 mẫu, thêm đồng nghĩa băng tải/áp suất/khí nén/gắp đặt/dự án) và evaluate_mcp_tools (71/77). Harness 289/289.
  - Mô tả get_template trong mcp_server.
- Gộp 5 dòng templates_done.csv. Xoá tracking/_parallel. Không đổi registry.
- Điểm cần người duyệt: trạm bơm bỏ P2 DOL/flow/van; motor chọn DOL (nguồn lẫn sao-tam giác); bồn mức thay giám sát chạy khô bằng SupplyLowOK.
- Thống kê tiến độ: xong ≈38,9/49,5 phiên (≈78,6%).
- Tiếp theo: GĐ 6.10 (dự án từ 20_TEXTBOOKS) hoặc GĐ 7.1–7.3.

## S44 – 2026-12-09 – GĐ 6.10 Dự án mẫu từ giáo trình (5 luồng Codex)

- Nguồn 20_TEXTBOOKS chỉ có khái niệm (PLC Handbook 6a68d631c972, Lessons In Industrial Instrumentation 22256a8f4e25), không có chương trình Ladder. Luồng tự thiết kế; phần bổ sung ngoài sách ghi trong README từng mẫu.
- 5 luồng Codex gpt-6.2-sol, effort high, vào `30_templates/G10_textbook_projects/<id>/`:
  - A: motor_starter_permissive_reversing. core_scan_v1, 33 rung, 35 ca.
  - B: ultrasonic_hopper_level_station. analog_v1, 38 rung, 26 ca.
  - C: trash_rack_screen_cleaner. core_scan_v1, 37 rung, 21 ca.
  - D: cascade_temp_flow_control. analog_v1, 56 rung, 25 ca.
  - E: ratio_blending_control. analog_v1, 33 rung, 20 ca.
- Sự cố: luồng C và E lần đầu thoát ngay (C: "chưa thực thi"; E: chỉ ghi kế hoạch). Chạy lại với dòng đầu prompt "HÃY THỰC HIỆN NGAY bằng công cụ, không dừng trước khi xong kiểm tra" thì xong. Luồng C bị "Reconnecting 1/2" một lần nhưng tự phục hồi.
- Prompt S43 bị xoá cùng `tracking/_parallel`; dựng lại COMMON.md từ transcript. Lần sau giữ prompt gốc ngoài `_parallel` hoặc chỉ xoá sau khi chốt.
- Kết quả Claude tự đo:
  - Đột biến 63/70, 30/31, 35/40, 27/28, 25/26 (khớp số luồng báo). Mọi đột biến lọt đều là khoá chéo hoặc permissive đặt lặp, đã bị rung trước chặn trong cùng scan.
  - evaluate G10 244/244, XSD 5/5.
  - Lint: 0 error; thêm 1 warning L003 (Initialized, cold start có chủ ý), tổng 63.
  - Xuất lại giống nội dung; không BOM, không "?".
  - Đối chiếu nguồn: Lessons tr.747, 851, 2540; FX5 tr.1382; analog 0c230f03bb59 tr.98 khớp.
- Claude sửa tool:
  - plc_templates và evaluate_mcp_tools (76 mẫu, 82 kèm conformance), thêm đồng nghĩa tỷ lệ/cascade/lưới chắn rác/siêu âm/đảo chiều; harness 304/304.
  - mcp_server: mô tả get_template 76 mẫu.
- Gộp 5 dòng templates_done.csv. Xoá tracking/_parallel. Không đổi registry.
- Điểm cần người duyệt: ngưỡng/thời gian/mã lỗi là thiết kế thêm; chu kỳ hẹn giờ 30 phút của trash_rack là mô phỏng rút ngắn; ratio_blending dùng on/off có trễ.
- Thống kê tiến độ: xong ≈39,9/49,5 phiên (≈80,6%). GĐ 6 xong trọn vẹn: 76 mẫu chính (G01–G10) và 6 mẫu conformance.
- Tiếp theo: GĐ 7.1–7.3 (quy tắc, mở rộng eval, parser ST cho validate_code) hoặc GĐ 8.2.

## S45 – 2026-12-09 – GĐ 7.1–7.3 (5 luồng Codex)

- Luồng (gpt-6.2-sol, effort high; prompt ở tracking/_prompts_s45/): A `40_rules/` (60 quy tắc, validate_rules.py); B 40 câu eval tra cứu; C 30 đề code có test + `tools/evaluate_code_eval.py`; D `st_parser.py` + `st_interp.py`; E lint L013–L024 + `plc_property.py`. Cả 5 luồng xong, không phải chạy lại.
- Claude tự chạy lại: validate_rules 0 lỗi; st_parser 49/49, st_interp self-test, `--check-templates` 82/82 mẫu, 941 ca; lint 45/45, 0 error, 97 warning (34 mới: L018=32, L023=2, đều là giao diện không dùng/REAL→INT, xem s45_review_sample.json); plc_property 12/12, 82 mẫu 0 lỗi; evaluate_templates 2264 qua; code eval reference 30/30, đột biến bắt 88/103 (85,4%); harness MCP 304/304.
- Gộp eval: `50_eval/eval_v1.json` = v0 (44) + B (40) = 84 câu (60 vi, 30 paraphrase). Nới giới hạn evaluate_eval lên 150 câu. Baseline v1: literal 83%, assisted 99% (v0 giữ ở eval_baseline_v0.json). Sửa filter family sai ở check B37/B39 (không đổi đáp án). Còn B37 (search_manual Input_PER, trang 277 không vào top 10) = lỗi truy xuất thật; nhóm manual assisted 86%.
- MCP: `validate_code` nhận `st_code` + `interface`; cập nhật mô tả và Skill. Đưa 7.2 chưa đủ 100–150: có 84 câu + 30 đề code = 114.
- Dọn: tracking/_parallel đã xoá; báo cáo đề code ghi vào tracking/code_eval_reference.json (đã sửa đường dẫn tạm ra tracking/code_eval_reports, bị .gitignore).
- Cần người duyệt: quy tắc `repo_convention` không có nguồn PDF; đề code là thiết kế thêm; ST chưa hỗ trợ FB tự viết/mảng/RETAIN; chưa kiểm IDE/PLC thật.
- Cảnh báo cũ của status.py: registry mất file Lessons_In_Industrial_Instrumentation.pdf (chưa xử lý).
- Thống kê tiến độ: ≈42,9/49,5 phiên (≈86,7%). Tiếp theo: GĐ 7.4, GĐ 8.2, rồi các mục GĐ 5 còn lại (Inovance, 5.10).

## S45b – 2026-12-09 – GĐ 8.2 (dở dang, Codex lỗi)

- Đo end-to-end bằng 5 luồng Codex đóng vai agent (đầu vào chỉ có câu hỏi, prompt ở tracking/_prompts_s45/e82_*.md; đầu ra ở tracking/_eval82/). Codex lỗi: "model at capacity" làm T1/T2 thoát giữa chừng; C1/C2 chết vì giới hạn 5 tab ChatGPT Web. Theo yêu cầu người dùng, dừng khởi chạy lại và kill các tiến trình còn chạy.
- Kết quả có được: 58/84 câu tra cứu (T3 đủ 28, T1 18, T2 12). Điểm end-to-end trung bình 0,965 (instruction 0,995; address 0,95; cross 0,908; manual 1,0 (5 câu); code 0,938 (4 câu)); có trích doc_id 55/58. Câu điểm thấp: A05, A10, C01, K05. Lưu ý: chấm tự động thô, 26 câu chưa trả lời không tính; **30 đề code chưa có lời giải nào nên chưa chấm** (`evaluate_code_eval.py --answers` chưa chạy). Không có baseline end-to-end 7.0 để so; baseline 7.0 chỉ là truy xuất (literal 82%/assisted 93% → v1 83%/99%).
- Phát hiện từ issues của agent: (1) PowerShell làm mất dấu nháy JSON khi gọi `mcp_server.py call` → thêm `@file.json` và `-` (stdin); (2) `search_manual` mất DB trong sandbox Codex → lỗi sqlite khó hiểu, nay trả `error` + `fallback` rõ ràng; (3) máy không có `rg`. Skill thêm mục 6a–6c. Harness MCP 304/304 sau sửa.
- GĐ 8.2 CHƯA xong: còn chạy 26 câu và 30 đề code (khi Codex ổn định hoặc dùng cách khác), rồi chấm và chỉnh Skill/CLAUDE.md lần nữa.

## S45c – 2026-12-09 – GĐ 8.2 hoàn tất đo end-to-end (Codex chạy lại được)

- Codex chạy lại: C1, C2 (đề code) xong; T1b/T2b (26 câu còn thiếu) xong ở lượt sau. Đủ 84/84 câu + 30/30 đề code.
- Điểm: câu tra cứu TB 0,972 (instruction 0,992; address 0,96; cross 0,943; manual 1,0; code 0,964), cite 81/84; (vi,paraphrase) 0,99. Đề code: Ladder 30/30 (232/232 ca), ST 30/30. Không luồng nào mở 50_eval (kiểm log). Đề code còn dễ → chỉ báo yếu.
- Sửa theo agent: bộ chấm ST (VAR thường = role không xác định, trước đó chấm oan 33%); `validate_code` nhận interface danh sách {name,type,role}; self-test plc_validate 66→76 mẫu (lỗi cũ). Harness MCP 304/304.
- Cần người duyệt: 4 câu điểm thấp (A05, A10, C01, K05) là khác biệt cách trích/cách giải, không nhất thiết sai; chấm tự động chỉ khớp chuỗi.
- Tiếp theo: GĐ 7.4; đề code khó hơn (ngoài biến thể mẫu); GĐ 5 còn lại.

## S46 – 2026-12-09 – GĐ 7.4 (5 luồng Codex)

- Luồng A sổ lỗi, B apply_proposal, C verification_levels, D/E kiểm toán (prompt ở tracking/_prompts_s45/f74_*.md). Cả 5 xong, không phải chạy lại. Claude tự chạy lại: 3 self-test PASS (apply_proposal 20/20), `check` OK, validate_knowledge PASS; `git diff` không đổi dữ liệu 20_structured.
- Kiểm toán D: 80 bản ghi (IEC, PLCopen, FX5, FP0R) → 27 missing_data (6 high: MC_SetOverride, VelocityProfile, CombineAxes, MC_Power, FX5 RST, FP0R INT), 13 chưa xác minh. E: 90 mục → 5 lỗi (4 thiếu, 1 sai: veichi_vc_limit mô tả S1/S2). Tự đối chiếu: 31/32 trích dẫn khớp nguyên văn trang PDF (1 là ghi chú tiếng Việt); xem tay MC_Power p29, FX5 RST p150, LIMIT p225.
- Đã ingest 32 phát hiện vào sổ lỗi (61 lỗi). Chưa dựng đề xuất, chưa sửa tri thức, chưa nâng mức kiểm chứng.
- Cần người duyệt: duyệt/từ chối từng phát hiện (nhất là 6 high); cung cấp bằng chứng IDE/PLC thật nếu muốn target_tested; B37 do Claude tự xử lý (cần DB).
- Dọn: tracking/_parallel đã xoá, kết quả D/E giữ ở tracking/audit_s46/.
- Tiếp theo: xử lý B37, dựng đề xuất cho phát hiện đã xác nhận (chờ người duyệt), đề code khó hơn, GĐ 5 còn lại (Inovance, 5.10).
- B37 (KI-0014) xử lý sau đó: `Input_PER` có trên 49 trang PID manual, trang 277 chỉ nhắc 1 lần nên truy vấn một định danh không thể xếp 277 vào top 10 (đổi tokenizer FTS5 cũng không giúp; tra web: tokenchars chỉ giữ `_` trong token). Check chỉ là viết sai so với câu hỏi; đổi query thành "ErrorBits 0002 Input_PER" → trang 277 hạng 2, literal 83%→84%. Không đổi công cụ/tri thức. Issue vẫn OPEN vì set-status không cho OPEN→VERIFIED; cần người đóng.
- S46 (tiếp): KI-0014 đóng WONTFIX (check B37 viết sai, không phải lỗi tool/tri thức). Chia đôi Lessons (Codex): `00_raw/20_TEXTBOOKS/_split_lessons/` part1of2 (1655 trang, 47,9 MB) + part2of2 (1656 trang, 53,9 MB), `tools/split_pdf.py split|join|verify` (Claude chạy lại: 3311 trang, 66/66 trang văn bản, 4/4 render khớp); file gốc giữ nguyên, vẫn bị .gitignore; trích dẫn vẫn dùng doc_id 22256a8f4e25 + số trang file gốc; status.py bỏ qua thư mục `_split_*`. 32 đề xuất sửa `tracking/proposals/KI-0030…KI-0061.json` (Codex P1–P3): Claude chạy lại validate+plan 32/32 PASS, 20_structured không đổi. CHƯA apply: chờ người ghi approvals.csv. Tra web chỉ xác nhận một phần (MC_SetOverride dải khác nhau theo hãng; RST/MC_Power không tìm thấy), nội dung dựa trang PDF nguồn.
- S46 (duyệt + áp dụng): người dùng duyệt cả 32 đề xuất (approvals.csv, approver tuanhoang224q). `apply_proposal.py apply` 32/32 PASS (9 nhóm: dl405, iec1996, fx5, cp1e, fp0r, plcopen part1/part4, s7_1200, veichi_vc); validate_knowledge 9 nhóm PASS; không có "?" hỏng. build_aliases (1233/1373), eval_v1 literal 84,5%/assisted 100%, harness MCP 304/304 → 32 issue VERIFIED (mức kiểm chứng vẫn source_checked; chưa kiểm PLC thật). Hoàn tác được bằng `apply_proposal.py revert <change_id>` (tracking/knowledge_changes.csv). Sổ lỗi: 61 lỗi, 36 VERIFIED, 1 WONTFIX, 24 OPEN (chủ yếu retrieval literal/paraphrase và ghi chú agent).

## S47 – 2026-12-10 – Ablation chỉ dẫn agent + rút CLAUDE.md

- Sửa 16 SOURCE_PAGE_MISSING (README/vendor md G04–G10), CI quick 23/23 lúc đó. GĐ 5.6 Inovance bỏ qua theo người dùng. Thêm skill `library-autopilot`.
- Ablation 18 lượt Codex (5 lượt đầu hỏng cầu nối, chạy lại): 17 hợp lệ, 025ed6e9 thiếu dữ liệu. Sửa `grade_ablation.py` (chỉ xét lệnh trong khối exec; self-test PASS). Judge riêng 2 subagent Claude chấm mù: median T1 A97/B95/C94, T2 A90/B89/C93, 0 lỗi nghiêm trọng → không đủ chứng cứ giữ bản đầy đủ. Chi tiết: tracking/optimization/ablation_scorecard.md.
- Rút CLAUDE.md 36,9 KB → 3,0 KB (chuyển, không xoá). Chưa commit. Tiếp theo: chạy lại 025ed6e9 nếu cầu nối ổn, đề khó hơn, chuyển 14 khối enforceable thành lint, `python tools/ingest.py --session S47` để dọn cảnh báo Lessons.


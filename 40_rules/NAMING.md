# Chuẩn đặt tên

Mức kiểm chứng của bộ quy tắc: tối đa **software_checked**. Xem [README](README.md) để biết mức ưu tiên và phạm vi.

## N-01 — Identifier hợp lệ

- **Mức:** MUST
- **Quy tắc:** Dùng chữ ASCII, chữ số và underscore; bắt đầu bằng chữ hoặc underscore, không phân biệt hoa thường khi kiểm trùng; tránh từ khóa target.
- **Lý do:** IEC quy định identifier và tính không phân biệt hoa thường.
- **Nguồn:** 63b123cc9026, trang PDF 6
- **Kiểm:** manual — Đối chiếu khai báo và từ khóa hãng

## N-02 — Tên theo vai trò

- **Mức:** SHOULD
- **Quy tắc:** Dùng PascalCase mô tả chức năng; input như StartPB, StopOK, output như RunLamp, internal như MasterEnable. Không bắt buộc tiền tố I_/Q_ vì role và bindings phân biệt I/O.
- **Lý do:** Giữ tương thích cách đặt tên đã dùng.
- **Nguồn:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Kiểm:** manual — Tên và role phù hợp

## N-03 — Hậu tố trạng thái

- **Mức:** MUST
- **Quy tắc:** OK nghĩa là điều kiện khỏe/hợp lệ TRUE; Fault/Alarm nghĩa là lỗi TRUE. Req/Cmd là yêu cầu/lệnh, không phải phản hồi; nêu rõ mức hoặc xung.
- **Lý do:** Ngăn đảo cực tính và nhầm lệnh với phản hồi.
- **Nguồn:** repo_convention — [G05_comm/slave_command_handshake](../30_templates/G05_comm/slave_command_handshake/README.md)
- **Kiểm:** manual — Bảng I/O và hợp đồng handshake

## N-04 — Timer và counter có tên nghiệp vụ

- **Mức:** SHOULD
- **Quy tắc:** Tên instance theo chức năng: FillTimer, Watchdog, Count, Attempts; ưu tiên tên rõ hơn T0/C0 trong logic symbolic.
- **Lý do:** Instance có trạng thái riêng và dễ truy vết.
- **Nguồn:** repo_convention — [G02_timer_counter/jam_watchdog](../30_templates/G02_timer_counter/jam_watchdog/README.md)
- **Kiểm:** manual — Tên instance và chức năng

## N-05 — Tên bộ nhớ cạnh thống nhất

- **Mức:** SHOULD
- **Quy tắc:** Chọn một kiểu PrevStart hoặc StartPrev trong dự án; xung StartPulse/StartEdge; không dùng hai kiểu lẫn lộn cho cùng tín hiệu.
- **Lý do:** Dễ phân biệt trạng thái trước và xung hiện tại.
- **Nguồn:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Kiểm:** manual — Rà soát tên cặp edge

## N-06 — Tên POU duy nhất

- **Mức:** MUST
- **Quy tắc:** Đặt tên program/function/FB theo trách nhiệm, khai báo kiểu và instance rõ; với IR giữ id mẫu snake_case, tên symbol theo quy ước trên.
- **Lý do:** POU có phần khai báo và kiểu riêng.
- **Nguồn:** 63b123cc9026, trang PDF 16
- **Kiểm:** manual — Kiểm tên POU và instance

## N-07 — Ánh xạ symbol và địa chỉ

- **Mức:** MUST
- **Quy tắc:** Tách tên logic khỏi địa chỉ vật lý, lập bảng symbol, role, kiểu, địa chỉ, cực tính, đơn vị; kiểm trùng và word chiếm dụng.
- **Lý do:** IEC hỗ trợ biến symbolic và biểu diễn trực tiếp.
- **Nguồn:** 63b123cc9026, trang PDF 14
- **Kiểm:** manual — Bảng I/O và cấu hình module

## N-08 — Địa chỉ đúng target

- **Mức:** MUST
- **Quy tắc:** FX3U/FX5 dùng quy tắc device theo CPU; S7-1200 dùng I/Q/M/DB theo byte.bit hoặc tag; CODESYS gắn thiết bị qua cấu hình. Không suy ra địa chỉ thật từ mẫu.
- **Lý do:** Mỗi target có cách gắn I/O và vùng lưu khác nhau.
- **Nguồn:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Kiểm:** manual — Đối chiếu vendor_project.md và map_address

## Thống kê thực tế

Đếm các khai báo biến trong 82 file `program.ladder.json` (31 core, 51 analog, gồm cả 6 mẫu conformance). Mỗi lần khai báo trong một chương trình tính một lần. 2.300 khai báo: 2.296 bắt đầu bằng chữ hoa, 4 trường hợp còn lại. 170 TON và 11 CTU. Không đồng nhất kiểu prefix: quy ước mới chỉ khuyến nghị, không đổi tên mẫu cũ.

| Role | Số khai báo | Tên thường gặp (số lần) | OK | Fault | Req | Cmd |
|---|---:|---|---:|---:|---:|---:|
| input | 694 | StopOK 49, Enable 37, StartPB 21, ResetPB 20 | 132 | 13 | 18 | 10 |
| output | 521 | Alarm 22, RunLamp 7, AlarmLamp 7, DrvRun 7 | 2 | 25 | 8 | 9 |
| internal | 904 | StartPulse 16, PrevReset 15, StartPrev 14 | 20 | 14 | 5 | 7 |
| instance | 181 | Watchdog 5, DrainTimer 4, TickTimer 3 | 0 | 0 | 0 | 0 |

### Bảng ánh xạ minh họa

Nguồn repo_convention: [motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md), [vendor_project](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/vendor_project.md). Cột FX3U lấy từ bindings mẫu motor_start_stop; các cột khác là đề xuất minh họa cần xác nhận hardware, thiết kế thêm, không có nguồn cho địa chỉ cụ thể. FX3U X/Y bát phân, FX5 xác minh model; S7 byte.bit; CODESYS địa chỉ phụ thuộc thiết bị, dùng I/O mapping.

| Symbol | Role / kiểu | FX3U | FX5 (ví dụ) | S7-1200 (ví dụ) | CODESYS |
|---|---|---|---|---|---|
| StartPB | input BOOL NO | X000 | X0 | %I0.0 | StartPB → channel input |
| StopOK | input BOOL NC healthy | X001 | X1 | %I0.1 | StopOK → channel input |
| OverloadOK | input BOOL healthy | X002 | X2 | %I0.2 | OverloadOK → channel input |
| KM | output BOOL | Y000 | Y0 | %Q0.0 | KM → channel output |
| RunLamp | output BOOL | Y001 | Y1 | %Q0.1 | RunLamp → channel output |
| TripLamp | output BOOL | Y002 | Y2 | %Q0.2 | TripLamp → channel output |
| MasterEnable | internal BOOL | M0 (ví dụ) | M0 (ví dụ) | %M0.0 (ví dụ) | biến BOOL nội bộ |
| FillTimer | instance TON | T0 (ví dụ) | T0 (ví dụ) | IEC TON instance DB | TON instance |

Kiểm tra vùng system/clock memory, latch, time base timer, radix và word chiếm dụng. Veichi VC1/VC1S X/Y bát phân theo 8d9225e42bea, PDF 27; tra bảng vùng nhớ riêng cho target. Không ánh xạ HMI vào input vật lý.

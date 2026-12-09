# G07_motion – Mẫu điều khiển chuyển động (GĐ 6.7, S40)

8 mẫu điều khiển trục servo/stepper dùng cho sa bàn và học tập, profile Ladder-IR `analog_v1` (schema 1.1). Mức kiểm chứng: **software_checked**. Nghĩa là đã kiểm bằng mô hình ST + FX3U IL và bằng XSD PLCopen TC6 2.01. Chưa import hay build trong GX Works/TIA/CODESYS, chưa chạy trên PLC, servo hay stepper thật.

## Kiến trúc: trục trừu tượng kiểu PLCopen

Ladder-IR không có lệnh motion. Mỗi mẫu là **tầng ứng dụng** nói chuyện với một adapter trục:

- **Output gửi tới adapter:**
  - `AxEnable` (mức, tương đương MC_Power.Enable)
  - `AxResetExec`, `AxHomeExec`, `AxMoveAbsExec`, `AxVelExec`, `AxStopExec`, `AxHaltExec`
  - `AxJogFwd`/`AxJogRev` (mức)
  - `AxTargetPos`/`AxVelocity` (DINT, đơn vị 0,01 mm và 0,01 mm/s)
- **Input nhận từ adapter, cập nhật đầu scan:**
  - `AxPowered`, `AxHomed`, `AxStandstill`
  - `AxBusy`, `AxDone`, `AxError`, `AxErrorId`, `AxAborted`
  - `AxActPos`
  - `LimitPosOK`/`LimitNegOK` (TRUE khi không chạm hành trình)

**Hợp đồng handshake** (PLCopen Part 1, adac5d8d5f77 tr.19–25): ứng dụng giữ lệnh `*Exec` ở TRUE cho tới khi thấy Done, Error hoặc Aborted, sau đó hạ lệnh xuống ít nhất 1 scan rồi mới phát lệnh kế tiếp. Mỗi lệnh có watchdog. Hết giờ watchdog thì Alarm tự giữ.

`vendor_motion.md` trong từng mẫu được **viết tay**, ánh xạ adapter sang:

| Hãng | Lệnh/khối | Nguồn |
|---|---|---|
| PLCopen / CODESYS SoftMotion | MC_Power, MC_Reset, MC_Home, MC_Stop, MC_Halt, MC_MoveAbsolute/Relative/Velocity | adac5d8d5f77 tr.29–45, 80; `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md` (SM3_Basic 4.17) |
| Mitsubishi FX3U/FX5 | DSZR, ZRN, PLSV, DRVI, DRVA (lệnh xung giữ ở mức, cờ hoàn tất) | 42ccf0ec3a21 tr.549–563; 31932c6bc71b mục 13.1 tr.~1017–1064 |
| Siemens S7-1200 | MC_* trên technology object PTO | 2858fe1bb0a9 tr.531–540 |
| Veichi | VC basic ZRN/PLSV/DRVI/DRVA; VC5 EtherCAT MC_* | 8d9225e42bea tr.240–243; 55c9c3ae219d tr.43–64, 106–108 |
| Inovance | — | **cần manual motion/servo – chưa có trong kho** |

Các mẫu không tự gán cờ M8029/M8329, chân xung Y hay số xung/mm. Những giá trị này phải được xác minh theo đúng CPU và trang manual khi viết adapter thật.

## Danh sách mẫu

| Mẫu | Chức năng | Bất biến chính |
|---|---|---|
| [axis_power_reset](axis_power_reset/README.md) | Bật công suất và reset lỗi theo handshake, có timeout, đếm số lần thất bại | Stop/lỗi thì hạ công suất; chỉ reset khi đứng yên; không tự bật lại |
| [axis_jog_manual](axis_jog_manual/README.md) | Jog thuận/nghịch giữ nút, khóa chéo, kẹp tốc độ | Không chạy hai chiều cùng lúc; chặn hành trình và giới hạn mềm |
| [axis_home_sequence](axis_home_sequence/README.md) | Tìm gốc, chốt Homed, watchdog | Không home khi lỗi/Stop; mất hành trình thì hủy home |
| [axis_move_absolute_handshake](axis_move_absolute_handshake/README.md) | Chọn 1 trong 4 vị trí tuyệt đối | Phải đã homed; tọa độ nằm trong giới hạn mềm; chiều đi hợp lệ |
| [axis_soft_limits_guard](axis_soft_limits_guard/README.md) | Giới hạn mềm, khóa mục tiêu ngoài dải, jog chậm trước khi home | Vượt giới hạn mềm khi Busy ⇒ Stop + Alarm |
| [axis_stop_halt](axis_stop_halt/README.md) | Phân biệt Halt và Stop, Start mới, watchdog dừng | Stop ưu tiên hơn Halt/Move; Stop timeout ⇒ Alarm và hạ Enable |
| [pulse_axis_scaling](pulse_axis_scaling/README.md) | Quy đổi 0,01 mm ↔ xung, mm/s → Hz, đích tuyệt đối kiểu DRVA | Chống tràn DINT; ConfigFault chặn phát xung |
| [two_axis_pick_place](two_axis_pick_place/README.md) | Tay gắp X/Z 10 bước, timeout từng bước | X chỉ chạy khi Z ở vùng an toàn và đứng yên; không chạy hai MoveAbs cùng lúc; không tự chạy lại |

## Quy ước chung

- Stop ưu tiên mọi lệnh. Lỗi, StopOK FALSE hoặc Enable FALSE thì hạ mọi lệnh chuyển động. Chưa homed thì không cho di chuyển tuyệt đối. Không chạy theo chiều đang chạm hành trình. Sau lỗi không tự chạy lại.
- E-Stop, STO và công tắc hành trình cứng là phần cứng độc lập, nằm ngoài phạm vi các mẫu.
- Tốc độ, giới hạn, watchdog và vùng an toàn Z là tham số mô phỏng, phải hiệu chỉnh theo cơ cấu thật.
- Chỉ sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`.

## Kiểm tra

```
python tools/evaluate_templates.py --group G07_motion
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G07_motion -Expected 8 -ReportPath tracking\template_xml_validation_g07.json
```

Ngoài các đột biến do từng luồng tự chọn, nhóm này còn qua **đột biến hệ thống**: bỏ lần lượt từng tiếp điểm liên động trên mọi coil phát lệnh. Mỗi đột biến lọt đều được diệt bằng test hoặc có lý do tương đương ghi trong `tracking/s40_review_sample.json`.

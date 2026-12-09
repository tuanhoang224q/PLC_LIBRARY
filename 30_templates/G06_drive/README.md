# G06_drive – Mẫu biến tần (GĐ 6.6, S39)

8 mẫu điều khiển biến tần (VFD) cho sa bàn/học tập, profile Ladder-IR `analog_v1` (schema 1.1). Mức kiểm chứng: **software_checked** (mô hình ST + FX3U IL, XSD PLCopen TC6 2.01). Chưa import/build trong GX Works/TIA/CODESYS, chưa chạy trên PLC hay biến tần thật.

## Kiến trúc: driver biến tần trừu tượng

Ladder-IR không có lệnh truyền thông/biến tần. Mỗi mẫu là **tầng ứng dụng**. Tầng này làm việc với một adapter trừu tượng:

- **Output tới adapter:** `DrvRun`, `DrvRev`, `FreqRef` (INT, 0,01 Hz) và `FaultReset`.
- **Input từ adapter, cập nhật đầu scan:** `DrvRunning`, `DrvFault`, `FreqOut`, `CommOK`; tùy mẫu thêm `StatusWord`/dòng điện.

`vendor_drive.md` trong từng mẫu được **viết tay** (không do exporter sinh). File này ánh xạ adapter sang lệnh từng hãng, có doc_id + trang:

| Hãng | Lệnh/khối | Nguồn |
|---|---|---|
| Mitsubishi FR (FX3U/FX5) | IVCK/IVDR/IVRD/IVWR/IVBWR/IVMC; mã H6F, H70, H74, H7A, HFA, HED | 42ccf0ec3a21 tr.687–697; 31932c6bc71b tr.1101, 1103; 59d55abddfe3 tr.343–353 |
| Siemens G120 | S7-1200 `USS_Drive_Control` (RUN, OFF2, OFF3, F_ACK, DIR, SPEED_SP %, STATUS1); S7-200 SMART `USS_CTRL` | 2858fe1bb0a9 tr.922–929; e01b21f7169d tr.580–581 |
| Veichi | PLC VC `MODRW` (Modbus) | 8d9225e42bea tr.199–201, 377 |
| Inovance MD800 | Easy320 qua GE20-485/CAN | 40ed6fcc29a3 tr.39 |

**Chưa có trong kho:** manual biến tần Veichi, Inovance, G120 và manual từng model FR. Vì vậy địa chỉ thanh ghi, vị trí bit control/status word và hệ số scale của các hãng này đều ghi **"cần manual biến tần – chưa có trong kho"**. Các trọng số bit trong `vfd_control_word_builder`/`vfd_status_word_decode` chỉ là **ví dụ mô phỏng**, không phải bit PROFIdrive/FR thật.

## Danh sách mẫu

| Mẫu | Chức năng | Bất biến chính |
|---|---|---|
| [vfd_run_fwd_rev](vfd_run_fwd_rev/README.md) | Thuận/nghịch có chờ dừng, kẹp tần số | Không chạy khi lỗi/mất link; không chạy hai chiều |
| [vfd_status_monitor](vfd_status_monitor/README.md) | Giám sát tốc độ/dòng, cảnh báo có trễ (H6F/H70/H74/H7A) | AtSpeed cần 1 s; stall 5 s; cảnh báo chốt chờ Ack |
| [vfd_control_word_builder](vfd_control_word_builder/README.md) | Dựng control word sáu trọng số, Ack xung, khóa đảo chiều | Stop/fault/mất link ⇒ không Run; không tự restart |
| [vfd_status_word_decode](vfd_status_word_decode/README.md) | Signed INT → DINT 0..65535, tách 16 bit bằng DIV/SUB | CommOK FALSE ⇒ mọi bit status FALSE |
| [vfd_fault_auto_reset](vfd_fault_auto_reset/README.md) | Tối đa 3 reset/60 s, chờ 5 s, lockout, AutoRestart tùy chọn (mặc định FALSE) | Fault/Lockout ⇒ DrvRun FALSE; reset chỉ khi dừng |
| [vfd_comm_loss_fallback](vfd_comm_loss_fallback/README.md) | Mất liên lạc dừng ngay, alarm trễ 1 s | CommOK FALSE ⇒ DrvRun FALSE; phục hồi cần Start mới |
| [vfd_preset_speed_select](vfd_preset_speed_select/README.md) | 4 preset REAL theo Sel 1..4, kẹp FreqMin/FreqMax | 0 ≤ FreqRef ≤ 30000; Sel sai giữ preset cũ |
| [vfd_setpoint_ramp](vfd_setpoint_ramp/README.md) | Dốc Hz/s trong PLC, dừng mềm chốt, trip coast | DrvRun ⇒ Healthy; FreqRef ∈ [0,30000] |

## Quy ước chung

- `DrvRun`/`FreqRef` giữ mức mỗi scan. `FaultReset` chỉ xuất khi không yêu cầu chạy, và adapter đổi nó thành xung nếu giao thức cần. Adapter tự quản lý giao dịch, timeout và độ tươi của dữ liệu.
- Dừng có ưu tiên. Sau khi lỗi hoặc mất liên lạc **không tự chạy lại**: phải nhấn Start mới. Ngoại lệ duy nhất là `AutoRestart` của `vfd_fault_auto_reset`, chỉ bật khi người dùng tự chấp nhận rủi ro.
- E-Stop/STO là mạch phần cứng độc lập, nằm ngoài phạm vi các mẫu này.
- Các giới hạn (300 Hz, 100 Hz/s, 10 A, các timer) là giả định mô phỏng. Phải hiệu chỉnh theo motor/tải/drive.
- Chỉ sửa `program.ladder.json` rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`. Không sửa tay các file sinh ra.

## Kiểm tra

```
python tools/evaluate_templates.py --group G06_drive
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G06_drive -Expected 8 -ReportPath tracking\template_xml_validation_g06.json
```

Review gộp: `tracking/s39_review_sample.json`.

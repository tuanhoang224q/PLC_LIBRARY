# Alarm tự giữ, Ack, Reset và Silence

## Chức năng

Bốn nguồn Src1–Src4 lọc độc lập bằng Filter1–Filter4 (TON 300 ms) rồi chốt Alarm1–Alarm4. Mỗi nguồn mới tạo New1–New4 và Unacked1–Unacked4. Ack cạnh lên xác nhận tất cả, nhưng nguồn vừa xuất hiện cùng scan vẫn chưa Ack. Reset cạnh lên chỉ xoá từng alarm khi đã Ack, đầu vào đã thấp và TON.Q đã hết.

AlarmLamp nháy với hai TON BlinkOn/BlinkOff 500 ms khi có alarm chưa Ack, sáng tĩnh khi chỉ còn alarm đã Ack và tắt khi không có alarm. Horn bật với alarm chưa Ack, Silence tắt còi; bất cứ alarm mới nào lại bật còi. Alarm1 và Alarm2 là trip, làm TripOK FALSE và cắt MachineRun. Chỉ cạnh StartBtn mới sau reset mới cho chạy lại; StopOK FALSE ưu tiên dừng.

Nguồn nhiễu dưới 300 ms không được chốt. Mỗi nửa chu kỳ nháy khoảng 500 ms theo mô hình tick 100 ms; pha đầu tiên tắt. Không có timeout khác.

## Bảng I/O và địa chỉ FX3U

| Vai trò | Biến | Địa chỉ | Ý nghĩa |
|---|---|---|---|
| Input | Src1–Src4 | X000–X003 | Nguồn alarm, 1 và 2 là trip |
| Input | Ack, Reset, Silence, StartBtn | X004–X007 | Nút cạnh lên |
| Input | StopOK | X010 | TRUE khi khoẻ |
| Output | Alarm1–Alarm4 | Y000–Y003 | Alarm chốt từng kênh |
| Output | AlarmLamp, Horn, TripOK, MachineRun | Y004–Y007 | Đèn, còi, trip và chạy |
| Internal | New1–New4, Unacked1–Unacked4, PrevAlarm1–PrevAlarm4 | M0–M11 | Cạnh alarm và xác nhận |
| Internal | AckPulse–StartPulse, PrevAck–PrevStart | M12–M19 | Cạnh nút và nhớ scan |
| Internal | AnyAlarm, AnyUnacked, NewAlarm, HornMuted, BlinkPhase | M20–M24 | Tổng hợp và pha nháy |
| TON | Filter1–Filter4, BlinkOn, BlinkOff | T0–T5 | Lọc 300 ms, nháy 500 ms |

## Giả định và bất biến an toàn

Mẫu học tập/sa bàn, scan_ms 100 ms, đọc đầu vào mỗi scan. Các bit và timer không retentive theo cold_nonretentive. StopOK TRUE khi khoẻ. Mạch E-Stop và bảo vệ an toàn độc lập nằm ngoài phạm vi. MachineRun chỉ được TRUE khi StopOK và TripOK TRUE, không tự chạy lại sau trip. Nút cạnh lên được giả định đã xử lý dội tại phần cứng/HMI.

## Hạn chế và mức kiểm chứng

software_checked. Đã kiểm schema Ladder-IR, xuất ST, FX3U IL, PLCopen XML, mô tả Siemens LAD, mô hình scan và mutation. Chưa biên dịch trong IDE, chạy PLC thật hoặc xác nhận thiết bị đấu nối. Địa chỉ chỉ phục vụ sa bàn.

## Lệnh kiểm tra

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/alarm_latch_ack/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/alarm_latch_ack/program.ladder.json --out 30_templates/G08_system/alarm_latch_ack
python tools/evaluate_templates.py --group G08_system --only alarm_latch_ack --no-report
python tools/mutate_templates.py --group G08_system --only alarm_latch_ack --targets "^(Alarm[1-4]|AlarmLamp|Horn|TripOK|MachineRun|AnyAlarm|AnyUnacked|NewAlarm|New[1-4]|AckPulse|ResetPulse|SilencePulse|StartPulse|BlinkPhase)$"
```

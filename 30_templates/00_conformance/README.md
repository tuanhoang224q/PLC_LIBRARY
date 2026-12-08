# Ba ví dụ đối chiếu Giai đoạn 4

Đây là ví dụ kiểm tra hợp đồng biểu diễn, chưa phải bộ template sản xuất GĐ 6.

| Thư mục | Chức năng | Ánh xạ FX3U |
|---|---|---|
| start_stop | Tự giữ có StopOK và Fault ưu tiên | Start X000, StopOK X001, Fault X002, Run Y000 |
| on_delay | Trễ bật 2 giây; mất Enable reset ngay | Enable X000, Delay T0, Done Y000 |
| count_three | Đếm ba cạnh lên; reset ưu tiên | Pulse X000, Reset X001, Count C0, Reached Y000 |

Mỗi ví dụ có `program.ladder.json`, `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md`. Các ví dụ độc lập, không ghép nguyên địa chỉ với nhau.

Từ thư mục gốc PLC_LIBRARY:

```powershell
python tools/ladder_ir.py validate 30_templates/00_conformance/start_stop/program.ladder.json
python tools/ladder_ir.py export 30_templates/00_conformance/start_stop/program.ladder.json --out 30_templates/00_conformance/start_stop
python tools/evaluate_ladder.py
powershell -File tools/evaluate_ladder_xml.ps1
```

Trước khi thử trong IDE, đọc giả định `assumptions` ở JSON và tài liệu `20_structured/schemas/CONVERSION_RULES.md`. Status checklist là software_checked, không phải target_tested.

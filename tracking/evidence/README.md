# Bằng chứng kiểm chứng PLC

Thang kiểm chứng: `source_checked` → `software_checked` → `target_tested`.
Mức `target_tested` áp dụng cho mục và đích được ghi trong bằng chứng, không
khẳng định mọi CPU, firmware hoặc IDE khác đã được thử.

## Người dùng tạo bằng chứng

1. Chọn lệnh theo `id` của JSON hoặc đường dẫn `json_path` trong
   `tracking/instructions_done.csv`. Với mẫu, dùng `template_id` trong
   `tracking/templates_done.csv` hoặc đường dẫn JSON Ladder IR.
2. Ghi đúng hãng, dòng thiết bị, phiên bản IDE/firmware thực tế. Ví dụ:
   - CODESYS: tạo project đúng target, import PLCopen XML, kiểm tra danh sách
     đối tượng được import và lưu kết quả import (`ide_import`). Nếu build,
     ghi kết quả compile riêng (`ide_compile`).
   - GX Works3: tạo project đúng CPU, đưa chương trình ST vào project, kiểm
     tra khai báo biến, biên dịch và lưu báo cáo lỗi/cảnh báo.
   - PLC thật: dùng bộ thử an toàn do người có chuyên môn kiểm soát, ghi model,
     firmware, điều kiện thử, kết quả từng ca và log/ảnh (`plc_run`).
   - Mô phỏng: lưu tên công cụ và kết quả (`simulator_run`). Chỉ mô phỏng
     không đủ nâng mức; cần bằng chứng import/compile IDE hoặc chạy PLC thật.
3. Tạo thư mục `tracking/evidence/<evidence_id>/`. Chép log, ảnh, hoặc
   project đã thử vào thư mục. Đường dẫn artifact là tương đối với thư mục
   này. Tính SHA-256, ví dụ PowerShell:

   ```powershell
   Get-FileHash -Algorithm SHA256 tracking/evidence/EV-0001/compile.log
   ```

4. Tạo `evidence.json` theo schema
   `20_structured/schemas/evidence.schema.json`. Tham khảo
   [mẫu JSON giả](_example/evidence.json). Ghi người thử thật, ngày ISO
   YYYY-MM-DD, các bước thực hiện, kết quả pass/fail, artifact và hash thật.
   Mẫu `_example` có `example=true`, bị loại khỏi kiểm chứng.
5. Người dùng xem lại bằng chứng rồi tự chạy các lệnh bên dưới. Công cụ kiểm
   tra cấu trúc, liên kết và hash; người thử chịu trách nhiệm xác nhận nội dung
   log/ảnh đúng với chương trình đã thử. Agent không tự tạo bằng chứng thật,
   không tự duyệt hoặc nâng mức.

## CLI

```powershell
python tools/verification_levels.py evidence-validate EV-0001
python tools/verification_levels.py promote EV-0001 --dry-run
python tools/verification_levels.py promote EV-0001
python tools/verification_levels.py check
python tools/verification_levels.py report
python tools/verification_levels.py demote EV-0001 --reason "Bằng chứng bị thu hồi"
```

- `evidence-validate` kiểm tra schema, người thử, chủ thể, artifact và hash,
  kể cả bằng chứng fail hoặc mô phỏng. Chỉ `promote` xét điều kiện nâng mức.
- `promote` từ chối bằng chứng fail, mô phỏng đơn thuần, mẫu giả, tên AI,
  artifact thiếu/sai hash, bằng chứng bị thu hồi. Lưu `evidence=<id>` và
  `previous_verified=<mức cũ>` vào cột note. Chỉ dùng một bằng chứng đang
  hiệu lực trên một bản ghi; chạy lại cùng ID không đổi thêm.
- `demote` nhận ID bằng chứng, khôi phục mức trước khi nâng và tạo
  `revocation.json` kèm lý do. Bằng chứng bị thu hồi không được dùng lại.
- `check` kiểm tra toàn bộ checklist, nguồn trong registry và marker trang
  văn bản trích xuất, JSON và testcase. Ba mẫu conformance sử dụng
  `tools/evaluate_ladder.py` theo checklist hiện hành.
- `report` ghi `tracking/verification_report.json`. Totals đếm bản ghi
  duy nhất. Phân bố vendor/family cho mẫu theo ba profile xuất chính
  (FX3U, S7-1200, CODESYS Standard), nên một mẫu có thể xuất hiện nhiều lần.
  Mục `target_tests` chỉ đếm đích cụ thể trong bằng chứng; mức cũ vẫn thể
  hiện ở phân bố profile. Tài liệu hướng dẫn hãng khác không được tính là
  profile đã kiểm thử.
- `--self-test` sử dụng dữ liệu giả trong thư mục tạm.

Không chỉnh sửa thủ công cột verified. Khi nội dung chương trình đã thử
thay đổi, người dùng cần đánh giá lại bằng chứng và thu hồi nếu không còn
áp dụng. Kiểm chứng đích không thay thế vòng duyệt proposal và chạy lại eval
của GĐ 7.4.

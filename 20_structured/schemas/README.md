# Schema dữ liệu PLC — phiên bản 1.0

JSON Schema Draft 2020-12. Mỗi schema tự chứa, không tải $ref từ mạng. Kiểm tra bằng `tools/ladder_ir.py validate <file> --schema <schema>`; cần package Python `jsonschema` (đã có trên máy).

| Schema | Mục đích |
|---|---|
| ladder_ir | Chương trình rung có biểu thức nối tiếp/song song, tiếp điểm NO/NC, coil normal/set/reset, hộp TON/CTU |
| instruction | Lệnh, toán hạng, kiểu, ngữ nghĩa theo scan/cạnh, reset, giới hạn |
| memory_map | Vùng nhớ, radix địa chỉ, giới hạn số, độ rộng, quyền truy cập, lưu giữ |
| error_code | Mã lỗi giữ dưới dạng chuỗi, nguyên nhân, tác động và trình tự phục hồi |
| module | Mã module, CPU tương thích, kênh tín hiệu, giao tiếp, tham số và giới hạn điện |

Các bản ghi tri thức bắt buộc có `sources` (doc_id + khoảng trang vật lý 1-based), vendor/family và verification. Không đoán giá trị chưa được tài liệu xác nhận: dùng `unknown`/null ở trường hỗ trợ và ghi hạn chế; nếu chưa đủ trường bắt buộc thì giữ ở bản nháp ngoài tập tri thức đã kiểm tra. `source_checked` không đồng nghĩa với `target_tested`.

Kiểm tra ngữ nghĩa bổ sung: trang cuối >= trang đầu và không vượt registry; doc_id phải có thật; vùng start <= end; range_min <= range_max; id không trùng trong tập. Địa chỉ X/Y FX dùng radix 8; trường start/end là số nguyên sau khi giải mã radix, không phải chuỗi số in trên thiết bị. Retention phải ghi theo đúng CPU và cấu hình.

Đây là hợp đồng dữ liệu cho GĐ 5, chưa phải bộ tri thức đã trích xuất. GĐ 4 không chuyển tài liệu INDEXED sang STRUCTURED.

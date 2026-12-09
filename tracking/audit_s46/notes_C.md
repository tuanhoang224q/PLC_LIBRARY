# Luồng C
- Bắt đầu: đọc quy tắc và kiểm tra cấu trúc CSV, JSON, nguồn.

- Khảo sát CSV: 1373 lệnh, 79 mẫu; 3 mẫu conformance dùng evaluate_ladder.py. Marker thiếu: 0; 408 checklist trích ít trang hơn JSON, không có trang CSV nằm ngoài nguồn JSON (0). rg không có, dùng Python. Chỉ dùng registry và văn bản trích xuất.
- Triển khai schema, CLI và tài liệu. Mô phỏng đơn thuần không đủ điều kiện target_tested theo GOAL_MAP. Người dùng phải cung cấp bằng chứng thật và thực hiện promote; chưa có bằng chứng thật.
- Kiểm tra lần 1 và lần 2: python tools/verification_levels.py --self-test → SELF-TEST PASS (temporary fixture; promotion, dry-run, rejection, tampering, demotion, sources, missing files and testcases).
- python tools/verification_levels.py check → {"totals": {"instruction": {"source_checked": 1373, "software_checked": 0, "target_tested": 0}, "template": {"source_checked": 0, "software_checked": 79, "target_tested": 0}}, "errors": 0}
- python tools/verification_levels.py report → cùng totals, errors=0; tạo verification_report.json.
- python tools/verification_levels.py evidence-validate _example → ERROR: Invalid real evidence ID: _example (exit 1, từ chối đúng).
- Hạn chế: hash xác nhận tính toàn vẹn artifact, không xác nhận danh tính người thử hoặc tính chân thực nội dung; các profile xuất không phải bằng chứng IDE/PLC.

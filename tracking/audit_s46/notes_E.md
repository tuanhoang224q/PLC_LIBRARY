# Kiểm toán E – GĐ 7.4

Đã đọc CLAUDE.md và GOAL_MAP.md mục 7.4. Python 3.15.2. Seed 20261209, chọn vòng qua category đã xáo trộn.

Validator: python -B tools/validate_knowledge.py --group <group> --no-report: PASS 102, 3, 264, 320, 100 lần lượt S7-1200, PID, VC, CP1E, DL405. PID chỉ có 3 JSON; kiểm thêm tham số riêng để đạt 8 mục nhưng không coi là 8 lệnh độc lập.

S7-1200: 15 items, 13 ok, 2 issue. Read exact source pages via Python registry + page marker; findings pending human approval.

Veichi VC: 15 mục, 13 ok, 1 issue, 1 unverifiable. Đã đối chiếu trang nguồn theo từng lệnh; LIMIT cần người dùng duyệt, PWM thiếu văn bản.

Omron CP1E: 12 mục, 11 ok, 1 issue; đối chiếu W483 theo trang nguồn, TIMLX cần bổ sung điều kiện restart và độ trễ CF.

DL405: 8 mục, 7 ok, 1 issue; HILOALB thiếu thứ tự ngưỡng. Đối chiếu bảng tham số và ví dụ nguồn.

Siemens PID: 8 mục (3 JSON lệnh + 5 tham số riêng), 5 ok, 3 unverifiable ở cấp toàn bản ghi vì các static tags và recovery dài chưa được đối chiếu toàn bộ; không đếm 8 lệnh độc lập. Chữ ký đã đối chiếu bảng 319–322, 261–263, 383–386.

### Memory maps
Seed 20261209; 9 file, 10 region; 9 ok, 1 unverifiable (DT90000). Lệnh Python -B đọc JSON và trang nguồn; đã ghi CSV.

### Error codes
Seed 20261209; 2 mã mỗi phân tầng (8 nhóm), 16 ok. Đối chiếu bảng mã và trang reset/recovery; Python -B, đã ghi CSV.

### Crossref
Seed 20261209; chọn 2 dòng mỗi tầng số ID (2, 3, >=4); 6 dòng ok, 19 lượt ID tồn tại. Đã đối chiếu ngữ nghĩa nguồn.


### Tổng kết
- S7-1200: 15 mục (13 ok, 2 issue).
- Siemens PID: 8 mục (5 ok, 3 unverifiable); gồm 3 lệnh và 5 tham số riêng.
- Veichi VC: 15 mục (13 ok, 1 issue, 1 unverifiable).
- Omron CP1E: 12 mục (11 ok, 1 issue).
- AutomationDirect DL405: 8 mục (7 ok, 1 issue).
- Memory maps: 10 vùng trên 9 file (9 ok, 1 unverifiable).
- Error codes: 16 mã (16 ok).
- Crossref: 6 dòng (6 ok).
Tổng 90 mục, 80 ok, 5 issue, 5 unverifiable; 85 mục độc lập nếu loại 5 tham số PID trùng lệnh. 5 lỗi mức medium (4 missing_data, 1 wrong_data), không có high/low. Tỉ lệ lỗi trong mẫu xác định được: 5/85 = 5,88%. Khoảng Wilson 95%: 2.54% - 13.04%. Đây chỉ là ước lượng thô trong mẫu phân tầng, không đại diện toàn thư viện; các tham số PID không độc lập.
Ưu tiên kiểm toán rộng hơn nhóm S7-1200 (timer/counter, retention), Veichi VC (toán hạng, bảng cờ), CP1E (restart timer) và DL405 (giới hạn tham số). Kiểm chứng bổ sung PID static tags/recovery, PWM và quyền truy cập DT90000 bằng bản nguồn rõ hơn. Chưa áp dụng sửa dữ liệu, chưa duyệt proposal, chưa nâng verification.
Kiểm tra cuối bằng Python -B: PASS header/schema, 90 record duy nhất, 5 finding liên kết đúng, doc_id và trang tồn tại trong registry/trích xuất, 6 đoạn trích nguyên văn, UTF-8 không BOM.

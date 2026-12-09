# Tiến độ S — chia PDF (09/12/2026)

- Đã xác minh bản gốc 103.240.098 byte, 3311 trang, SHA-256 `22256a8f4e25cbc973bcbd0764e98450b391f55268a0fafcf41a417c2e0d9724`, doc_id `22256a8f4e25`.
- Đã tạo `tools/split_pdf.py` với ba lệnh `split`, `join`, `verify`, dùng PyMuPDF 1.28.2 (`import fitz`), `garbage=4, deflate=True`.
- Chia đúng điểm cắt 1655, lưu tại `00_raw/20_TEXTBOOKS/_split_lessons/`. Cả hai phần dưới 60 MB.
- Đã tạo README tiếng Việt ghi SHA-256, ánh xạ trang và lệnh nối/verify.
- Đã bổ sung ngoại lệ `.gitignore`. `git check-ignore -v` xác nhận dòng chặn file gốc và quy tắc phủ định cho hai phần; `git status --short` liệt kê hai PDF là untracked.
- Verify PASS: 1655 + 1656 = 3311; 66/66 trang mẫu khớp văn bản; 4/4 trang render khớp pixel. Nối thử PASS: 3311 trang, 943 mục lục khớp đầy đủ, 63/63 trang mẫu khớp văn bản. Đã xóa file nối thử tạm.
- `python tools/status.py` exit 0; báo đúng 2 tài liệu chưa đăng ký (hai PDF chia); 0 ZIP chưa đăng ký, 0 dòng registry mất file, 0 file chờ inbox.
- SHA-256 bản gốc và `tracking/registry.csv` trước/sau giống nhau. Registry SHA-256 `3520a2d00a27aed1d0dc0d34b11896cc891eea0e7d9db99b94cc5a0fd114f309`. Không sửa registry/status.py, không ingest/extract/index, không commit.

| Phần | Byte | Trang | SHA-256 | Verify |
|---|---:|---:|---|---|
| 1 | 47.944.221 | 1655 | `9cb57b7154e7b2571c465531f26ead8e9032dfee8a24f958700a2e71cec47fcd` | PASS |
| 2 | 53.917.357 | 1656 | `211f5de8f02a6d4519344134d78d4b63a29cd40030aaee3b1116b5477b6084a6` | PASS |

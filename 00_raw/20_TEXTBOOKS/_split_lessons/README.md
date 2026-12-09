# Lessons In Industrial Instrumentation — bản chia PDF

File gốc `../Lessons_In_Industrial_Instrumentation.pdf` có kích thước 103.240.098 byte, vượt ngưỡng 100 MB dùng cho repository này. Hai phần dưới đây dùng để lưu trữ trên GitHub, giữ nguyên tài liệu gốc tại máy cục bộ.

## Thông tin tài liệu

- `doc_id`: `22256a8f4e25`
- SHA-256 gốc: `22256a8f4e25cbc973bcbd0764e98450b391f55268a0fafcf41a417c2e0d9724`
- Tổng số trang gốc: 3311.

| File | Trang gốc | Số trang | Kích thước (byte) | SHA-256 |
|---|---|---:|---:|---|
| `Lessons_In_Industrial_Instrumentation.part1of2.pdf` | 1–1655 | 1655 | 47.944.221 | `9cb57b7154e7b2571c465531f26ead8e9032dfee8a24f958700a2e71cec47fcd` |
| `Lessons_In_Industrial_Instrumentation.part2of2.pdf` | 1656–3311 | 1656 | 53.917.357 | `211f5de8f02a6d4519344134d78d4b63a29cd40030aaee3b1116b5477b6084a6` |

## Ánh xạ trang (đếm từ 1)

- Trang gốc N ≤ 1655 → phần 1, trang N.
- Trang gốc N ≥ 1656 → phần 2, trang N − 1655.
- **Mọi trích dẫn tri thức phải dùng doc_id `22256a8f4e25` và SỐ TRANG CỦA FILE GỐC.** Hai phần chỉ là bản lưu trữ của cùng một tài liệu.

Mục lục PDF giữ tiêu đề, cấp phân cấp và đích theo trang. Hai mục cha tiếp nối ở đầu phần 2 trỏ tới trang 1 của phần đó. Mục lục phần 1 có 516 mục, phần 2 có 429 mục (gồm hai mục cha tiếp nối). Số trang trong ánh xạ là vị trí trang vật lý, không phụ thuộc nhãn trang in trên PDF.

## Nối lại và kiểm tra

Chạy từ thư mục gốc của repo, với Python và PyMuPDF đã cài đặt. Nối sang tên file mới để tránh ghi đè file gốc:

```powershell
python tools/split_pdf.py join 00_raw/20_TEXTBOOKS/_split_lessons/Lessons_In_Industrial_Instrumentation.part1of2.pdf 00_raw/20_TEXTBOOKS/_split_lessons/Lessons_In_Industrial_Instrumentation.part2of2.pdf Lessons_In_Industrial_Instrumentation.joined.pdf
```

File nối lại có cùng thứ tự trang và mục lục nhưng SHA-256 có thể khác bản gốc do PDF được lưu lại với `garbage=4, deflate=True`.

```powershell
python tools/split_pdf.py verify 00_raw/20_TEXTBOOKS/Lessons_In_Industrial_Instrumentation.pdf 00_raw/20_TEXTBOOKS/_split_lessons/Lessons_In_Industrial_Instrumentation.part1of2.pdf 00_raw/20_TEXTBOOKS/_split_lessons/Lessons_In_Industrial_Instrumentation.part2of2.pdf
```

Kết quả thực tế ngày 09/12/2026: tổng 3311 trang, văn bản 66/66 trang mẫu khớp chính xác, ảnh render 4/4 trang khớp từng pixel. Nối thử thành công với 3311 trang, đủ 943 mục lục khớp bản gốc và 63/63 trang mẫu khớp văn bản.

`python tools/status.py` hiện báo hai phần là tài liệu chưa đăng ký. Registry và dữ liệu tri thức giữ nguyên; không ingest, extract hoặc index hai bản chia này trong nhiệm vụ chia file.

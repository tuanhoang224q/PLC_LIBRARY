# Công cụ pipeline (chuyển nguyên văn từ CLAUDE.md)

## Công cụ
- `tools/plclib.py` – hàm dùng chung (đường dẫn, đọc/ghi registry an toàn, sha256, đường dẫn dài Windows).
- `tools/ingest.py` – nhận file mới, giải nén ZIP, đăng ký, chống trùng. Chạy lại nhiều lần không làm lại.
- `tools/extract.py` – GĐ 1: PDF → `10_processed/text/<group>/<doc_id>.md` + `.json` (NEW → EXTRACTED). Cần `pymupdf4llm<2` (0.3.4) với PyMuPDF 1.28. Trang scan tự OCR (`--ocr-lang auto|none|vie+eng`), dữ liệu ngôn ngữ ở `tools/tessdata/` (eng, osd, vie, chi_sim, jpn); Tesseract 5.4 có sẵn ở `C:\Program Files\Tesseract-OCR\` (không cần PATH, PyMuPDF dùng thẳng tessdata).
- `tools/extract_report.py` – báo cáo chất lượng trích xuất → `tracking/extract_report.csv`. `extract.py` cũng đọc .pptx/.docx (kể cả file Office mang đuôi .zip – `ingest.py` tự nhận diện, gói có status `OFFICE`).
- `tools/classify.py` – GĐ 2.1: tự điền title/vendor/family/doc_type/doc_code/revision/lang, OLD_REV (lớp 2), đề xuất gần trùng → `tracking/near_dups.csv`; bảng rà soát → `tracking/classification_review.csv`.
- `tools/apply_review.py` – GĐ 2.2: luật ưu tiên A/B/C + quyết định gần trùng + `tracking/classification_overrides.csv` (quyết định thủ công có lý do) → `CLASSIFIED`. Luôn chạy SAU `classify.py`; muốn sửa phân loại thì thêm dòng override rồi chạy lại, KHÔNG sửa tay registry.
- `tools/status.py` – bảng tổng quan + kiểm tra nhất quán; `--todo <BƯỚC>` liệt kê file chờ xử lý.

HÃY THỰC HIỆN NGAY bằng công cụ (không chỉ lập kế hoạch). Trả lời tiếng Việt.

Repo PLC_LIBRARY (cwd). File `00_raw/20_TEXTBOOKS/Lessons_In_Industrial_Instrumentation.pdf` nặng 103 MB (3311 trang), GitHub chặn >100 MB nên bị .gitignore. Nhiệm vụ: CHIA ĐÔI file này thành 2 PDF để commit được, KHÔNG sửa/xóa file gốc.

Yêu cầu:
1. Dùng PyMuPDF (`import fitz`) chia theo trang: phần 1 = trang 1..1655, phần 2 = trang 1656..3311 (1-based). Lưu vào thư mục MỚI `00_raw/20_TEXTBOOKS/_split_lessons/` với tên `Lessons_In_Industrial_Instrumentation.part1of2.pdf` và `.part2of2.pdf`. Giữ mục lục/outline nếu được (`set_toc` với trang dịch đúng), lưu bằng `garbage=4, deflate=True`. Mỗi phần phải < 95 MB (nên < 60 MB); nếu một phần vượt, chỉnh điểm cắt và ghi lại.
2. Viết script `tools/split_pdf.py` (tham số: file vào, điểm cắt, thư mục ra; có lệnh `join` nối lại 2 phần thành file đầy đủ và `verify`: so số trang, và so văn bản từng trang gốc với phần tương ứng cho ít nhất 50 trang rải đều). Chạy verify và báo kết quả thật.
3. Viết `00_raw/20_TEXTBOOKS/_split_lessons/README.md` (tiếng Việt): lý do chia; sha256 + số trang + doc_id của file gốc (`22256a8f4e25`, sha256 đầu `22256a8f4e25cbc973bcbd0764e98450b391f55268a0fafcf41a417c2e0d9724`); sha256 từng phần; ánh xạ trang (trang gốc N ≤1655 → phần 1 trang N; N ≥1656 → phần 2 trang N-1655); lệnh nối lại bằng `python tools/split_pdf.py join ...`; lưu ý mọi trích dẫn tri thức dùng doc_id 22256a8f4e25 và SỐ TRANG CỦA FILE GỐC.
4. Sửa `.gitignore`: giữ dòng chặn file gốc 103 MB, bảo đảm `_split_lessons/` KHÔNG bị ignore (kiểm bằng `git check-ignore -v`).
5. KHÔNG sửa tracking/registry.csv, KHÔNG chạy ingest/extract/index, KHÔNG git commit. Chạy `python tools/status.py` và báo xem hai phần có bị coi là "tài liệu chưa đăng ký" không (chỉ báo cáo, đừng tự sửa status.py).
6. Ghi tiến độ vào `tracking/_parallel/S/notes.md`. Kết thúc bằng bảng: kích thước, số trang, sha256 hai phần, kết quả verify.

# Nhật ký phiên

<!-- Mẫu cho mỗi phiên:
## Sxx – YYYY-MM-DD – GĐ n.m: <tên gói việc>
- **Đã làm**:
- **File/đối tượng hoàn thành**: (số lượng, trạng thái chuyển từ → đến)
- **Vấn đề / lỗi**:
- **Phiên sau**:
-->

## S00 – 2026-12-06 – GĐ 0: Dựng nền móng
- **Đã làm**:
  - Tạo cấu trúc thư mục `00_raw`, `00_inbox`, `10_processed`, `20_structured`, `30_templates`, `40_rules`, `50_eval`, `60_index`, `tools`, `tracking`.
  - Chuyển 17 thư mục hãng vào `00_raw/`; `02_MITSUBISHI.zip`, `19_HMI.zip` (bản sao lưu) vào `00_raw/_archives/`.
  - Chuyển `manifest.csv`, `manual_sources.csv`, `source_catalog.csv` vào `tracking/download_logs/`; `failed.csv` đang bị chương trình khác mở nên chỉ **sao chép** – bản gốc vẫn ở thư mục gốc.
  - Viết `tools/plclib.py`, `tools/ingest.py`, `tools/status.py`, `CLAUDE.md`.
  - Giải nén 123 ZIP (122 + 1 ZIP lồng trong 15_CoDeSys) → 5.752 file.
- **Kết quả registry**: 765 tài liệu, 45.235 trang → 760 `NEW`, 5 `DUP` (4 bản PDF AutomationDirect lặp lại giữa các gói EP-MISC-011, 1 PDF PLCopen OPC UA trùng với bản trong ZIP). 0 lỗi. 125 gói ZIP (123 `EXTRACTED`, 2 `ARCHIVE`).
- **Kiểm tra**: chạy ingest lần 2 → 0 thay đổi; thử thả bản sao đã đổi tên vào `00_inbox` → được nhận diện trùng đúng.
- **Vấn đề**:
  - `01_VEICHI.zip` ở thư mục gốc đã không còn trước khi di chuyển (không phải do script). Thư mục `01_VEICHI` vẫn đủ 19 PDF nên không mất dữ liệu.
  - Thư mục trống bỏ qua: 05_DELTA, 06_ROCKWELL, 22_VIETNAM.
  - 21_PROJECTS có 269 PDF từ các repo GitHub → cần rà soát kỹ ở GĐ 2 (nhiều khả năng priority C).
- **Phiên sau**: GĐ 1.1 – viết `tools/extract.py` (PDF → Markdown theo trang, phát hiện trang scan), chạy thử 20 file.

## S01 – 2026-12-06 – GĐ 1.1: Viết extract.py + chạy thử 20 file
- **Đã làm**:
  - Cài `pymupdf4llm 0.3.4` (bản 2.0 trên máy chỉ là gói rỗng dành cho PyMuPDF 2.x; máy dùng PyMuPDF 1.28.2).
  - Viết `tools/extract.py`: PDF → Markdown theo trang (`<!-- page: N -->`), giữ bảng dạng Markdown, mục lục PDF (toc) lưu vào `.json`.
    - Chia tài liệu dài thành phần 60 trang để chạy song song nhiều CPU, ghép lại khi đủ phần.
    - Trang mà Markdown làm mất >50% chữ → dùng văn bản thô (fallback). Phát hiện: pymupdf4llm trả rỗng với trang chứa code/XML → fallback cứu được.
    - Làm sạch bảng: bỏ tiêu đề `ColN`, bỏ ô lặp do ô gộp (giữ thẳng cột), bỏ cột/dòng rỗng, bảng rác (biểu đồ thời gian) → 1 dòng chữ; gộp dòng trống.
    - Đánh dấu trang scan (ít chữ + có ảnh), trang lỗi font, ngôn ngữ (en/zh/ja/vi). Tài liệu >50% trang scan → note `needs_ocr`.
    - Checkpoint registry mỗi 10 file; `--redo --doc-id` để làm lại file cụ thể.
  - Chạy thử 20 file đa dạng (11 nhóm, 1.688 trang).
- **Kết quả**: 20 file `NEW → EXTRACTED`, 0 lỗi. 80 giây với 16 worker (21 trang/s; bản đầu chưa chia phần mất 283 s). 119/1688 trang dùng fallback, 8 trang scan, 0 trang lỗi font. Đầu ra 3,3 MB tại `10_processed/text/`.
- **Kiểm tra chất lượng**: Omron CP1E (lệnh, sample program), Veichi (IL, bảng toán hạng, vùng nhớ áp dụng) đọc tốt. Bảng lồng nhau trong PDF bị dồn vào 1 ô (chấp nhận được cho tìm kiếm; GĐ 5 sẽ xem ảnh trang PDF khi cần độ chính xác).
- **Vấn đề / để sau**:
  - Header/footer lặp mỗi trang (VD "2-84 CP1E CPU Unit Instructions Reference Manual(W483)") → loại khi cắt đoạn ở GĐ 3.
  - Máy chưa có Tesseract OCR → GĐ 1.2 thống kê file `needs_ocr` rồi quyết định.
  - Nhận diện ngôn ngữ chỉ phân biệt en/zh/ja/vi (tài liệu tiếng Đức/Tây Ban Nha của Panasonic → en).
- **Phiên sau**: GĐ 1.2 – chạy toàn bộ 740 file NEW còn lại (~43.500 trang, ước tính 30–40 phút):
  `python tools/extract.py --session S02 --workers 20`, sau đó thống kê lỗi / needs_ocr / fallback.

## S01b – 2026-12-06 – Bổ sung OCR (trước GĐ 1.2)
- **Đã làm**:
  - Tesseract 5.4.0 đã có sẵn tại `C:\Program Files\Tesseract-OCR\` (chưa có trong PATH, chỉ có `eng`, `osd`). Máy không có winget.
  - Tải thêm dữ liệu ngôn ngữ `vie`, `chi_sim`, `jpn` (repo tesseract-ocr/tessdata) vào `tools/tessdata/` (kèm bản sao `eng`, `osd`) → không cần quyền admin.
  - `extract.py` v3: trang scan → OCR 300 dpi qua PyMuPDF; ngôn ngữ OCR tự chọn theo ngôn ngữ tài liệu (en→eng, zh→chi_sim+eng, ja→jpn+eng, vi→vie+eng); chỉ giữ kết quả OCR nếu giống văn bản thật (≥150 ký tự, ≥55% là từ) → trang hình vẽ/sơ đồ không bị chèn chữ rác. Meta thêm `ocr_pages`, `ocr_lang`; registry note `ocr_pages=N`.
- **Kiểm tra**: chạy lại 4 file có trang scan: 4/8 trang scan được OCR và giữ (CLICK instruction set trong AutomationDirect handbook đọc tốt), 4 trang hình vẽ bị loại đúng. Thử ảnh tiếng Việt + tiếng Trung: `vie+eng` đọc gần như hoàn hảo, `chi_sim+eng` đọc đúng chữ Hán.
- **Lưu ý**: Khi OCR chi_sim/jpn, Tesseract in cảnh báo "Parameter not found: ..." – vô hại. Tốc độ OCR ~1–1,5 s/trang.
- **Phiên sau**: GĐ 1.2 – `python tools/extract.py --session S02 --workers 20` cho 740 file NEW.

## S02 – 2026-12-06 – GĐ 1.2: Trích xuất toàn kho
- **Đã làm**:
  - Chạy `extract.py --workers 20` cho 738 PDF còn lại (43.479 trang) trong 1.575 s (~26 phút, 27,6 trang/s), 0 lỗi. Log: `tracking/logs/extract_S02.log`.
  - Viết `tools/extract_report.py` → `tracking/extract_report.csv` (ký tự/trang, % trang rỗng, % fallback, scan/OCR, cờ chất lượng).
  - Phát hiện 12 "ZIP" trong 17_PLCOPEN thực chất là file PowerPoint (.pptx lưu đuôi .zip). `ingest.py` thêm bước tự nhận diện Office-trong-ZIP (gói → `OFFICE`, đăng ký tài liệu với đuôi thật, xóa thư mục giải nén thừa, bỏ 2 dòng .ppt/.pptx nhúng giả). `extract.py` thêm đọc pptx (tiêu đề slide + nội dung + ghi chú) và docx (heading, bảng, ngắt trang) bằng XML, không cần thư viện ngoài. 12 bài trình bày → 489 slide.
- **Kết quả**: registry 775 tài liệu → **770 `EXTRACTED` (45.656 trang)**, 5 `DUP`, 0 NEW, 0 ERROR. Văn bản: 88 MB tại `10_processed/text/`. 470/770 file có mục lục PDF (dùng cho cắt đoạn GĐ 3).
- **Chất lượng**: 373 trang scan → OCR giữ 277 trang (còn lại là hình vẽ). 8 trang "garbled" thực chất là trang hình vẽ kích thước có vài ký tự lạ – chữ vẫn đọc tốt, không cần xử lý. 37 file `many_fallback` (chủ yếu datasheet 1–2 trang, 21_PROJECTS), 7 file `low_text`. Ngôn ngữ: 766 en, 4 ja (thông báo 1–2 trang song ngữ của Mitsubishi).
- **Vấn đề / để sau**:
  - Tờ hướng dẫn lắp đặt 1 trang của Mitsubishi rất nhiều nét vẽ vector → mỗi trang ~40 s (chỉ ảnh hưởng tốc độ).
  - Header/footer lặp → loại ở GĐ 3.
- **Phiên sau**: GĐ 2.1 – script tự phân loại `vendor/family/doc_type/doc_code/revision` (tên file + trang bìa + metadata PDF) và chống trùng lớp 2 (cùng doc_code khác revision) + lớp 3 (gần trùng nội dung).

## S03 – 2026-12-06 – GĐ 2.1: Tự phân loại + chống trùng lớp 2, 3
- **Đã làm**:
  - Viết `tools/classify.py` (chạy lại an toàn, ~15 s): điền `title` (cột mới trong registry), `vendor`, `family`, `doc_type`, `doc_code`, `revision`, `lang` (bổ sung de/fr/es/it theo tên file/đường dẫn).
    - vendor theo nhóm thư mục; nhóm hỗn hợp (18, 20, 21) đoán theo nội dung.
    - doc_code: Mitsubishi `JY99xDxxxxx`/`SH-`/`IB-`/`BCN-P` (đối chiếu tên file + trang bìa/cuối), Omron `W483-E1` + rev, Siemens `A5E…` + rev, AutomationDirect `AD-<mã sách>` lấy từ URL trong `download_logs/manifest.csv` (note `part=chN`).
  - Lớp 2 (cùng doc_code khác revision → `OLD_REV`): **0 trường hợp** – kho không có 2 phiên bản của cùng 1 sách.
  - Lớp 3 (gần trùng, cụm 5 từ lấy mẫu 1/8, bỏ cụm xuất hiện >25 tài liệu như cảnh báo an toàn): ghi đề xuất vào `tracking/near_dups.csv` – **chưa áp dụng**.
- **Kết quả**: 770 tài liệu; 312 có doc_code, 158 có revision. Mitsubishi 133/134 có mã.
  - doc_type: example_project 274, hardware 110, programming 94, spec_standard 92, io_module 51, communication 47, software 38, other 15, datasheet 12, presentation 12, motion 11, errata 7, textbook 5, safety_notice 1, app_note 1.
  - vendor: siemens 200 (gồm ~190 tài liệu thư viện LGF trong 21_PROJECTS), automationdirect 181, mitsubishi 134, plcopen 98, generic 68, panasonic 42, veichi 19, rockwell 16, modbus 5, omron 2, inovance 2, codesys/semi/weintek 1.
  - lang: en 625, **de 135** (124 LGF de-DE đều có bản en-US tương ứng), ja 4, fr 3, es 3.
  - near_dups: **contained 165** (chủ yếu chương AutomationDirect nằm trong sách đầy đủ: brxuserm 30, pcdsoft6m 21, pcdplcm 16, pcdwplcm 14…), near_identical 28 (cặp LGF FB/FC – là khối khác nhau, KHÔNG nên đánh trùng; warning/license của AD), overlap 83 (chỉ tham khảo).
- **Phiên sau (GĐ 2.2)**: rà `tracking/classification_review.csv` (sửa doc_type/family sai, đặc biệt `other`, `hardware` của io/module), quyết định cột `decision` trong `near_dups.csv` (contained → DUP part_of; 124 LGF de-DE → SKIP; giữ cặp FB/FC), gán `priority` A/B/C, rồi viết bước áp dụng → status `CLASSIFIED`.

## S04 – 2026-12-06 – GĐ 2.2: Rà soát phân loại, ưu tiên A/B/C → CLASSIFIED
- **Đã làm**:
  - Rà soát toàn bộ `classification_review.csv` theo nhóm (đọc tiêu đề + trang đầu các tài liệu tiêu đề kém của PLCopen).
  - Ghi quyết định thủ công vào `tracking/classification_overrides.csv` (~190 dòng: doc_id, field, value, reason) – sửa doc_type/title/family, nâng/hạ ưu tiên, SKIP/DUP/OLD_REV có lý do.
  - Viết `tools/apply_review.py`: override mô tả → luật ưu tiên chung → quyết định gần trùng (điền cột `decision` trong `near_dups.csv`) → override trạng thái/ưu tiên → `CLASSIFIED`. Idempotent (dòng do review quyết định mang note `review:` và được tính lại mỗi lần).
  - Sửa `classify.py` để tính cả tài liệu DUP/SKIP do review quyết định (đề xuất gần trùng ổn định). Kiểm tra: classify + apply chạy 2 vòng → 0 khác biệt.
- **Kết quả registry (775)**: **CLASSIFIED 514 (42.679 trang)**, DUP 101 (5 sha + 96 review), SKIP 153, OLD_REV 7.
  - **A 57 file / 20.233 trang**: Mitsubishi 20 (FX1/FX2, FX3, FX5 lệnh + thiết kế + Application + Communication, FX/Q structured, Q common/ST/SFC/PID, QnU), Siemens 4 (S7-1200 System Manual, S7-200 SMART, PID, Programming Guideline), Omron 2, Panasonic 2, Veichi 3, PLCopen 24 (IEC 61131-3 trích đoạn lõi, Motion Part 1/2/4/5/6, Safety Part 1/2/3, XML), Modbus 2.
  - **B 239 file / 20.402 trang**, **C 218 file / 2.044 trang**.
  - SKIP: 124 LGF tiếng Đức, bản Tây Ban Nha của AD (h2wplcmsp, dakepplcmsp), tài liệu de/es/fr/nl của Panasonic/PLCopen, VC5 EtherCAT bản trùng 90%.
  - DUP: 128 chương/boilerplate AD nằm trong sách đầy đủ (chuỗi DUP được nối về gốc), Veichi vc-io quick ref, PLCopen FBD textual. OLD_REV: Modbus serial V1.0, 6 báo cáo Kobierski bản cũ.
- **Quy ước ưu tiên**: A = tham chiếu lập trình lõi → GĐ 5; B = hữu ích, index + nguồn mẫu GĐ 6; C = chỉ index.
- **Phiên sau**: GĐ 3 – cắt đoạn theo mục lục/trang, loại header/footer lặp, gắn metadata (vendor/family/doc_type/priority/page), chỉ mục SQLite FTS5 + `tools/search.py`. Index CLASSIFIED (A+B+C); OLD_REV/SKIP/DUP không index.


## Bảo trì – 2026-12-07 – Đồng bộ vị trí project và ZIP đã xoá
- Theo yêu cầu người dùng, cập nhật registry, metadata trích xuất, báo cáo phân loại/trích xuất/gần trùng và extracted_to sang vị trí project trực tiếp trong 21_PROJECTS.
- Giữ nguyên doc_id, SHA-256, phân loại, ưu tiên và trạng thái của toàn bộ 775 tài liệu.
- 8 gói có status ZIP_DELETED: 6 ZIP project và 2 ZIP sao lưu; giữ đường dẫn ZIP lịch sử và trạng thái cũ trong note.
- Xác minh 269/269 SHA-256 tài liệu project khớp; 6 thư mục có tổng 1.098 file đúng số lượng đã đăng ký.
- ingest.in_package nhận diện thêm thư mục extracted_to đã đăng ký để không nhập nhầm file phụ sau khi chuyển. Không chạy lại trích xuất hoặc phân loại.


## S05 – 2026-12-07 – GĐ 3: Cắt đoạn và tạo chỉ mục tìm kiếm
- Viết tools/index_library.py, tools/search.py và tools/evaluate_search.py (Python standard library + SQLite FTS5).
- 514 tài liệu CLASSIFIED (42.679 trang) → INDEXED; giữ nguyên doc_id, sha256, nguồn, phân loại, ưu tiên. 101 DUP, 153 SKIP, 7 OLD_REV không đổi và không index.
- Tạo 514 file JSONL trong 10_processed/chunks/<group>/ và 60_index/library.db: 65.680 đoạn tối đa 4.500 ký tự, không vượt biên trang; dùng mục lục (292 tài liệu) và Markdown headings; mỗi đoạn có nguồn và số trang vật lý 1-based.
- Loại 28.693 dòng biên trang lặp theo ngưỡng thận trọng; giữ nguyên văn bản trích xuất và tài liệu gốc. Các trang không có chữ được ghi trong index_report.json, không tạo đoạn rỗng.
- Kiểm tra: SQLite integrity/FTS integrity đạt; 514 tài liệu và toàn bộ đoạn có trang hợp lệ; 20/20 câu tra cứu tìm được tài liệu kỳ vọng trong top 5, nội dung trích dẫn khớp trang Markdown gốc. Kiểm tra lọc hãng/dòng/ưu tiên, truy vấn rỗng/không có kết quả/ký tự đặc biệt; chạy lại index không ghi lại dữ liệu.
- Báo cáo: tracking/index_report.json, tracking/search_eval.json. Sao lưu registry và tài liệu hướng dẫn trước triển khai trong workspace Codex.
- Giới hạn: tìm kiếm từ khóa AND, chưa vector/dịch truy vấn; nhãn mục lục theo trang, không xác định vị trí chính xác của nhiều mục cùng trang. Không khẳng định 20 câu mẫu bao phủ mọi tình huống tra cứu.
- Phiên sau: GĐ 4 – Ladder-IR + schema instruction/memory/error/module; 3 ví dụ start-stop, timer, counter ở ST + Ladder-IR + IL Mitsubishi.


## S06 – 2026-12-07 – GĐ 4: Chuẩn Ladder-IR và schema dữ liệu
- Hoàn thành 5 JSON Schema Draft 2020-12 v1.0 (Ladder-IR, instruction, memory_map, error_code, module), quy tắc ngữ nghĩa scan và chuyển sang ST / Mitsubishi FX3U IL / PLCopen XML LD / mô tả Siemens LAD.
- Ladder-IR core có contact NO/NC, nhánh series/parallel, coil normal/set/reset, hộp TON và CTU. Kiểm tra tham chiếu, role, địa chỉ alias, thứ tự Q, duplicate coil, instance FB và preset timer; cấu trúc chưa hỗ trợ bị từ chối.
- 3 ví dụ conformance: start-stop tự giữ, TON 2 giây, counter 3 cạnh. Mỗi ví dụ có nguồn doc_id + trang, giả định, ST, JSON IR, IL, PLCopen XML và hướng dẫn network Siemens.
- Xác minh: 107 kiểm tra schema/ngữ nghĩa/cạnh lỗi/bảng chân trị/chuỗi scan trong mô hình ST-subset và IL-subset đạt; ba XML qua XSD PLCopen TC6 2.01 sẵn trong kho. Các báo cáo tại tracking/ladder_validation.json và tracking/ladder_xml_validation.json.
- Nguồn chính: FX3 manual 42ccf0ec3a21 trang vật lý 96–109, 185–193, 201–204; XSD tc6_xml_v201.xsd; tài liệu chính thức CODESYS Standard TON/CTU. IL FX3 dùng ANI, không phải ANDI; timer T0 K20 tương ứng 2000ms.
- Giới hạn: chưa mở/import/build bằng IDE, chưa test phần cứng; timer mô hình tick 100ms lý tưởng; reset khi CU giữ TRUE qua nhả reset cần kiểm tra CPU đích. Ví dụ yêu cầu Pulse FALSE trước cạnh mới sau reset. Mô tả Siemens là mapping để dựng network, không phải file import.
- Ghi 3 dòng category G04_conformance, verified=software_checked vào templates_done.csv; không đánh dấu hoàn thành template GĐ 6. instructions_done.csv không đổi, chưa trích lệnh GĐ 5.
- Registry tài liệu giữ nguyên 514 INDEXED, 101 DUP, 153 SKIP, 7 OLD_REV. Sao lưu hướng dẫn/checklist trước triển khai trong workspace Codex.
- Phiên sau: GĐ 5.1 IEC 61131-3 / CODESYS / PLCopen; làm một gói tri thức đúng hạn mức, có nguồn trang và kiểm tra theo schema mới.


## S07 – 2026-12-07 – GĐ 5.1, gói 1: 51 hàm/FB IEC cơ bản
- Theo hạn mức một gói mỗi phiên: 51 bản ghi từ Common Elements (1996), doc_id 63b123cc9026, trang vật lý 24–30 và 38–39. Nhóm: numeric 11, arithmetic/MOVE 7, bit 8, selection/comparison 10, string 9, conversion 2, bistable/edge 4.
- Mỗi JSON có operands/types, semantics, reset/state, constraints, nguồn trang, ví dụ ST và LD hộp ký hiệu. LD chưa là Ladder-IR exportable; không giả định hỗ trợ hộp mới bởi exporter GĐ4.
- Schema và provenance: 51/51 đạt, ID/chữ ký không trùng, PDF SHA-256 khớp registry. Tool mới validate_knowledge.py; báo cáo knowledge_validation_iec_61131_3_1996.json.
- Chọn ngẫu nhiên seed 20261207: DIV, CONCAT, SIN, XOR, SUB, SEL (6/51=11,76%). Đã xem ảnh PDF trang 26–29, kết quả khớp. Kiểm tra thêm TRUNC, SR, RS, R_TRIG, F_TRIG tại trang 25,38,39. Audit s07_review_sample.json ghi hash ảnh render và giới hạn xác nhận.
- Lưu ý phiên bản: TRUNC generic ANY_INT khác profile CODESYS DINT; F_TRIG có hành vi khởi tạo theo M; CTU IEC dùng PVmax, chưa trích trong gói này và không đồng nhất với ví dụ GĐ4.
- Checklist thêm 51 dòng source_checked. Registry chỉ thêm note trích một phần và session S07 cho nguồn; status toàn kho giữ 514 INDEXED / 101 DUP / 153 SKIP / 7 OLD_REV. Chưa có kiểm thử IDE hoặc PLC thật.
- GĐ 5.1 CHƯA hoàn thành. Tiếp theo: phần chuyển kiểu/thời gian còn lại, NE, counter/timer, đối chiếu CODESYS rồi PLCopen Motion. Không làm lại các mục đã có trong instructions_done.csv.


## Bảo trì – 2026-12-07 – Đồng bộ 15_CoDeSys
- Ba project ở trực tiếp 15_CoDeSys; ghi nhận 3 ZIP ngoài ZIP_DELETED và cập nhật extracted_to. ZIP lồng APPN0061 còn nguyên SHA-256.
- Kiểm tra ban đầu chỉ có 34 file; đã khôi phục 5 member từ ZIP lồng vào thư mục cùng tên cạnh ZIP, kiểm tra PDF SHA-256 khớp tài liệu 02edb5d0d5ae.
- Cập nhật registry, báo cáo, MD/JSON/chunks và source trong SQLite cho 72 đoạn; giữ doc_id, trạng thái INDEXED, phân loại và nội dung tìm kiếm. Đồng bộ fingerprint chỉ mục, không trích xuất lại.
- Sao lưu các file quản lý và SQLite trước khi sửa trong workspace Codex.


## S08 – 2026-12-08 – GĐ 5.1, gói 2
- Thêm 40 bản ghi đã đối chiếu nguồn. 24 hàm/chữ ký/FB IEC Common Elements, 9 cấu trúc ST và 7 khối PLCopen Motion đọc dữ liệu trục. Tổng 91 bản ghi S07–S08.
- Kiểm tra schema, chữ ký duy nhất, SHA-256 PDF và số trang đạt. Mẫu ngẫu nhiên 4/40 đối chiếu ảnh PDF đạt, kiểm tra thêm bảng timer/counter và nhãn chân RTC. Xem tracking/s08_review_sample.json.
- Đối chiếu CODESYS Standard 3.5.22.0 trong 20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md. CTU/CTD/CTUD khác kiểu/chân và không suy rộng hành vi tại ngưỡng hoặc ưu tiên đồng thời. Chưa biên dịch IDE/PLC.
- Ghi 40 dòng checklist với session S08. Registry ghi chú phạm vi trích và giữ ba nguồn ở INDEXED. Chỉ mục tìm kiếm giữ dữ liệu hiện có.
- Tiếp theo: gói PLCopen Motion điều khiển trục và đối chiếu SoftMotion, rồi rà điều kiện hoàn tất GĐ 5.1.


## S09 – 2026-12-08 – GĐ 5.1, gói 3 và chốt nhóm
- Thêm 38 khối PLCopen Motion Part 1 và 2 khối Part 4. Tổng 131 bản ghi S07–S09 (84 IEC/ST, 47 Motion).
- Kiểm tra schema, tính duy nhất, SHA-256 PDF và số trang đạt. Mẫu ngẫu nhiên 4/40 đạt khi đối chiếu ảnh PDF. Ghi rõ khác biệt Active giữa bảng và hình MC_HaltSuperimposed ở trang 44.
- Đối chiếu CODESYS SM3_Basic 4.17.0.0 trong 20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md. Chưa thử IDE hoặc PLC.
- Cập nhật checklist và ghi chú hai nguồn Motion. Registry giữ INDEXED do chỉ trích theo phạm vi các bản ghi. Hoàn tất phạm vi GĐ 5.1 theo ba gói. Kế tiếp GĐ 5.2 Mitsubishi FX5.


## S10 – 2026-12-08 – GĐ 5.2 Mitsubishi FX5, gói 1
- Thêm 48 lệnh/biến thể Sequence từ JY997D55801-AC (31932c6bc71b, trang PDF 120–164). Dùng JY997D55701-M trang 44–45 để đối chiếu Ladder.
- Schema, tính duy nhất, SHA-256 và số trang đạt 48/48. Đối chiếu ảnh PDF 5/48 mẫu ngẫu nhiên và trang bổ sung về timer/counter, đảo và INV. Báo cáo tracking/s10_review_sample.json.
- Ghi rõ OUT/OUTH/OUTHS, khác biệt T/ST và C/LC, loại chỉ hỗ trợ Ladder và phạm vi ví dụ. Chưa biên dịch GX Works3 hoặc chạy PLC.
- Checklist tổng 179 mục, gồm 131 của GĐ 5.1 và 48 của FX5. Registry ghi chú phạm vi và giữ nguồn ở INDEXED. GĐ 5.2 đang làm. Gói tiếp theo đi tiếp sau trang PDF 164, ưu tiên so sánh, dữ liệu và số học.


## S11 – 2026-12-08 – GĐ 5.2 Mitsubishi FX5, gói 2
- Thêm 59 mục từ JY997D55801-AC: 22 lệnh dịch bit/word, 5 điều khiển sequence, 16 so sánh CMP/DCMP/ZCP/DZCP, 8 chuyển dữ liệu và 8 tăng/giảm có dấu. FX5 có 107 mục, toàn checklist 238.
- Kiểm tra schema, chữ ký duy nhất, nguồn trang và SHA-256 đạt. Đối chiếu ảnh PDF ngẫu nhiên 6/59 đạt. Audit tracking/s11_review_sample.json. Chưa biên dịch GX Works3 hoặc chạy PLC.
- Ghi rõ thứ tự bit kết quả và trạng thái giữ của CMP/ZCP, tham số Ladder/ST của lệnh dịch và BMOV/FMOV, cùng chiều rộng thiết bị.
- Registry ghi chú phạm vi, giữ nguồn ở INDEXED. Tiếp theo là gói 3: các tiếp điểm so sánh, so sánh khối và cộng/trừ/nhân/chia nhị phân.


## S12 – 2026-12-08 – GĐ 5.2 Mitsubishi FX5, gói 3

- Bổ sung 60 mục có dấu từ JY997D55801-AC, gồm 36 tiếp điểm so sánh, 12 so sánh khối và 12 bản ghi cộng, trừ, nhân, chia. FX5 có 167 mục và toàn checklist có 298 mục.
- Đối chiếu thứ tự toán hạng Ladder và ST của BKCMP/DBKCMP, vùng đích phép nhân, vị trí thương và số dư. Kiểm tra ảnh PDF đạt 6/60 mẫu mới.
- Cập nhật validator để nhận diện trọn ký hiệu lệnh so sánh có toán tử. Schema và nguồn đạt 167/167 FX5. Kết quả kiểm tra của 131 mục IEC/PLCopen khớp báo cáo trước đó.
- Ghi phạm vi vào registry. Nguồn vẫn ở trạng thái INDEXED. Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC.


## S13 – 2026-12-08 – GĐ 5.2 Mitsubishi FX5, gói 4

- Bổ sung 60 mục từ JY997D55801-AC, gồm 28 biến thể số học, 16 mục logic word ba toán hạng, 8 chuyển đổi BCD và 8 đảo bit hoặc đổi byte. FX5 có 227 mục và toàn checklist có 358 mục.
- Kiểm tra schema và nguồn đạt 227/227 FX5. Khớp chữ ký ST của 60/60 mục mới với bảng lệnh trong PDF và đối chiếu ảnh PDF của 6 mẫu ngẫu nhiên. Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC.
- Theo dõi dạng hai toán hạng, xử lý bit và hàm/FB trong gói tiếp theo. Nguồn vẫn ở INDEXED.


## S14 – 2026-12-08 – GĐ 5.2 Mitsubishi FX5, gói 5

- Bổ sung 60 mục, gồm 16 chữ ký logic word dạng hai toán hạng, 12 lệnh xử lý bit và reset dải, 18 tiếp điểm so sánh 32 bit không dấu, 4 hàm và 10 khối chuẩn. Có 287 mục FX5 và 418 mục toàn checklist.
- 287/287 FX5 đạt schema và kiểm tra nguồn. Đối chiếu ảnh PDF đạt 6/60 mẫu mới và cộng dồn 29/287. Giữ 16 cặp mnemonic logic word theo chữ ký, mỗi chữ ký có đường dẫn JSON riêng.
- Hoàn thành phạm vi 5.2 theo kế hoạch 5 gói. GOAL_MAP ghi các biến thể so sánh ưu tiên cho đợt mở rộng. Nguồn ở INDEXED. Ví dụ chưa qua biên dịch GX Works3 và chạy trên PLC. Tiếp theo là GĐ 5.3.


## S15 – 2026-12-08 – GĐ 5.3 Mitsubishi FX đời trước, gói 1

- Tạo bảng FX3U gồm 32 vùng X/Y, M/S, T/C, D/R/ER và V/Z. Đối chiếu cách chuyển timer, bộ đếm, latch và thiết bị đặc biệt sang FX5U.
- Kiểm tra schema, biên địa chỉ 32/32 và 4 mẫu ảnh PDF. Ghi báo cáo tracking/s15_memory_map_validation.json. Bảng chưa được kiểm tra trong GX Works2/GX Works3 hoặc trên PLC.
- Gói này trích bảng vùng nhớ và dùng checklist lệnh hiện có với 418 mục. Registry ghi phạm vi bảng trên nguồn FX3U. Tiếp theo đối chiếu FX1S/FX1N/FX2N/FX2NC.


## S16 – 2026-12-08 – GĐ 5.3 Mitsubishi FX đời trước, gói 2

- Lập bảng đối chiếu FX1S, FX1N, FX2N và FX2NC cùng 3 hồ sơ vùng nhớ. Bao phủ 57 vùng M/S/T/C/D. FX2N và FX2NC dùng chung hồ sơ trong phạm vi đã đối chiếu.
- Kiểm tra schema và biên địa chỉ 57/57, đối chiếu ảnh PDF 6 mẫu ngẫu nhiên cùng các mục bổ sung. Ghi rõ cách xử lý chênh lệch giữa manual của hãng cho T250–T255 và D512–D7999. Bảng chưa được kiểm tra trong GX Works hoặc trên PLC.
- Hoàn thành phạm vi GĐ 5.3 sau 2 gói. Checklist lệnh có 418 mục. Tiếp theo là GĐ 5.4 Siemens S7-1200/1500.


## Bảo trì – 2026-12-08 – Đường dẫn Beckhoff ApplicationDevelopment Sample

- Gói 170a4f8e32e6 dùng 00_raw/16_BECKHOFF/AppDev_Sample/ sau khi bỏ tầng _unzipped và rút ngắn tên thư mục ngoài. ZIP nguồn đã được xóa và ghi ZIP_DELETED trong packages.csv.
- So khớp SHA-256 của 730/730 tệp với ZIP tham chiếu commit 0f351db có SHA-256 trùng registry gói. Độ dài đường dẫn lớn nhất giảm từ 285 còn 238 ký tự. Tất cả đường dẫn nội bộ đã kiểm tra vẫn phân giải.
- Bản nguồn có sẵn tham chiếu ngoài đến SPT Core/Core/Core/Events_TcEventClass.tmc. Bản ZIP mẫu không chứa tệp này. Chưa build trong TwinCAT XAE.


## Bảo trì – 2026-12-08 – Rút gọn đường dẫn 21_PROJECTS và tối ưu Git

- Bỏ tầng thư mục `<repo>-<sha>` trong 6 project 00_raw/21_PROJECTS. Đã chuyển 1098 tệp, SHA-256 khớp 1098/1098. Cập nhật đường dẫn trong registry.csv, near_dups.csv, classification_review.csv, extract_report.csv và 538 tệp 10_processed/text. Log cũ trong tracking/logs được giữ nguyên làm lịch sử.
- Đường dẫn >180 ký tự giảm từ 394 xuống 9. Chín tệp còn lại nằm trong cấu trúc project TIA/TwinCAT nên không đổi tên. Dựng lại chỉ mục với 514 tài liệu và 65680 đoạn. status.py báo 0 lỗi; evaluate_search.py đạt 20/20.
- Thêm vào .gitignore và bỏ track (vẫn giữ trên máy): library.db, 10_processed/chunks, __pycache__, tracking/logs. Đã xóa repo lồng rỗng PLC_LIBRARY/PLC_LIBRARY. Chưa commit. Commit bfba98d (chưa push) vẫn chứa library.db 265 MB và một PDF 103 MB, nên cần sửa lịch sử trước khi push.


## S17 – 2026-12-08 – GĐ 8.0 MCP và Skill tối giản

- Thêm tools/mcp_server.py: MCP stdio không cần thư viện ngoài, chỉ đọc. Có 4 tool: list_sources, get_instruction (418 bản ghi IEC/PLCopen/FX5, hỗ trợ tìm theo từ khóa tiếng Việt có hoặc không dấu), map_address (bảng FX1S/FX1N/FX2N-FX2NC/FX3U, kiểm tra hệ bát phân X/Y) và search_manual (bọc search.py). Đăng ký trong .mcp.json; Claude Code nhận server ở trạng thái chờ duyệt.
- Thêm Skill .claude/skills/plc-programming/SKILL.md: hỏi bối cảnh → tra cứu → viết ST + Ladder-IR → validate → trích nguồn và nêu giới hạn.
- Kiểm thử: giao thức JSON-RPC (initialize, tools/list, tools/call, lỗi tool, method lạ) đạt. 5 câu thử đạt, nguồn đúng: IEC TON (63b123cc9026 tr.40–41), FX5 DMOV (31932c6bc71b tr.405–406), FX3U T250 retentive, FX1S T32 bước theo M8028, MC_MoveAbsolute (adac5d8d5f77 tr.35). Siemens chưa có dữ liệu cấu trúc, search_manual trả S7-200 SMART tr.358.
- Thiếu sót ghi cho GĐ 7.0: tra theo từ đồng nghĩa không ra ("so sánh vùng" không ra ZCP vì bản ghi dùng "dải"). Bỏ dấu làm trùng từ ("dich" khớp cả "đích" lẫn "dịch"); truy vấn có dấu xếp hạng đúng. search_manual chỉ tìm được bằng từ khóa tiếng Anh nối AND. Chưa thử MCP trong một phiên Claude mới vì cần người dùng duyệt server.
- Tiếp theo: GĐ 7.0 – eval sớm 30–50 câu.


## S18 – 2026-12-08 – GĐ 7.0 Eval sớm

- Tạo 50_eval/eval_v0.json gồm 44 câu: 29 tiếng Việt (66%), 14 diễn đạt theo ý (32%). Nhóm: instruction 15, address 11, cross 8, manual 3, code 7. Mỗi câu có đáp án, nguồn doc_id + trang, facts và các check MCP literal/translated. Trang đáp án của các câu tra manual đã đối chiếu đoạn trích.
- Thêm tools/evaluate_eval.py: kiểm gold (id, vùng nhớ, doc_id, trang, tỉ lệ vi/paraphrase), chạy check qua mcp_server.call_tool, chấm câu trả lời end-to-end (--answers). Đã thử chấm câu đúng/sai mẫu và phân biệt được.
- Điểm cơ sở (tracking/eval_baseline.json), literal → assisted: tổng 82% → 93%; keyword 100%; paraphrase 43% → 79%; tiếng Việt 79% → 97%. search_manual trả 0 kết quả với mọi truy vấn tiếng Việt (A09, C06, M02). get_instruction trượt câu tiếng Anh diễn đạt theo ý (I06, I15) vì bản ghi chỉ có tên tiếng Việt, và trượt từ đồng nghĩa (I03 "vùng" so với "dải").
- Kết luận: CẦN GĐ 3.1. Ưu tiên: (1) bảng thuật ngữ Việt–Anh mở rộng truy vấn cho search_manual; (2) alias tiếng Anh/từ đồng nghĩa cho get_instruction. Chưa có điểm end-to-end vì chưa chạy model trả lời 44 câu.
- Tiếp theo: GĐ 3.1.


## S19 – 2026-12-08 – GĐ 3.1 Tìm kiếm bằng thuật ngữ tiếng Anh

- Chốt chính sách sử dụng: người dùng giao tiếp tiếng Việt, agent tra cứu bằng thuật ngữ tiếng Anh/mnemonic. Đã ghi vào Skill plc-programming. evaluate_eval.py lấy assisted làm chỉ số chính và giữ literal để tham khảo.
- Giao Codex CLI (0.174) viết tools/build_aliases.py và phần chấm alias trong mcp_server.get_instruction. Đầu ra 20_structured/instructions/aliases_en.json gồm 372/418 bản ghi (89%), mỗi alias trích từ tiêu đề và câu đầu của manual gốc tại đúng doc_id và trang nguồn. Không sinh tri thức bằng LLM và không sửa bản ghi lệnh.
- Rà soát: chạy lại trên library.db thật, kết quả trùng từng byte với bản Codex dựng từ chỉ mục tạm (sandbox không đọc được DB). Codex có thêm bảng đồng nghĩa nhỏ (clamp→limit…). Bỏ clamp thì I06 vẫn đạt. Thêm 15 câu tiếng Anh ngoài bộ eval: đạt 15/15 top-5. validate_knowledge PASS cho 3 nhóm.
- Eval (tracking/eval_s19.json): assisted 93% → 100%, literal 82% → 86%; paraphrase assisted 79% → 100%. Câu tiếng Việt nguyên văn vào search_manual vẫn ra 0 kết quả, nằm ngoài phạm vi theo chính sách. Không cần phương án embedding.
- Tiếp theo: GĐ 5.4 Siemens S7-1200/1500.


## S20 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 1

- Codex trích 56 bản ghi vào 20_structured/instructions/siemens_s7_1200/ từ S7-1200 System Manual V4.6 (2858fe1bb0a9, PDF tr.193–224): bit logic 18, timer 12, counter 3, so sánh 10, toán học 13. Có README nhóm, bảng đối chiếu 20_structured/crossref/instruction_equivalents.json (56 dòng IEC ↔ FX5 ↔ S7-1200, mọi id đều tồn tại) và 56 dòng instructions_done.csv (S20, source_checked).
- Sửa validate_knowledge.py: mnemonic bắt đầu bằng ký hiệu (=, <>, >=…) không cần \b đứng trước, chỉ cần không dính toán tử khác. Đã thử: ">" không khớp ">=". Năm nhóm cũ vẫn PASS. Nhờ vậy thêm được 6 phép so sánh ở tr.214.
- Rà soát: validator chạy trên repo thật đạt 56/56 PASS. Tự đối chiếu 6/56 (11%) với văn bản PDF (TONR, CTD, LIMIT, IN_RANGE, MOD, TOF): khớp kiểu dữ liệu, chân và ngữ nghĩa. Còn bỏ qua tiếp điểm NO/NC và cuộn thường/đảo vì chỉ là ký hiệu đồ họa LAD.
- Alias tiếng Anh 428/474. Eval vẫn assisted 100%. Điểm yếu: "retentive on-delay timer" chưa ra TONR ở top 3 vì manual gọi là "time accumulator". mcp_server list_sources đã cập nhật phạm vi Siemens.
- Tiếp theo: GĐ 5.4 gói 2 – S7-1200 chương 8.6–8.10 (move, conversion, program control, word logic, shift/rotate) từ tr.227.


## S21 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 2

- Codex trích 46 bản ghi từ 2858fe1bb0a9 tr.227–302 (chương 8.6–8.10): data_transfer 6, conversion 7, program_control 11, câu lệnh SCL 9, word_logic 9, shift 4. Nhóm siemens_s7_1200 có 102 bản ghi. README thêm mục Gói 2 và danh sách chưa trích (Serialize, SCATTER/GATHER, PEEK/POKE, Variant, Array, legacy, bảng chuyển đổi SCL 8.7.2, ENDIS_PW). Có thêm 25 dòng đối chiếu (tổng 81) và 46 dòng checklist S21.
- Rà soát: validator chạy trên repo thật đạt 102/102 PASS. Mọi id đối chiếu tồn tại, checklist không trùng và đủ mọi bản ghi. Tự đối chiếu 6/46 (13%) với PDF: SCALE_X, NORM_X, ROUND (10.5→10), UMOVE_BLK, SHR (N: USInt, UDInt), DECO đều khớp.
- Alias 474/520. Eval vẫn assisted 100%. Điểm yếu tra cứu: "block move uninterruptible" chưa ra UMOVE_BLK ở top 3; "jump to label" ra GOTO trước JMP.
- Tiếp theo: GĐ 5.4 gói 3 – vùng nhớ S7-1200 (I/Q/M/DB, địa chỉ, retentive).


## S22 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 3 (vùng nhớ)

- Codex tạo bảng vùng nhớ 20_structured/memory_maps/siemens_s7_1200_memory.json từ 2858fe1bb0a9 tr.25–28, 62–64, 81–95 và 528. Bảng có 6 region: I và Q mỗi vùng 0–1023 byte; I:P chỉ đọc; Q:P chỉ ghi; M 0–4095 cho 1211C/1212C và 0–8191 cho 1214C/1215C/1217C. System/clock memory, ngân sách retentive (14336 B từ V4.5, 10240 B với V4.x) và HSC ID1000–ID1020 ghi trong constraints. Bản tóm tắt tiếng Việt kèm đối chiếu FX3U/FX5U ở S22_SIEMENS_S7_1200_MEMORY_AREAS.md.
- Schema memory_map thêm trường tùy chọn `addressing` (suffix|byte_bit). mcp_server.map_address hiểu I0.0, %Q1.7, IW64, MD20, I0.3:P và DB5.DBX2.1, có kiểm tra bit 0–7 và tràn biên W/D, trả thêm `parsed`. Claude thêm gợi ý khi gõ `M100` cho S7 (cần M100.0/MB100). Có công cụ mới tools/validate_memory_map.py.
- Rà soát: validate_memory_map PASS 5/5 map. Hai cảnh báo 4095/8191 là biên suy ra từ dung lượng 4096/8192 byte. Đã tự đối chiếu với văn bản PDF 8 nhóm số liệu (dung lượng I/Q/M, retentive, bit system memory, tần số clock, kích thước timer/counter tr.28, quyền :P tr.89–90, HSC tr.528) và tất cả đều khớp. Đã thử lại 14 ca map_address, gồm ca hồi quy X17/D200/M100 của Mitsubishi. Eval assisted 100%, validate_knowledge siemens PASS 102/102. Kết quả kiểm tra ở tracking/s22_memory_map_validation.json.
- Không tạo region DB (manual không nêu dải số DB) hoặc L (chỉ truy cập symbolic: 16 KB cho cycle, 6 KB cho mỗi luồng interrupt). Manual cũng không nêu địa chỉ onboard mặc định theo CPU và thứ tự byte Word/DWord. Chưa thử trong TIA Portal hoặc trên PLC. Registry không đổi trạng thái, tài liệu vẫn INDEXED.
- Tiếp theo: gói 3b, khác biệt vùng nhớ S7-1500/S7-200 SMART, hoặc gói 4 tùy chọn (PID_Compact/Motion), theo GOAL_MAP.


## S23 – 2026-12-08 – GĐ 5.4 Siemens, gói 3b (vùng nhớ S7-200 SMART, khác biệt S7-1500)

- Codex tạo 20_structured/memory_maps/siemens_s7_200_smart_memory.json gồm 37 region, nguồn e01b21f7169d tr.20–21, 67–76, 137–138, 248, 358–360, 757–791, 865–893, 904–907. Nội dung: I/Q 0–31, PROFINET 128–1151 và I-Device 1152–1279 cho SR/ST; V theo model (8191/12287/16383/20479); M, S 0–31; L 0–63; AIW/AQW 0–110 tại byte chẵn, chỉ có trên SR/ST; các dải SM chỉ đọc và đọc/ghi; T theo loại và độ phân giải; C0–255; HC0–3 (CR) hoặc HC0–5 (SR/ST); AC0–3. Schema có thêm `addressing: element` ở cấp region. map_address nhận V/SM/S/L/AIW/AQW và T/C/HC/AC, lọc theo model.
- S7-1500 chỉ có Programming Guideline (fed04eaddbee), nên không tạo JSON. S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md ghi khác biệt định tính: BOOL theo byte, Little-Endian trong optimized block, global DB thay M, thứ tự tốc độ truy cập, retain (bảng 3-7). Claude bổ sung dung lượng retentive 1511/1513 88 kByte, 1515/1516 472 kByte, 1518 768 kByte (tr.64). File này có bảng đối chiếu SMART ↔ S7-1200 ↔ FX3U ↔ IEC.
- Rà soát: validate_memory_map PASS 6/6. Đã tự chạy 19 ca map_address, gồm ca hồi quy S7-1200/Mitsubishi. Đã đối chiếu với PDF: VB12281 ở bảng Retentive Ranges tr.138 lệch với VB12287 ở E.5 (chênh lệch trong chính manual, đã ghi lại); PROFINET I128.0–I1151.7 (tr.906); I ghi được vì chân OUT nhận IB/IW (tr.227); 3 ý S7-1500 (tr.14, 15, 64). Eval assisted 100%.
- Thử thêm hai luồng trích độc lập. OpenCode/AgentRouter khớp Codex ở mọi dải nhưng sai quyền truy cập I (ghi `read`). freellmapi lỗi 503/502/429, còn đầu ra gpt-oss-120b bị cắt và có khẳng định sai. Người dùng chốt chỉ dùng Codex.
- Tiếp theo: gói 4 tùy chọn (PID_Compact 8a53125452ab hoặc Motion S7-1500), hoặc chuyển sang GĐ 5.5 theo GOAL_MAP. S7-1500 cần bổ sung System Manual nếu muốn có bảng địa chỉ.


## S24 – 2026-12-08 – GĐ 5.4 Siemens, gói 4 (PID_Compact / PID_3Step / PID_Temp)

- Codex trích từ 8a53125452ab (PID Control Function Manual, tr.245–430) vào nhóm mới 20_structured/instructions/siemens_pid/: 3 bản ghi lệnh với 75 operand (PID_Compact V2/V3 21, PID_3Step V2 28, PID_Temp 26), gồm bảng State/Mode, ErrorAck/Reset/ActivateRecoverMode và ví dụ SCL + LD. Bỏ qua V1, static tag chi tiết, tuning qua TIA UI, PID basic functions và các hàm 11.5–11.12. Đã thêm 3 dòng S24 vào instructions_done.csv.
- Thư mục tri thức mới 20_structured/error_codes/siemens_pid/ gồm 57 mã ErrorBits: PID_Compact 16 (tr.277–279), PID_3Step 18 (tr.336–338), PID_Temp 23 (tr.422–424), tính cả mã 0000_0000 (info). validate_knowledge.py có thêm `--kind error_code`. MCP có thêm tool thứ 5 `get_error_code`, nhận 16#/0x/dạng có khoảng trắng và tách mã tổ hợp thành các bit thành phần.
- Rà soát: validate PASS cho 7 nhóm (5 nhóm lệnh cũ, siemens_pid lệnh và mã lỗi). So danh sách mã với bảng nguồn: 57/57, không thiếu, không thừa; các trang này không lẫn bảng Warning. Đối chiếu 6/54 mã khác 0 (11%) và 9 chân Input của PID_Compact với tr.261: khớp. Thử get_error_code: một mã, tổ hợp 0003, mã chung 0001 trả 3 khối, mã 2000 chỉ PID_3Step, mã không tồn tại có gợi ý. Alias 477/523; eval assisted 100%.
- Không thêm dòng đối chiếu chéo PID vì nhóm IEC/FX5 chưa có bản ghi PID. Ví dụ SCL/LD chưa biên dịch trong TIA Portal.
- Tiếp theo: GĐ 5.4 còn gói tùy chọn (PID basic functions, hàm 11.5–11.12, Motion S7-1500), hoặc chuyển sang GĐ 5.5 theo GOAL_MAP.


## S25 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 1

- Codex trích 60 lệnh từ 8d9225e42bea (VC Series Micro-PLC Programming Manual) tr.70–107 vào nhóm mới 20_structured/instructions/veichi_vc/. Theo mục: contact logic 26, main control 2, SFC 5, timer 4, counter 3, program flow 12, data transmission 8 (tới XCH, mục 6.2.8). Manual chỉ có IL và LD nên ví dụ ghi IL nguyên văn và LD. Thêm 60 dòng S25 vào instructions_done.csv. instruction_equivalents.json được cập nhật 23 dòng và thêm 24 dòng, tổng 105.
- Rà soát: validate PASS cho 7 nhóm. Codex không sửa tools/. Tự đối chiếu 6/60 bản ghi với PDF: TON (dừng ở 32.767, chỉ dùng trong main program), TONR (giữ giá trị khi OFF), CTU (C0–C199), FOR, CJ (nhãn 0–127), BMOV. Tất cả khớp. Cả 261 id đối chiếu chéo đều tồn tại. Alias 537/583. Eval assisted 100%.
- Giới hạn: bảng "Applicable soft element" có ô gộp nên danh sách soft element của một số operand có thể chưa đủ; bản ghi đã ghi chú việc này. Time base của T sẽ làm ở gói 2 (bảng soft element). Điểm yếu tra cứu: "retentive timer" lọc theo VC chưa ra TONR trong top 3. Claude cập nhật câu not_covered_yet trong mcp_server.
- Tiếp theo: GĐ 5.5 gói 2, bảng soft element VC (chương 3 tr.47–58), sau đó gói 3 với lệnh từ DXCH (tr.107) và 6.3 số học.


## S26 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 2 (bảng soft element)

- Codex tạo 20_structured/memory_maps/veichi_vc_devices.json (addressing suffix, 33 region) từ 8d9225e42bea tr.25, 31, 48–58, 341–342, 357–358. X/Y bát phân: VC1S X0–X47/Y0–Y27, VC1 X0–X177/Y0–Y177. M0–2047, LM0–63, SM0–511 (tách nhóm), S0–19/S20–1023, T0–209 100 ms/T210–251 10 ms/T252–255 1 ms, C0–199 16 bit/C200–235 32 bit/C236–255 (VC1S) hoặc C236–263 (VC1) high-speed, D0–7999, V0–63, Z0–15, SD0–511 (tách nhóm). Retention M/S/C/D là configurable (System block), T nonretentive trên VC1S/VC1. Không tạo R (VC1S ghi "/") và VC2/3/5 (Planning). Thêm S26_VEICHI_VC_SOFT_ELEMENTS.md, gồm bảng đối chiếu Veichi ↔ FX3U ↔ S7-200 SMART ↔ S7-1200. mcp_server: map_address lọc theo model VC1S/VC1 cho map suffix; cập nhật not_covered_yet. Kết quả thử nằm trong tracking/s26_memory_map_validation.json (39 ca).
- Rà soát: validate_memory_map PASS 7/7. Đã tự chạy 14 ca map_address: X47/X50 VC1S, X8 (lỗi radix), T209/T210/T252, C236/C263 VC1, C263 VC1S (rỗng), R0 (rỗng), và hồi quy X17/I0.0/VD100/T37. Đối chiếu PDF tr.48–49, 51–52: dải X/Y, các nhóm T/C, ghi chú "power outage for VC2/3/5 only" của T. Tất cả khớp.
- Chênh lệch trong manual, đã ghi lại: VC1S ghi 36 inputs nhưng dải X0–X47 có 40 địa chỉ. VC1 ghi C0–C255 ở tr.25 nhưng C0–C263 ở tr.49, map dùng C263. VC3 SD0–SD1024 trong cột Planning.
- Tiếp theo: GĐ 5.5 gói 3, lệnh từ DXCH (6.2.9, tr.107) và 6.3 số học (tr.111–120).


## S27 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 3 (DXCH → DEG)

- Codex trích 46 lệnh từ 8d9225e42bea tr.107–130 vào 20_structured/instructions/veichi_vc/, gồm 6.2.9–6.2.14 (DXCH, PUSH, FIFO, LIFO, WSFR, WSFL: 6 lệnh), 6.3 số nguyên ADD→DSUM (20) và 6.4 số thực RADD→DEG (20). Nhóm có 106 bản ghi. Thêm 46 dòng S27 vào instructions_done.csv. instruction_equivalents.json tăng lên 143 dòng. Kết quả nằm trong tracking/s27_review_sample.json.
- Rà soát: validate PASS cho 7 nhóm lệnh, mọi id crossref tồn tại. Tự đối chiếu 6/46 bản ghi với PDF: ADD (SM81/80/82, tr.111), DIV (D chứa thương và dư, tr.113), SQT, FIFO (SM80 khi D1=0, tr.108–109), SIN (radian, tr.124), DMUL (tr.116). Tất cả khớp. Alias 583/629, eval assisted 100%.
- Lỗi in trong manual, ghi trong constraints, không tự sửa: SQT ghi "S ≥ 0 báo lỗi" và gọi SM82 là Carry; DIV ghi "S2 ≠ 0 báo lỗi"; DMUL ví dụ 83000×2000=1660000000 (đúng ra là 166000000). Theo Codex, SUM, TAN, POWER và RMUL còn không nhất quán về cờ hoặc ví dụ; LN/LOG thiếu miền xác định. Phần dư DIV nằm ở D+1 là suy từ câu "D includes two units".
- Codex chạy validator không kèm --no-report nên ghi đè tracking/knowledge_validation_*.json. Đây là báo cáo validator tự sinh, Claude chạy lại cũng sinh ra; không ảnh hưởng dữ liệu.
- Tiếp theo: GĐ 5.5 gói 4, từ 6.5 Value conversion (tr.130), rồi 6.6 logic word và 6.7 dịch/xoay bit.


## S28 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 4 (DTI → EROMWR)

- Codex trích 47 lệnh từ 8d9225e42bea tr.130–158: 6.5.1–6.5.17 chuyển đổi kiểu (DTI → ITA, 17), 6.6 logic theo word (8), 6.7 dịch/xoay bit (14), 6.8.1–6.8.8 ngoại vi (FROM, DFROM, TO, DTO, VRRD, REFF, REF, EROMWR). Nhóm có 153 bản ghi. Thêm 47 dòng S28 vào instructions_done.csv. instruction_equivalents.json có 182 dòng. Kết quả nằm trong tracking/s28_review_sample.json. Manual còn ATI/LCNV/RLCNV (6.5.18–20) và PR/TKY nằm ngoài danh sách mục lục đã giao, để sang gói sau.
- Codex làm xong mọi file và kiểm tra, nhưng mất kết nối khi viết báo cáo cuối ("ChatGPT response DOM disappeared"), nên s28_codex_out.md rỗng. Claude kiểm tra lại đầu ra trên repo: đủ.
- Rà soát: validate PASS cho 7 nhóm (--no-report), mọi id crossref tồn tại. Tự đối chiếu 9/47 bản ghi với PDF: DTI (operand error ngoài ±32768), INT/DINT (làm tròn → borrow, tràn → SM81, lỗi in "long integer" và thiếu dấu âm đã ghi chú), BCD (>9999), DBCD (>99999999), SEG (>15), ASC (SM85), SHL, FROM (chỉ VC2/3/5, tr.154). Tất cả khớp. Eval assisted 100%.
- Thử chạy song song luồng Codex thứ 2 ở chế độ read-only để rà chéo 10 bản ghi S27. Chạy được, không sửa file. Kết quả: 0 sai, 5 bản ghi thiếu số hiệu cờ (WSFR, DSUM, RSQT, POWER, DEG); thêm mâu thuẫn của manual ở DSUM (0≤S2≤255 báo lỗi), POWER (Zero và Carry cùng SM81), WSFR (X0/M0). Việc bổ sung đã ghi vào GOAL_MAP.
- Tiếp theo: GĐ 5.5 gói 5 (ATI/LCNV/RLCNV, PR/TKY, 6.9 RTC trở đi) và sửa nhỏ 5 bản ghi S27.


## S29 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 5 (3 luồng Codex song song)

- Theo yêu cầu người dùng, chạy 3 luồng Codex ghi song song, phạm vi không chồng nhau. Mỗi luồng chỉ tạo JSON của phần mình, còn checklist, crossref, README và review ghi vào tracking/_parallel/; Claude gộp sau rồi xóa thư mục tạm. A: ATI/LCNV/RLCNV, PR/TKY, 6.9 RTC, 6.10 high-speed I/O, 6.11 control calculation (34 lệnh, tr.137–197). B: 6.12–6.16, gồm communication, check, enhanced bit, word contact và comparison contact (35 lệnh, tr.197–223). C: 6.17–6.23, gồm bulk data, datasheet, string, file register, positioning, data processing, RND/DUTY (42 lệnh, tr.223–263). Tổng 111 lệnh, nhóm có 264 bản ghi, phủ hết chương 5–6.
- Gộp: thêm 111 dòng S29 vào instructions_done.csv. Crossref thêm 101 dòng (tổng 283); 7 dòng cũ (eq/ne/gt/lt/ge/le/limit) được thêm id Veichi, id phụ đặt ở trường veichi_vc_related. Ba file trùng tên LD/AND/OR của 6.16 được đổi thành veichi_vc_ld_cmp/and_cmp/or_cmp. Review gộp ở tracking/s29_review_sample.json.
- Rà soát: validate PASS 7 nhóm, mọi id crossref tồn tại. Tự đối chiếu 12/111 bản ghi với PDF: TRD (SD60–66), PID, ATI, CRC16 (16#FFFF), LD so sánh, RND (SM270), DUTY (SM/SD430–434), LIMIT (VC3/VC5), HOUR, BKADD, PLSY (VC1S VC1 VC2 VC3), STRLEN. Tất cả khớp. Alias 741/787, eval assisted 100%.
- Lỗi in manual được ghi trong constraints, ví dụ LIMIT "S1<=S3<=S2, D=S2" trái với ví dụ, RND cờ SM270 thay vì SM80, DRVA mâu thuẫn absolute/relative, IL thiếu toán hạng ở LD>. Có 13+5 lệnh không có ví dụ IL đọc được từ văn bản trích (PR, DHSPI, ABSD, DABSD, ALT…). Nhiều lệnh chỉ áp dụng cho VC2/VC3/VC5; đọc Applicable model trước khi dùng cho VC1S/VC1.
- Tiếp theo: sửa nhỏ 5 bản ghi S27 (số hiệu cờ). Sau đó chọn giữa mã lỗi VC (phụ lục) và chuyển sang hãng/giai đoạn kế tiếp theo GOAL_MAP.


## S30 – 2026-12-08 – GĐ 5.5 chốt + 5.7/5.8/5.9 gói 1 (5 luồng Codex song song)

- Theo yêu cầu người dùng, chạy 5 luồng Codex ghi song song. Mỗi luồng chỉ ghi thư mục riêng, phần chung để ở tracking/_parallel/. Claude rà soát, gộp, rồi xóa thư mục tạm. Prompt ở scratchpad (không lưu repo).
  - A Veichi: sửa 5 bản ghi S27 (WSFR, DSUM, RSQT, POWER, DEG) và tạo 65 mã lỗi VC ở error_codes/veichi_vc/. Chốt 5.5.
  - B Omron: bảng vùng nhớ CP1H/CP1L memory_maps/omron_cp1_memory.json (54e35e85ab3a, 14 region) và S30_OMRON_CP1_MEMORY_AREAS.md. Sửa mcp_server map_address cho địa chỉ Omron và validate_memory_map.py. 49 ca thử PASS.
  - C: 56 lệnh Omron CP1E (a06e9257be1d tr.41–68).
  - D: 58 lệnh Panasonic FP0R (cf83f16babc5 tr.38–185).
  - E: 50 IBox AutomationDirect DL405 (a2e86730511d tr.10–119), hình nguồn ở automationdirect_dl405/figures/.
- Inovance (5.6) không làm được: kho chỉ có 2 hướng dẫn phần cứng, 77 trang. Luồng 2 chuyển sang vùng nhớ Omron.
- Claude sửa sau khi gộp:
  - validate_knowledge.py nhận mnemonic kết thúc bằng ký hiệu (ST/, OR↑). Sau đó đưa 11 bản draft Panasonic vào nhóm (bảng thiết bị tr.45 khớp lớp chữ PDF).
  - get_instruction ưu tiên khớp nguyên văn ký hiệu (ST↑ ≠ ST, LD>= chỉ trả LD>=).
  - AD: thêm đơn vị 0.01 s cho ONDTMR/OFFDTMR, xóa footer trang lẫn vào mô tả 5 bản ghi.
  - Cập nhật not_covered_yet và crossref trong list_sources.
- Gộp: 164 dòng S30 vào instructions_done.csv (tổng 951). Crossref cập nhật 24 dòng (vẫn 283 dòng), thêm cột omron_cp1e/panasonic_fp0r/automationdirect_dl405, mọi id tồn tại. Review gộp ở tracking/s30_review_sample.json.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi; memory map 8/8 PASS (2 cảnh báo S7-1200 có từ trước).
  - Đối chiếu nguồn: Veichi mã lỗi đủ 37 + 19 mã, nội dung mã 64. CP1E !LD/@LD/%LD (tr.43), KEEP, DIFU. Omron DM theo model (tr.122). FP0R TML/TMR/TMX/TMY (tr.72) và ST↑ (tr.45). AD ONDTMR (tr.24). Thử MCP: map_address CIO 0.00/W5.03/D32767/A500.12/T0000 và hồi quy FX3U/S7/VC; get_error_code 69 VC.
  - Alias 905/951. Eval assisted 100%, literal 86% (baseline 82%).
- Mâu thuẫn manual được ghi trong constraints:
  - CP1E: DIFU ví dụ tr.62 ngược chiều cạnh; KEEP TR tr.56/57.
  - CP1L L: DM trực tiếp D32000 nhưng gián tiếp @D30000 (tr.122).
  - Veichi: POWER Zero/Carry cùng SM81.
  - AD: ECEMAIL/NETCFG/SQUAREB…
- Tiếp theo: Omron gói 2 (SETB/RSTB tr.69 trở đi + vùng nhớ CP1E), Panasonic gói 2 (9.3+, chương 5–8, 10), AD gói 2 (CTRIO tr.120), hoặc GĐ 6 mẫu code. Inovance cần tải thêm manual.


## S31 – 2026-12-08 – GĐ 5.7/5.8/5.9 gói 2 (5 luồng Codex song song)

- Phân luồng:
  - A: Omron CP1E tr.69–126, 51 lệnh (SETB/RSTB, sequence control, timer/counter, so sánh bằng). Dừng ở ranh giới họ toán tử.
  - B: Omron CP1E tr.144–188, 57 lệnh (data movement, data shift, ++/--).
  - C: Panasonic FP0R, 56 lệnh (chương 5–8, so sánh 9.3–9.9).
  - D: bảng vùng nhớ FP0R (37 region) và S31_PANASONIC_FP0R_MEMORY_AREAS.md. Sửa mcp_server map_address cho bit hex (R10F) và lọc theo model C10/C14/C16/C32/T32/F32.
  - E: AutomationDirect DL405, 50 IBox tr.120–240 (hết manual), 153 hình trong figures/.
  - Tổng +214 lệnh, checklist 1165 dòng. Nhóm hiện có: omron_cp1e 164, panasonic_fp0r 114, automationdirect_dl405 100.
- Claude sửa khi gộp:
  - validate_knowledge.py nhận tiếp điểm so sánh viết "LD =S" hoặc dạng gộp "LD/AND/OR =SL" (W483 không có chuỗi AND=SL nguyên văn).
  - Lỗi mã hóa của Codex thay dấu "–" bằng "?": sửa 74 file (CP1E và map FP0R). Ví dụ 0000?FFFF → 0000–FFFF, OFF?ON?OFF → OFF→ON→OFF, SV?0 → SV→0.
  - Crossref: gộp lại chỉ phần ghi chú thêm mới để tránh lặp; MOVER đưa vào automationdirect_dl405_related.
  - Gộp README addendum (đã sửa "?") và cập nhật not_covered_yet.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi. Memory map 9/9 PASS.
  - Đối chiếu nguồn:
    - CP1E: XFER N 0000–FFFF (tr.144+); TIM/TIMX SV #0000–#9999 / &0–&65535, đơn vị 100 ms, N 0–255.
    - FP0R: bảng thiết bị STD= khớp toạ độ dấu ● trong PDF tr.188; DT0–12314 / DT0–32764 / DT90000–90439 và hold mặc định 1008/WR248 (tr.890–891).
    - DL405: SCALEB (DS6 only, tr.190).
  - map_address: R10F, DT90000 C32, DT12314 và DT12315 (ngoài dải) C10; hồi quy FX3U/CP1H/VC1S/S7 vẫn đúng.
  - Alias 1102/1165. Eval assisted 100%, literal 86%.
- Mâu thuẫn manual được ghi trong constraints: CP1E timer khi mất điện (bảng vs tr.103) và jump/interlock; FP0R ICTL (INT0–13 vs 0–7), T32 hold khi hết pin, DT90439/90443; DL405 CTRIO/CTRVELO…
- Tiếp theo:
  - Omron gói 3: so sánh tr.127–143, tr.189–220, conversion. Panasonic gói 3: chương 10–11.
  - Bảng vùng nhớ CP1E. AD cần DL405 User Manual cho lệnh cơ bản/V-memory. Hoặc GĐ 6.


## S32 – 2026-12-09 – GĐ 5.7/5.8 gói 3 (5 luồng Codex song song)

- Phân luồng:
  - A: Omron CP1E, 60 biến thể tiếp điểm so sánh <>, <, <=, >, >= (tr.124–126, mã 305–328). Cùng 12 biến thể "=" của S31 là đủ 72 biến thể.
  - B: Omron CP1E, 58 lệnh: so sánh thời gian =DT…>=DT (18), CMP/CPS/TCMP/ZCP… (12) tr.127–143; ++B/++BL/--B/--BL (8) tr.189–193; cộng (16) và trừ nhị phân không carry (4) tr.194–205. Dừng ở -C/-CL tr.206.
  - C: Omron CP1E, 38 lệnh conversion/logic/special math tr.221–264 (19 lệnh cơ sở + 19 biến thể @).
  - D: Panasonic FP0R chương 10 Transfer, 18 lệnh (đủ chương) tr.201–244.
  - E: Panasonic FP0R chương 11–12, 34 lệnh tr.245–318, có 34 hình LD trong figures/.
  - Tổng +208 lệnh, checklist 1373 dòng. omron_cp1e 320, panasonic_fp0r 166.
- Không làm vùng nhớ CP1E vì kho không có W480 (CP1E Software User's Manual).
- Claude sửa khi gộp:
  - validate_knowledge.py nhận tiếp điểm so sánh ở dạng tiêu đề "LD, AND,<br>OR+=DT" và tên toán tử trần ("=DT, <>DT…") khi hậu tố có ít nhất 2 chữ cái (DT, SL). Hồi quy 10 nhóm vẫn PASS.
  - Sửa lỗi "?" còn sót từ S31 trong crossref (pp.89–90). Lần này Codex không sinh lỗi "?" mới.
  - Crossref: 286 dòng (+3 mới, 30 dòng bổ sung id/ghi chú), mọi id tồn tại, không xung đột. Gộp README addendum và cập nhật not_covered_yet. Review gộp ở tracking/s32_review_sample.json.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi.
  - Đối chiếu 21/208 bản ghi ngẫu nhiên với lớp chữ PDF: function code/số F có mặt ở trang nguồn và bảng phụ lục. Ví dụ <> 305–308, < 310–313, >= 325–328; =DT 341, >=DT 346; CPSL 115, TCMP 085, DMPX 077, BINL 058, NEG 160, ASC 086, APR 069, --B 596; FP0R F22/F25/F32. Bản ghi @ trỏ cả tr.38 và trang lệnh gốc.
  - Alias 1233/1373. Eval assisted 100%, literal 86%, paraphrase 57%.
- Mâu thuẫn manual được ghi trong constraints:
  - CP1E: A351/A352 trong ví dụ so sánh thời gian, !CPSL, ZCP signed/unsigned, MLPX/DMPX control word, APR. Không có TST/TSTN trong W483.
  - FP0R: F6 DGT H130, F7 MV2 đích, P13 PICWT tên khác hình, F16 steps, F32/F33 và F52/F53 lưu dư ở DT90015/90016.
- Tiếp theo: Omron tr.206–220 (trừ có carry/BCD, nhân, chia) và số thực tr.265+; Panasonic chương 13 tr.319+. Hoặc GĐ 6.


## S33 – 2026-12-09 – GĐ 6.1 mẫu code cơ bản

- Người dùng chọn chuyển sang GĐ 6 (5.7/5.8 còn tiếp: Omron tr.206+, Panasonic chương 13+). Claude tự làm, không dùng Codex.
- 6 mẫu trong 30_templates/G01_basic/. Mỗi mẫu có program.ladder.json (nguồn chuẩn) và các file export: program.st (CODESYS), program.fx3u.il, program.plcopen.xml, siemens_lad.md. Kèm testcases.json và README (I/O, hoạt động, rung, an toàn, nguồn).
  - motor_start_stop: tự giữ, StopOK/OverloadOK ưu tiên, đèn chạy và đèn quá tải.
  - forward_reverse: khoá chéo KM, nhấn hai nút cùng lúc thì không chạy, IdleTimer 1 s trước khi đổi chiều.
  - star_delta: sao 5 s → hở 200 ms → tam giác, khoá chéo hai phía. Thiết kế nội bộ vì kho không có tài liệu sao-tam giác.
  - jog_run: jog huỷ tự giữ.
  - latch_set_reset: RST đặt sau SET nên reset ưu tiên.
  - blink: hai TON 0,5 s, dùng bit CycleDone vì profile không cho đọc Q trước khi gọi FB.
- Công cụ:
  - tools/evaluate_templates.py: validate Ladder-IR, export ổn định, liên kết XML, trang nguồn. Chạy test case từng scan trên mô hình ST và IL; hai mô hình phải khớp mọi biến mọi scan, kiểm tra bất biến (vd NOT (KM_Star AND KM_Delta)). Báo cáo ở tracking/template_validation.json.
  - evaluate_ladder_xml.ps1 nhận -Folder/-Expected/-ReportPath; mặc định giữ hành vi GĐ 4.
- Kết quả:
  - 92 kiểm tra đạt, 6/6 XML qua XSD PLCopen TC6 2.01 (tracking/template_xml_validation.json). evaluate_ladder.py GĐ 4 vẫn 107 đạt.
  - Kiểm thử đột biến 9 lỗi, bắt được 7. Hai lỗi lọt là bỏ tiếp điểm khoá chéo KM ở forward_reverse và star_delta, vì điều kiện timer đã chặn trước. Đã ghi trong README; khoá chéo được giữ làm lớp bảo vệ thứ hai.
- Nguồn: 42ccf0ec3a21 tr.96–103 (timer, ví dụ flicker), tr.185–193 (tiếp điểm/coil), tr.216–217 (SET/RST); 16bc81d5945a tr.187 và 9a2f5b0ba897 tr.217 (khoá chéo ngoài); 22256a8f4e25 tr.770–771 (mạch đảo chiều).
- Giới hạn: mức software_checked. Chưa nhập/biên dịch trong GX Works, CODESYS, TIA và chưa chạy PLC thật. Chỉ có ánh xạ FX3U; FX5/Siemens dùng tag theo dự án. Khoảng hở sao-tam giác bị giới hạn bội số 100 ms.
- Tiếp theo: GĐ 6.2 (timer/counter ứng dụng, đèn giao thông, đếm sản phẩm; cần CTU). Hoặc quay lại GĐ 5 (Omron tr.206+, Panasonic chương 13+). GĐ 8.1 get_template làm sau khi có thêm mẫu.



## S34 – 2026-12-09 – GĐ 6.2 mẫu timer/counter (5 luồng Codex)

- Người dùng yêu cầu dùng 5 luồng Codex. Mỗi luồng 2 mẫu, chỉ ghi thư mục mẫu riêng và tracking/_parallel/<luồng>/. Claude gộp, chạy lại kiểm tra, đối chiếu nguồn rồi xoá _parallel.
  - Luồng A lần 1 từ chối (cho rằng đèn giao thông cần giới hạn ở mô phỏng); thêm bối cảnh học tập/sa bàn vào prompt. B, C và A lần 2 rớt kết nối, chạy lại thì xong.
- 10 mẫu trong 30_templates/G02_timer_counter/: traffic_light, traffic_crossroad (toàn đỏ 1 s, không làm nhấp nháy vàng ban đêm), product_counter (CTU K10, ResetPB), box_pallet_counter (K6 × K4, BoxFull một scan), off_delay_fan (TOF dựng bằng TON 30 s), one_shot_toggle (cạnh bằng bit nhớ scan trước), sequential_start, sequential_stop (5 s mỗi bước), jam_watchdog (8 s, Ack có điều kiện), interval_lubrication (60 s / 5 s, PressureOK).
- Công cụ: evaluate_templates.py thêm --only và --no-report (cho luồng song song).
- Kết quả:
  - evaluate_templates.py G02: 226 kiểm tra đạt; toàn bộ G01+G02: 318 kiểm tra, 16 mẫu. XSD 10/10 (tracking/template_xml_validation_g02.json).
  - Đột biến do Codex thử: 27/27 bị test bắt.
  - Claude đối chiếu 12 trang nguồn với văn bản PDF: đúng (42ccf0ec3a21 tr.213 PLS/PLF, 413 ALT, 782 ví dụ khởi động/dừng tuần tự; 31932c6bc71b tr.158 PLS, 1378 R_TRIG, 1393 TON, 1395 TOF; 2858fe1bb0a9 tr.201/206 timer, 210 counter; 63b123cc9026 tr.38/40 IEC).
  - templates_done.csv thêm 10 dòng g02_*. Review luồng: tracking/s34_review_sample.json.
- Điểm cần người duyệt: quạt off_delay_fan tự chạy lại khi bảo vệ hồi phục mà Heater còn bật; one_shot_toggle chưa lọc dội; sequential_start cho băng tải phía sau tiếp tục chạy khi băng tải phía trước quá tải; TON đạt Q ở scan P/100+1 trong mô hình.
- Giới hạn: software_checked, chỉ ánh xạ FX3U, chưa IDE/PLC thật. Đèn giao thông chỉ cho học tập/sa bàn.
- Tiếp theo: GĐ 6.3 tuần tự (state machine, trộn bồn, máy rửa). Hoặc GĐ 8.1 get_template khi đã có 16 mẫu.


## S35 – 2026-12-09 – GĐ 6.3 mẫu tuần tự (4 luồng Codex)

- Đầu phiên: ingest đăng ký 1 tài liệu mới `00_raw/04_OMRON/SYSMAC CP Series CP1E CPU Unit Software USER'S MANUAL.pdf` (NEW, chưa extract/classify/index; nhiều khả năng là W480 cho bảng vùng nhớ CP1E). Registry còn 1 dòng mất file: 20_TEXTBOOKS/Lessons_In_Industrial_Instrumentation.pdf – chờ người dùng xác nhận.
- Người dùng yêu cầu 4 luồng Codex, mỗi luồng 2 mẫu trong `30_templates/G03_sequence/`. Luồng A xong hẳn; B, C, D bị dừng vì hết hạn mức Codex ở cuối việc. B, C đã ghi đủ bàn giao; D thiếu notes/readme_rows – Claude chạy script kiểm tra của D (PASS, 9/9 đột biến) và viết phần còn thiếu.
- 8 mẫu: step_sequence (Idle→S1..S4, CycleMode, timeout 10 s), selective_branch (rẽ nhánh chọn lọc A/B, chốt lựa chọn khi chuyển bước), tank_mixing, tank_heat_mix (Heater ⇒ LevelMid AND Mixer), washing_machine (thuận/nghịch 3 vòng CTU K3, DoorLock), car_wash (cổng 4 hành trình), pneumatic_sequence (A+ B+ B− A−, van 2 cuộn), drilling_station (kẹp/khoan/dwell/nâng, mất kẹp thì nâng phục hồi, CTU K3).
- Bước dựng bằng bit one-hot SET/RST; README mỗi mẫu có mục ánh xạ sang FX3U STL, FX5 SFC, S7-1500 GRAPH, CODESYS SFC.
- Kết quả: evaluate_templates G03 332 kiểm tra đạt; toàn bộ 24 mẫu 650 đạt; evaluate_ladder GĐ4 107 đạt; XSD 8/8 (tracking/template_xml_validation_g03.json). Đột biến do Codex thử: A 6/6, B và C mỗi luồng 8/8, D 9/9 – tất cả bị test bắt. Export ổn định.
- Claude đối chiếu 9/16 nhóm trang nguồn với văn bản PDF: 42ccf0ec3a21 tr.106, 760–762, 764, 766, 773–774, 790–791; 63b123cc9026 tr.4; fed04eaddbee tr.11; 51d7829ad405 tr.7 – khớp.
- templates_done.csv +8 dòng g03_*. Review: tracking/s35_review_sample.json (kèm notes từng luồng). Đã xoá tracking/_parallel.
- Điểm cần người duyệt: Stop dừng ngay (không tự hoàn tất/về gốc) ở mẫu khí nén/khoan/rửa xe – cần quy trình homing riêng; bồn không tự xả khi Stop; Start giữ TRUE lúc cấp nguồn được xem là cạnh; one-hot chỉ đảm bảo ở cuối scan; khoá chéo dự phòng chưa kiểm được bằng đột biến vì one-hot che lỗi (đề xuất fault-injection cho evaluate_templates).
- Giới hạn: software_checked, chỉ ánh xạ FX3U, chưa IDE/PLC thật. Máy giặt/rửa xe/trạm khoan là ví dụ học tập.
- Ghi chú công cụ: PowerShell máy này chặn script, chạy XSD bằng `powershell -ExecutionPolicy Bypass -File ...`. Codex có giới hạn sử dụng – 4 luồng có thể chạm hạn mức giữa chừng.
- Tiếp theo: GĐ 6.4 Analog (cần mở rộng Ladder-IR: so sánh/số học/MOV) hoặc vùng nhớ CP1E sau khi extract tài liệu mới.
- Bổ sung S35 (sau khi Codex khôi phục hạn mức): Codex rà soát chỉ đọc luồng D. Sửa lỗi drilling_station mất chi tiết khi nâng phục hồi vẫn nâng (Abort thêm StepRecover AND NOT PartPresent); sửa giữ Reset khi đang chạy làm treo bước (Enabled bỏ NOT ResetPB, Go1 thêm NOT ResetPB) ở drilling_station và pneumatic_sequence; khôi phục README nhóm G03 bị rỗng do lỗi script gộp. Thêm 4 case hồi quy; đã xác nhận các case này bắt được logic cũ. Còn mở: vài case biên trong phục hồi/CountResetPB (xem s35_review_sample.json).


## S36 – 2026-12-09 – Mở rộng Ladder-IR analog_v1 (chuẩn bị GĐ 6.4)

- Luồng Codex INFRA: profile analog_v1, schema 1.1. ladder_ir.py có validator, bốn exporter (ST CODESYS, FX3U IL, PLCopen XML, mô tả Siemens). evaluate_ladder/evaluate_templates có mô hình scan số. Thêm ANALOG_V1_NOTES.md và 3 ví dụ conformance analog_scale_int, analog_compare_alarm, analog_real_math. core_scan_v1 giữ nguyên: 108/108 file export cũ giống từng byte.
- Phiên bị tắt giữa chừng sau khi INFRA xong. Phần khép phiên làm lại bằng 4 luồng rà soát. GPT-6 Pro hỏng khi nén ngữ cảnh và hết lưu lượng; chuyển sang GPT-6 Sol xhigh. Gặp giới hạn 5 lượt trình duyệt cùng lúc của cầu nối.
  - A1/A2/B: đối chiếu 42ccf0ec3a21 tr.90–95, 133–134, 158–160, 251–282, 338–339, 489, 492, 507–510, 519–520, 656–657, 663–665, 827, 867 và 2858fe1bb0a9 tr.92, 268–269. Không có sai lệch chắc chắn.
  - C: audit 64 kiểm tra, 61 đạt, 3 lỗi. D: ghi lại báo cáo, XSD 30/30.
- Claude sửa 3 lỗi:
  - Mô hình ST đặt tên hằng `__literal_N` có thể che biến cùng tên. Nay tự tránh trùng.
  - Hơn 226 so sánh REAL trong một rung làm hết bit M tạm. Validator nay từ chối, đã ghi giới hạn vào SPEC/NOTES.
  - ST và IL dùng chung quotient(), nên lỗi chia DINT lớn không bị phát hiện. Thêm oracle Fraction và expect DQuot cho ±2^31/−3. Đã xác nhận đột biến cũ nay bị bắt.
- Kết quả: evaluate_ladder 151 đạt, G01–G03 654 đạt / 24 mẫu, analog conformance 52 đạt. XSD 6 + 6 + 10 + 8. Không có lỗi mã hoá.
- Claude đối chiếu 42ccf0ec3a21 tr.90, 91, 280, 489, 519, 520, 663, 867 với PDF: khớp.
- Còn mở: truncate/rounded INT/DINT (tr.519–520 mâu thuẫn), biên DINT bảo thủ, bit DECMP/LIMIT do mất bố cục bảng, D7000+ không được là file register. Mức software_checked, chưa IDE/PLC.
- Review: tracking/s36_review_sample.json (gộp notes INFRA và báo cáo các luồng). Đã xoá tracking/_parallel.
- Tiếp theo: GĐ 6.4 viết mẫu analog (scale 4–20 mA, lọc, ngưỡng có trễ, PID) theo ANALOG_V1_NOTES. Hoặc extract tài liệu Omron CP1E mới.


## S37 – 2026-12-09 – GĐ 6.4 mẫu analog (5 luồng Codex)

- Đầu phiên: `60_index/library.db` không có trên máy, dựng lại bằng `index_library.py --session S37 --rebuild` (514 tài liệu, 65.680 đoạn). Người dùng chọn giữ dòng registry Lessons_In_Industrial_Instrumentation.pdf (PDF không còn, text 22256a8f4e25 vẫn dùng được).
- 5 luồng Codex (GPT-6 Sol xhigh qua cầu nối, khởi động cách nhau 15 s vì giới hạn 5 lượt trình duyệt). C, D, E bị ngắt ở bước trả lời cuối do 600 s không phản hồi, nhưng đã ghi đủ file bàn giao.
- 9 mẫu trong 30_templates/G04_analog/ (profile analog_v1):
  - A: scale_4_20ma (FX5 board 0..3200 → 0..10 bar, ngoài dải giữ giá trị cuối), scale_int_permille (DINT 0..1000, chặn chia 0).
  - B: low_pass_filter (IIR, Ts 300 ms), moving_average_4 (4 REAL dịch, Ready qua CTU).
  - C: threshold_alarm_hysteresis (trễ 2 s, deadband, Ack, đèn chớp), high_high_trip (Trip tự giữ, Reset khi đã dưới ngưỡng trừ trễ).
  - D: level_onoff_control (bơm theo mức, Auto/Manual, DryRun/Overload), temperature_onoff (SP ± Band/2, kẹp SP, quá nhiệt tự giữ).
  - E: pi_controller (PI rời rạc, kẹp I, Manual tracking, Ts 200 ms; so sánh FNC88 và PID_Compact).
- Kết quả Claude chạy lại: validate 9/9; evaluate_templates G04 163 đạt, toàn bộ G01–G04 817 đạt / 33 mẫu; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g04.json); export lại 9/9 giống từng byte; đột biến 55/55 bị bắt (A 10, B 10, C 13, D 15, E 7). Không có lỗi mã hoá.
- Claude đối chiếu nguồn: 0c230f03bb59 tr.98, 42ccf0ec3a21 tr.100 và 478, 6ea6d6739f2f tr.787, 8a53125452ab tr.245, 2858fe1bb0a9 tr.268 khớp. Sửa trích dẫn 22256a8f4e25 tr.439 (mạch lọc LR điện) thành tr.1296–1298 (18.4 Damping adjustments) ở low_pass_filter và moving_average_4.
- README nhóm G04 do Claude viết; templates_done.csv thêm 9 dòng g04_*. Review: tracking/s37_review_sample.json. Đã xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Dải giá trị thô/module là giả định; cần bit chẩn đoán module thật.
  - Ts hiệu dụng khác nhau giữa lọc và PI.
  - PI: ManualOut ngoài dải làm chuyển sang Auto bị nhảy.
  - scale_4_20ma giữ giá trị cuối khi lỗi cảm biến.
  - Trip phần mềm mất khi cold start; cần bảo vệ phần cứng.
- Giới hạn: software_checked, chưa IDE/PLC thật. Vượt hạn mức 5–8 mẫu một mẫu (9 mẫu).
- Tiếp theo: GĐ 6.5 Truyền thông Modbus (cần mở rộng Ladder-IR hoặc mẫu chỉ ST), hoặc GĐ 8.1 get_template (đã có 33 mẫu), hoặc extract tài liệu Omron CP1E mới.



## S38 – 2026-12-09 – GĐ 6.5 mẫu truyền thông Modbus (5 luồng Codex)

- Đầu phiên: status.py chỉ còn cảnh báo đã biết (dòng registry Lessons_In_Industrial_Instrumentation.pdf, người dùng chọn giữ ở S37). Cầu nối Codex chạy ở cổng 17841.
- Thiết kế: Ladder-IR không có lệnh truyền thông. Mẫu mô hình tầng ứng dụng quanh driver Modbus trừu tượng: input DrvDone/DrvError/DrvBusy/mã lỗi/dữ liệu, output DrvReq/chỉ số/dữ liệu ghi. Mỗi mẫu có thêm `vendor_comm.md` viết tay, ánh xạ sang FX3U/FX5 ADPRW, FB MODBUS/TCP FX5, S7-1200 MB_MASTER/MB_CLIENT/MB_SERVER/MB_SLAVE, S7-200 SMART, có doc_id + trang. CODESYS chưa có manual Modbus trong kho.
- 5 luồng Codex (GPT-6 Sol xhigh, khởi động cách 15 s). D bị ngắt ở câu trả lời cuối (600 s), đã ghi đủ bàn giao.
- 8 mẫu trong 30_templates/G05_comm/ (profile analog_v1):
  - A: rtu_master_poll_cycle, rtu_timeout_retry.
  - B: tcp_client_cyclic, comm_heartbeat.
  - C: slave_command_handshake, slave_setpoint_status.
  - D: meter_dint_word_order.
  - E: comm_error_diagnostics.
- Kết quả Claude chạy lại:
  - validate 8/8; evaluate_templates G05 đạt 168 kiểm tra, toàn bộ 41 mẫu đạt 985; evaluate_ladder 151.
  - XSD 8/8 (tracking/template_xml_validation_g05.json); export lại 8/8 giống từng byte.
  - Đột biến 35/35 bị bắt (A 8, B 8, C 8, D 6, E 5). Không có lỗi mã hoá.
- Claude đối chiếu nguồn và thấy khớp:
  - 2858fe1bb0a9 tr.1053–1058 và 1070–1077: DONE/ERROR một scan; RETRIES→80C8; tr.1076 80C8.
  - 31932c6bc71b tr.1113–1115: d2 3 bit.
  - 2276624772d5 tr.726–727: Ver.2.40, cấm chung cổng.
  - f80d0d7132fd tr.47–48; 59d55abddfe3 tr.865–866; e01b21f7169d tr.528; 475b34cc120d tr.71–76.
- Sửa khi gộp: dòng templates_done của C và D để program.st ở cột codesys, đã đổi thành program.plcopen.xml. README nhóm G05 do Claude viết; templates_done.csv thêm 8 dòng g05_*. Review: tracking/s38_review_sample.json. Đã xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Hợp đồng driver không đồng nhất: rtu_* giữ Req ở mức, các mẫu khác phát xung. Adapter thật phải tạo Done/Error một scan.
  - FX3U-485ADP-MB và cách giữ cờ ADPRW cần kiểm.
  - Watchdog ứng dụng phải tính cùng RESP_TO/RETRIES.
  - meter giả định DINT có dấu.
  - CmdCode/CmdSeq phải được ghi nguyên tử.
  - Chưa stress bão hoà 32767.
- Giới hạn: software_checked, chưa thử driver thật/IDE/PLC/mạng.
- Tiếp theo: GĐ 6.6 Biến tần (nên tái dùng driver trừu tượng G05), hoặc GĐ 8.1 get_template (đã có 41 mẫu), hoặc extract tài liệu Omron CP1E.


## S39 – 2026-12-09 – GĐ 6.6 mẫu biến tần (5 luồng Codex)

- Thiết kế: tái dùng cách G05. Mẫu là tầng ứng dụng quanh adapter VFD trừu tượng: output DrvRun/DrvRev/FreqRef (INT 0,01 Hz)/FaultReset ở mức, input DrvRunning/DrvFault/FreqOut/CommOK (+StatusWord, dòng) cập nhật đầu scan. `vendor_drive.md` viết tay ánh xạ sang Mitsubishi FR (IVCK/IVDR/IVRD/IVWR/IVBWR/IVMC, mã H6F/H70/H74/H7A/HFA/HED), Siemens G120 (USS_Drive_Control S7-1200, USS_CTRL S7-200 SMART), Veichi (VC MODRW), Inovance MD800 (Easy320 GE20-485/CAN).
- 5 luồng Codex (GPT-6 Sol xhigh). A bị ngắt ở câu trả lời cuối ("ChatGPT is waiting for plugin permission") nhưng đã bàn giao đủ; C reconnect + nén ngữ cảnh một lần rồi hoàn tất.
- 8 mẫu trong 30_templates/G06_drive/:
  - A: vfd_run_fwd_rev, vfd_status_monitor.
  - B: vfd_control_word_builder, vfd_status_word_decode.
  - C: vfd_fault_auto_reset, vfd_comm_loss_fallback.
  - D: vfd_preset_speed_select.
  - E: vfd_setpoint_ramp.
- Kết quả Claude chạy lại: validate 8/8; evaluate_templates G06 177 kiểm tra, toàn bộ 49 mẫu 1162; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g06.json); export lại 8/8 giống từng byte; đột biến 42/42 (A 10, B 10, C 9, D 5, E 8). Không lỗi "?" hay BOM.
- Claude đối chiếu nguồn 6/6 khớp: 42ccf0ec3a21 tr.689 IVDR; 59d55abddfe3 tr.349 H6F/H7A; 2858fe1bb0a9 tr.923 USS_Drive_Control; e01b21f7169d tr.580 USS_CTRL; 8d9225e42bea tr.200 MODRW; 40ed6fcc29a3 tr.39 MD800. Ghi chú luồng E trích tr.370 (thực là Grounding) – chỉ ở notes, không vào mẫu.
- Không bịa thanh ghi: địa chỉ/bit/scale Veichi, Inovance, G120 ghi "cần manual biến tần – chưa có trong kho"; trọng số control/status word là ví dụ mô phỏng.
- Gộp: README nhóm G06 do Claude viết; templates_done.csv +8 dòng g06_* (cột codesys đúng); review tracking/s39_review_sample.json; xoá tracking/_parallel. Sửa thêm 4 README G04 và 2 README G06 còn trỏ vào `tracking/_parallel/...` → trỏ file review sNN.
- Điểm cần người duyệt: chính sách AutoRestart (mặc định FALSE); manual đúng model FR (HFA/HED/H7A/H70); manual G120/Veichi/MD800; giới hạn mô phỏng 300 Hz, 100 Hz/s, 10 A; đảo chiều cần chờ dừng thật.
- Thống kê tiến độ (theo số phiên dự kiến GOAL_MAP, tổng ≈49,5): xong ≈34,9 (≈70,5%), còn ≈29,5% (~15 phiên). Chặn: manual Inovance PLC, DL405, extract Omron W480, manual biến tần.
- Giới hạn: software_checked, chưa IDE/PLC/biến tần thật.
- Tiếp theo: GĐ 6.7 Motion (PLCopen MC_*, phát xung), hoặc GĐ 8.1 get_template (đã có 49 mẫu).


## S40 – 2026-12-09 – GĐ 6.7 mẫu motion (5 luồng Codex, 2 vòng)

- Thiết kế: trục trừu tượng kiểu PLCopen. Output AxEnable (mức), Ax*Exec giữ tới Done/Error/Aborted rồi hạ ≥1 scan, AxTargetPos/AxVelocity DINT 0,01 mm. Input AxPowered/AxHomed/AxStandstill/AxBusy/AxDone/AxError/AxAborted/AxActPos/LimitPos/NegOK. `vendor_motion.md` viết tay: PLCopen/SoftMotion (adac5d8d5f77), FX3U/FX5 DSZR/ZRN/PLSV/DRVI/DRVA (42ccf0ec3a21 tr.549–563, 31932c6bc71b 13.1), S7-1200 MC_* PTO (2858fe1bb0a9 tr.531–540), Veichi VC/VC5 (8d9225e42bea tr.240–243, 55c9c3ae219d), Inovance cần manual.
- 8 mẫu trong 30_templates/G07_motion/:
  - A: axis_power_reset, axis_jog_manual.
  - B: axis_home_sequence, axis_move_absolute_handshake.
  - C: axis_soft_limits_guard, axis_stop_halt.
  - D: pulse_axis_scaling.
  - E: two_axis_pick_place.
- Vòng 1: các luồng báo đột biến tự chọn 100%. Claude đo bằng đột biến hệ thống (bỏ từng contact trên coil phát lệnh) chỉ bắt 2/8–6/26; luồng E báo 6/6 nhưng thực ra mọi "caught" là crash FileNotFoundError của harness. Luồng B bị ngắt (còn 1 đột biến lọt, thiếu notes) → chạy bù B2.
- Vòng 2: mỗi luồng diệt đột biến lọt bằng test/invariant hoặc ghi lý do tương đương (rung trên RESET bit cho phép trước rung output). Kết quả cuối: power_reset 3/10, jog 4/8, home 5/10, move_abs 5/10, soft_limits 16/25, stop_halt 8/23, pulse 6/9, pick_place 23/26; MỌI đột biến còn lọt có lý do tương đương (Claude kiểm 2 lý do với rung thật). Luồng B sửa lỗi logic thật: mất LimitPos/NegOK khi đang home không huỷ Active.
- Công cụ mới `tools/mutate_templates.py --group <G>` (đột biến hệ thống, dùng cho các gói sau).
- Kết quả Claude chạy lại: validate 8/8; evaluate G07 246, toàn bộ 57 mẫu 1408; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g07.json); export lại 8/8 giống từng byte; không BOM; sửa 1 tên testcase mất dấu.
- Đối chiếu nguồn 7/7 khớp: 42ccf0ec3a21 tr.556 ZRN, 562 DRVA; 31932c6bc71b tr.1057 DRVA; 2858fe1bb0a9 tr.536 MC_Home/MC_Halt; adac5d8d5f77 tr.31 MC_Stop; 8d9225e42bea tr.243 DRVA; 55c9c3ae219d tr.43 MC_Power. M8029/M8329 chỉ nêu kèm yêu cầu xác minh, không gán chân xung/số xung/mm.
- Gộp: README nhóm G07; templates_done.csv +8 dòng g07_*; review tracking/s40_review_sample.json; xoá tracking/_parallel.
- Điểm cần người duyệt: tham số mô phỏng (watchdog, jog, giới hạn mềm, ZSafe); cờ hoàn tất FX theo CPU; Inovance motion manual; chưa IDE/servo thật.
- Tiếp theo: GĐ 6.8 Hệ thống (alarm, Auto/Manual, recipe, đếm giờ chạy). Nên chạy `tools/mutate_templates.py` cho G05/G06 cũ (chưa đo đột biến hệ thống).


## S41 – 2026-12-09 – GĐ 6.8 mẫu hệ thống (5 luồng Codex, 2 vòng)

- Đầu phiên: status.py chỉ còn cảnh báo đã biết (dòng registry Lessons_In_Industrial_Instrumentation.pdf). Cầu nối Codex ở cổng 17841, model gpt-6-sol xhigh.
- 9 mẫu trong 30_templates/G08_system/:
  - A: alarm_latch_ack, alarm_first_out.
  - B: auto_manual_mode, machine_state_lite.
  - C: recipe_select_load, recipe_edit_validate.
  - D: runtime_hour_meter, start_count_maintenance.
  - E: pump_duty_standby.
- Profile không có retentive: giờ chạy, số lần khởi động và recipe dùng cổng Restore* hoặc initial. vendor_system.md viết tay, dẫn vùng latch/retentive: FX3U D latch, S7-1200 retentive, IEC VAR RETAIN, Veichi Saving Range. Recipe không có mảng nên dựng bằng EQ + MOVE.
- Công cụ: sửa mutate_templates.py (coil một contact gây KeyError 'children'). Thêm cờ `--all`: đột biến coil set/reset, move, math, bỏ cả compare. Chế độ mặc định giữ nguyên, G07 đo lại không đổi.
- Đột biến hệ thống `--all`:
  - Vòng 1 Claude đo 185/287.
  - Vòng 2: C2 xong. A2/D2 bị ngắt nhưng đã diệt phần lớn. Claude tự phân tích B, E và phần còn lại của A.
  - Kết quả cuối: first_out 30/34, latch_ack 29/33, auto_manual 41/73, machine_state 46/50, pump 23/35, recipe_edit 17/18, recipe_select 3/3, hour_meter 8/8, start_count 33/33. Mọi đột biến lọt có lý do tương đương theo số rung, phần lớn là lớp chặn trùng có chủ ý.
- Claude sửa:
  - Thêm ca Abort khi Held (machine_state_lite).
  - Thêm ca bật đồng thời hai Pref khi đang chạy (pump_duty_standby).
  - Sửa 7 tên ca lỗi mã hoá "?" do B2 ghi.
  - Bỏ trỏ `_parallel` ở README recipe.
  - Tự viết dòng templates_done của B (luồng B không để lại notes).
- Kết quả Claude chạy lại: validate 9/9; evaluate G08 339, toàn bộ 66 mẫu 1747; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g08.json); export lại 9/9 giống từng byte; không BOM, không "?".
- Đối chiếu nguồn 13/13 khớp:
  - 42ccf0ec3a21 tr.97 S900–S999, 135 D latch pin, 216 SET/RST, 259 BMOV, 334 ANS.
  - 31932c6bc71b tr.55 OUT, 152 SD62.
  - 2858fe1bb0a9 tr.81 retentive, 197 RS/SR.
  - 63b123cc9026 tr.12 ARRAY/STRUCT, 15 RETAIN.
  - 8d9225e42bea tr.29 Saving Range, 261 ANS.
- Sự cố cầu nối:
  - A/B/D/E vòng 1 và A2/B2/D2 bị ngắt (no activity 600 s / plugin permission).
  - E2 hỏng khi nén ngữ cảnh.
  - B3/E3 bị "Selected model is at capacity".
  - Sản phẩm trên đĩa vẫn dùng được.
- Gộp: README nhóm G08; templates_done.csv +9 dòng g08_*; review tracking/s41_review_sample.json; xoá tracking/_parallel.
- Điểm cần người duyệt:
  - Tham số mô phỏng.
  - Adapter lưu/khôi phục và tuổi thọ ghi EEPROM/flash (chưa có nguồn).
  - PackML chỉ là khái niệm (chuẩn không có trong kho).
  - Cửa sổ khởi động cố định, không trượt.
  - recipe_edit có thêm mã lỗi 6 và 7.
- Thống kê tiến độ (tổng ≈49,5 phiên): xong ≈36,9 (≈74,5%), còn ≈25,5% (~13 phiên).
- Giới hạn: software_checked, chưa IDE/PLC thật.
- Tiếp theo: GĐ 6.9–6.10 dự án mẫu tổng hợp, hoặc GĐ 8.1 get_template (đã có 66 mẫu). Nên chạy `mutate_templates.py --all` cho G05/G06/G07.


## S42 – 2026-12-09 – GĐ 8.1 MCP get_template / validate_code / convert_ladder (5 luồng Codex)

- Đầu phiên: status.py chỉ có cảnh báo đã biết (Lessons_In_Industrial_Instrumentation.pdf 103 MB không có trên đĩa). Thư mục 00_inbox/ và 60_index/ không còn.
- Claude viết đặc tả giao diện chung và `tools/plc_io.py` (nạp IR/template/testcases, giới hạn 512 KB, chặn id lạ).
- 5 luồng Codex gpt-6.2-sol, effort high:
  - A: plc_templates.py (get_template).
  - B: plc_lint.py, 12 luật, 21 fixture.
  - C: plc_validate.py (validate_code).
  - D: plc_convert.py (convert_ladder).
  - E: evaluate_mcp_tools.py.
- Sự cố cầu nối: xhigh không được hỗ trợ. Kill giữa chừng để lại tab giữ chỗ nên bị chặn bởi giới hạn 5 lượt. Người dùng đóng tab, chạy lại cách 30 s thì cả 5 luồng xong.
- Claude sửa:
  - L011 bỏ tự giữ cùng rung và gộp theo biến (565 → 253 info); cập nhật fixture L011.json.
  - Harness so file đĩa sau chuẩn hoá CRLF (repo LF, checkout CRLF).
  - Tích hợp 3 tool vào mcp_server.py (8 tool, v0.2.0; validate_code mặc định lint_level=warning; list_sources có mục templates).
  - Cập nhật Skill plc-programming.
- Kết quả Claude chạy lại:
  - 4 self-test PASS; harness 274/274 (tracking/mcp_tools_eval.json).
  - 10 truy vấn thêm đúng top 1.
  - 8 đột biến làm fail ca test có tên.
  - validate_code 66/66 ok (chậm nhất washing_machine 36 s).
  - Không BOM, không "?".
- Dựng lại 60_index (514 tài liệu, 65.680 đoạn). Eval assisted 100%, literal 86% (baseline 82%).
- Lint trên 72 mẫu: 0 error, 62 warning (L005 40, L012 12, L003 7, L009 3), đều có lý do theo rung trong tracking/s42_review_sample.json.
- Điểm cần người duyệt:
  - axis_home_sequence RejectFault chỉ có RESET.
  - L012 suy cặp theo tên.
  - L009 chưa truy vết bit trung gian.
  - ST viết tay chưa kiểm (GĐ 7.3).
- Xoá tracking/_parallel. Không đổi registry.
- Thống kê tiến độ: xong ≈37,9/49,5 phiên (≈76,5%).
- Tiếp theo: GĐ 6.9–6.10 dự án mẫu tổng hợp, hoặc GĐ 7.1–7.3 (quy tắc, mở rộng eval, parser ST cho validate_code).

## S43 – 2026-12-09 – GĐ 6.9 Dự án mẫu tổng hợp (5 luồng Codex)

- Đầu phiên: tiếp ngay sau S42 (chưa commit theo yêu cầu người dùng).
- 5 luồng Codex gpt-6.2-sol, effort high. Mỗi luồng một project MIT trong 00_raw/21_PROJECTS → `30_templates/G09_projects/<id>/` (IR, 4 file xuất, testcases, README có "Khác bản gốc", vendor_project.md):
  - A: conveyor_jam_auto_manual (316d537c3afb). core_scan_v1, 21 rung, 15 ca.
  - B: tank_level_pump_valve (f68fdb80e0e9). core_scan_v1, 32 rung, 16 ca.
  - C: motor_dol_fault_hmi (aa1f01fc1069). analog_v1, 29 rung.
  - D: pneumatic_pick_place_station (6c11a7ce365e). analog_v1, 116 rung, 81 ca.
  - E: pump_station_pid_vfd (9d6386c3bf57). analog_v1, 44 rung, 19 ca.
- Luồng C và D không đo xong đột biến. Claude tự đo cả 5 mẫu bằng mutate_templates.py --all:
  - 14/14, 38/40, 28/34, 29/30, 154/172.
  - motor_dol lần đầu 26/34: có 2 lỗ hổng test thật (r15 bỏ FaultTemp làm AlarmLamp không sáng; r07 bỏ EStopOK). Claude thêm ca 18.
  - Mọi đột biến lọt còn lại tương đương (lý do trong README mẫu và tracking/s43_review_sample.json).
- Claude chạy lại:
  - evaluate G09 273/273, XSD 5/5, lint 0 error/0 warning.
  - Xuất lại giống nội dung; không BOM, không "?".
  - Đối chiếu 4 trang nguồn khớp.
- Claude sửa tool:
  - plc_templates (71 mẫu, thêm đồng nghĩa băng tải/áp suất/khí nén/gắp đặt/dự án) và evaluate_mcp_tools (71/77). Harness 289/289.
  - Mô tả get_template trong mcp_server.
- Gộp 5 dòng templates_done.csv. Xoá tracking/_parallel. Không đổi registry.
- Điểm cần người duyệt: trạm bơm bỏ P2 DOL/flow/van; motor chọn DOL (nguồn lẫn sao-tam giác); bồn mức thay giám sát chạy khô bằng SupplyLowOK.
- Thống kê tiến độ: xong ≈38,9/49,5 phiên (≈78,6%).
- Tiếp theo: GĐ 6.10 (dự án từ 20_TEXTBOOKS) hoặc GĐ 7.1–7.3.

## S44 – 2026-12-09 – GĐ 6.10 Dự án mẫu từ giáo trình (5 luồng Codex)

- Nguồn 20_TEXTBOOKS chỉ có khái niệm (PLC Handbook 6a68d631c972, Lessons In Industrial Instrumentation 22256a8f4e25), không có chương trình Ladder. Luồng tự thiết kế; phần bổ sung ngoài sách ghi trong README từng mẫu.
- 5 luồng Codex gpt-6.2-sol, effort high, vào `30_templates/G10_textbook_projects/<id>/`:
  - A: motor_starter_permissive_reversing. core_scan_v1, 33 rung, 35 ca.
  - B: ultrasonic_hopper_level_station. analog_v1, 38 rung, 26 ca.
  - C: trash_rack_screen_cleaner. core_scan_v1, 37 rung, 21 ca.
  - D: cascade_temp_flow_control. analog_v1, 56 rung, 25 ca.
  - E: ratio_blending_control. analog_v1, 33 rung, 20 ca.
- Sự cố: luồng C và E lần đầu thoát ngay (C: "chưa thực thi"; E: chỉ ghi kế hoạch). Chạy lại với dòng đầu prompt "HÃY THỰC HIỆN NGAY bằng công cụ, không dừng trước khi xong kiểm tra" thì xong. Luồng C bị "Reconnecting 1/2" một lần nhưng tự phục hồi.
- Prompt S43 bị xoá cùng `tracking/_parallel`; dựng lại COMMON.md từ transcript. Lần sau giữ prompt gốc ngoài `_parallel` hoặc chỉ xoá sau khi chốt.
- Kết quả Claude tự đo:
  - Đột biến 63/70, 30/31, 35/40, 27/28, 25/26 (khớp số luồng báo). Mọi đột biến lọt đều là khoá chéo hoặc permissive đặt lặp, đã bị rung trước chặn trong cùng scan.
  - evaluate G10 244/244, XSD 5/5.
  - Lint: 0 error; thêm 1 warning L003 (Initialized, cold start có chủ ý), tổng 63.
  - Xuất lại giống nội dung; không BOM, không "?".
  - Đối chiếu nguồn: Lessons tr.747, 851, 2540; FX5 tr.1382; analog 0c230f03bb59 tr.98 khớp.
- Claude sửa tool:
  - plc_templates và evaluate_mcp_tools (76 mẫu, 82 kèm conformance), thêm đồng nghĩa tỷ lệ/cascade/lưới chắn rác/siêu âm/đảo chiều; harness 304/304.
  - mcp_server: mô tả get_template 76 mẫu.
- Gộp 5 dòng templates_done.csv. Xoá tracking/_parallel. Không đổi registry.
- Điểm cần người duyệt: ngưỡng/thời gian/mã lỗi là thiết kế thêm; chu kỳ hẹn giờ 30 phút của trash_rack là mô phỏng rút ngắn; ratio_blending dùng on/off có trễ.
- Thống kê tiến độ: xong ≈39,9/49,5 phiên (≈80,6%). GĐ 6 xong trọn vẹn: 76 mẫu chính (G01–G10) và 6 mẫu conformance.
- Tiếp theo: GĐ 7.1–7.3 (quy tắc, mở rộng eval, parser ST cho validate_code) hoặc GĐ 8.2.

## S45 – 2026-12-09 – GĐ 7.1–7.3 (5 luồng Codex)

- Luồng (gpt-6.2-sol, effort high; prompt ở tracking/_prompts_s45/): A `40_rules/` (60 quy tắc, validate_rules.py); B 40 câu eval tra cứu; C 30 đề code có test + `tools/evaluate_code_eval.py`; D `st_parser.py` + `st_interp.py`; E lint L013–L024 + `plc_property.py`. Cả 5 luồng xong, không phải chạy lại.
- Claude tự chạy lại: validate_rules 0 lỗi; st_parser 49/49, st_interp self-test, `--check-templates` 82/82 mẫu, 941 ca; lint 45/45, 0 error, 97 warning (34 mới: L018=32, L023=2, đều là giao diện không dùng/REAL→INT, xem s45_review_sample.json); plc_property 12/12, 82 mẫu 0 lỗi; evaluate_templates 2264 qua; code eval reference 30/30, đột biến bắt 88/103 (85,4%); harness MCP 304/304.
- Gộp eval: `50_eval/eval_v1.json` = v0 (44) + B (40) = 84 câu (60 vi, 30 paraphrase). Nới giới hạn evaluate_eval lên 150 câu. Baseline v1: literal 83%, assisted 99% (v0 giữ ở eval_baseline_v0.json). Sửa filter family sai ở check B37/B39 (không đổi đáp án). Còn B37 (search_manual Input_PER, trang 277 không vào top 10) = lỗi truy xuất thật; nhóm manual assisted 86%.
- MCP: `validate_code` nhận `st_code` + `interface`; cập nhật mô tả và Skill. Đưa 7.2 chưa đủ 100–150: có 84 câu + 30 đề code = 114.
- Dọn: tracking/_parallel đã xoá; báo cáo đề code ghi vào tracking/code_eval_reference.json (đã sửa đường dẫn tạm ra tracking/code_eval_reports, bị .gitignore).
- Cần người duyệt: quy tắc `repo_convention` không có nguồn PDF; đề code là thiết kế thêm; ST chưa hỗ trợ FB tự viết/mảng/RETAIN; chưa kiểm IDE/PLC thật.
- Cảnh báo cũ của status.py: registry mất file Lessons_In_Industrial_Instrumentation.pdf (chưa xử lý).
- Thống kê tiến độ: ≈42,9/49,5 phiên (≈86,7%). Tiếp theo: GĐ 7.4, GĐ 8.2, rồi các mục GĐ 5 còn lại (Inovance, 5.10).

## S45b – 2026-12-09 – GĐ 8.2 (dở dang, Codex lỗi)

- Đo end-to-end bằng 5 luồng Codex đóng vai agent (đầu vào chỉ có câu hỏi, prompt ở tracking/_prompts_s45/e82_*.md; đầu ra ở tracking/_eval82/). Codex lỗi: "model at capacity" làm T1/T2 thoát giữa chừng; C1/C2 chết vì giới hạn 5 tab ChatGPT Web. Theo yêu cầu người dùng, dừng khởi chạy lại và kill các tiến trình còn chạy.
- Kết quả có được: 58/84 câu tra cứu (T3 đủ 28, T1 18, T2 12). Điểm end-to-end trung bình 0,965 (instruction 0,995; address 0,95; cross 0,908; manual 1,0 (5 câu); code 0,938 (4 câu)); có trích doc_id 55/58. Câu điểm thấp: A05, A10, C01, K05. Lưu ý: chấm tự động thô, 26 câu chưa trả lời không tính; **30 đề code chưa có lời giải nào nên chưa chấm** (`evaluate_code_eval.py --answers` chưa chạy). Không có baseline end-to-end 7.0 để so; baseline 7.0 chỉ là truy xuất (literal 82%/assisted 93% → v1 83%/99%).
- Phát hiện từ issues của agent: (1) PowerShell làm mất dấu nháy JSON khi gọi `mcp_server.py call` → thêm `@file.json` và `-` (stdin); (2) `search_manual` mất DB trong sandbox Codex → lỗi sqlite khó hiểu, nay trả `error` + `fallback` rõ ràng; (3) máy không có `rg`. Skill thêm mục 6a–6c. Harness MCP 304/304 sau sửa.
- GĐ 8.2 CHƯA xong: còn chạy 26 câu và 30 đề code (khi Codex ổn định hoặc dùng cách khác), rồi chấm và chỉnh Skill/CLAUDE.md lần nữa.

## S45c – 2026-12-09 – GĐ 8.2 hoàn tất đo end-to-end (Codex chạy lại được)

- Codex chạy lại: C1, C2 (đề code) xong; T1b/T2b (26 câu còn thiếu) xong ở lượt sau. Đủ 84/84 câu + 30/30 đề code.
- Điểm: câu tra cứu TB 0,972 (instruction 0,992; address 0,96; cross 0,943; manual 1,0; code 0,964), cite 81/84; (vi,paraphrase) 0,99. Đề code: Ladder 30/30 (232/232 ca), ST 30/30. Không luồng nào mở 50_eval (kiểm log). Đề code còn dễ → chỉ báo yếu.
- Sửa theo agent: bộ chấm ST (VAR thường = role không xác định, trước đó chấm oan 33%); `validate_code` nhận interface danh sách {name,type,role}; self-test plc_validate 66→76 mẫu (lỗi cũ). Harness MCP 304/304.
- Cần người duyệt: 4 câu điểm thấp (A05, A10, C01, K05) là khác biệt cách trích/cách giải, không nhất thiết sai; chấm tự động chỉ khớp chuỗi.
- Tiếp theo: GĐ 7.4; đề code khó hơn (ngoài biến thể mẫu); GĐ 5 còn lại.

## S46 – 2026-12-09 – GĐ 7.4 (5 luồng Codex)

- Luồng A sổ lỗi, B apply_proposal, C verification_levels, D/E kiểm toán (prompt ở tracking/_prompts_s45/f74_*.md). Cả 5 xong, không phải chạy lại. Claude tự chạy lại: 3 self-test PASS (apply_proposal 20/20), `check` OK, validate_knowledge PASS; `git diff` không đổi dữ liệu 20_structured.
- Kiểm toán D: 80 bản ghi (IEC, PLCopen, FX5, FP0R) → 27 missing_data (6 high: MC_SetOverride, VelocityProfile, CombineAxes, MC_Power, FX5 RST, FP0R INT), 13 chưa xác minh. E: 90 mục → 5 lỗi (4 thiếu, 1 sai: veichi_vc_limit mô tả S1/S2). Tự đối chiếu: 31/32 trích dẫn khớp nguyên văn trang PDF (1 là ghi chú tiếng Việt); xem tay MC_Power p29, FX5 RST p150, LIMIT p225.
- Đã ingest 32 phát hiện vào sổ lỗi (61 lỗi). Chưa dựng đề xuất, chưa sửa tri thức, chưa nâng mức kiểm chứng.
- Cần người duyệt: duyệt/từ chối từng phát hiện (nhất là 6 high); cung cấp bằng chứng IDE/PLC thật nếu muốn target_tested; B37 do Claude tự xử lý (cần DB).
- Dọn: tracking/_parallel đã xoá, kết quả D/E giữ ở tracking/audit_s46/.
- Tiếp theo: xử lý B37, dựng đề xuất cho phát hiện đã xác nhận (chờ người duyệt), đề code khó hơn, GĐ 5 còn lại (Inovance, 5.10).
- B37 (KI-0014) xử lý sau đó: `Input_PER` có trên 49 trang PID manual, trang 277 chỉ nhắc 1 lần nên truy vấn một định danh không thể xếp 277 vào top 10 (đổi tokenizer FTS5 cũng không giúp; tra web: tokenchars chỉ giữ `_` trong token). Check chỉ là viết sai so với câu hỏi; đổi query thành "ErrorBits 0002 Input_PER" → trang 277 hạng 2, literal 83%→84%. Không đổi công cụ/tri thức. Issue vẫn OPEN vì set-status không cho OPEN→VERIFIED; cần người đóng.
- S46 (tiếp): KI-0014 đóng WONTFIX (check B37 viết sai, không phải lỗi tool/tri thức). Chia đôi Lessons (Codex): `00_raw/20_TEXTBOOKS/_split_lessons/` part1of2 (1655 trang, 47,9 MB) + part2of2 (1656 trang, 53,9 MB), `tools/split_pdf.py split|join|verify` (Claude chạy lại: 3311 trang, 66/66 trang văn bản, 4/4 render khớp); file gốc giữ nguyên, vẫn bị .gitignore; trích dẫn vẫn dùng doc_id 22256a8f4e25 + số trang file gốc; status.py bỏ qua thư mục `_split_*`. 32 đề xuất sửa `tracking/proposals/KI-0030…KI-0061.json` (Codex P1–P3): Claude chạy lại validate+plan 32/32 PASS, 20_structured không đổi. CHƯA apply: chờ người ghi approvals.csv. Tra web chỉ xác nhận một phần (MC_SetOverride dải khác nhau theo hãng; RST/MC_Power không tìm thấy), nội dung dựa trang PDF nguồn.
- S46 (duyệt + áp dụng): người dùng duyệt cả 32 đề xuất (approvals.csv, approver tuanhoang224q). `apply_proposal.py apply` 32/32 PASS (9 nhóm: dl405, iec1996, fx5, cp1e, fp0r, plcopen part1/part4, s7_1200, veichi_vc); validate_knowledge 9 nhóm PASS; không có "?" hỏng. build_aliases (1233/1373), eval_v1 literal 84,5%/assisted 100%, harness MCP 304/304 → 32 issue VERIFIED (mức kiểm chứng vẫn source_checked; chưa kiểm PLC thật). Hoàn tác được bằng `apply_proposal.py revert <change_id>` (tracking/knowledge_changes.csv). Sổ lỗi: 61 lỗi, 36 VERIFIED, 1 WONTFIX, 24 OPEN (chủ yếu retrieval literal/paraphrase và ghi chú agent).

## S47 – 2026-12-10 – Ablation chỉ dẫn agent + rút CLAUDE.md

- Sửa 16 SOURCE_PAGE_MISSING (README/vendor md G04–G10), CI quick 23/23 lúc đó. GĐ 5.6 Inovance bỏ qua theo người dùng. Thêm skill `library-autopilot`.
- Ablation 18 lượt Codex (5 lượt đầu hỏng cầu nối, chạy lại): 17 hợp lệ, 025ed6e9 thiếu dữ liệu. Sửa `grade_ablation.py` (chỉ xét lệnh trong khối exec; self-test PASS). Judge riêng 2 subagent Claude chấm mù: median T1 A97/B95/C94, T2 A90/B89/C93, 0 lỗi nghiêm trọng → không đủ chứng cứ giữ bản đầy đủ. Chi tiết: tracking/optimization/ablation_scorecard.md.
- Rút CLAUDE.md 36,9 KB → 3,0 KB (chuyển, không xoá). Chưa commit. Tiếp theo: chạy lại 025ed6e9 nếu cầu nối ổn, đề khó hơn, chuyển 14 khối enforceable thành lint, `python tools/ingest.py --session S47` để dọn cảnh báo Lessons.

## S48 – 2026-12-11 – GĐ 3B gói L0 (kiểm tra ngôn ngữ)

- Rà soát thư viện (token, truy xuất, ngôn ngữ) và ghi kế hoạch chuyển sang chỉ tiếng Anh vào GOAL_MAP mục 3B (gói L0–L8). Skill library-autopilot trỏ ưu tiên sang 3B.
- L0 xong: `tools/check_language.py` (báo cáo theo thư mục; `--strict PATH` thoát 1 nếu còn tiếng Việt hoặc không quét được file; `--list`; `--self-test`), gắn vào `ci.py --quick` ở chế độ báo cáo. Baseline `tracking/optimization/language_baseline.json`: quét 2426 file, 1466 file còn tiếng Việt (213.555 ký tự); nặng nhất `20_structured/instructions` 799 file / 91 k ký tự, `20_structured/error_codes` 124/124, `30_templates` G03 16 k. Allowlist: ablation, tessdata, history, archive, tracking, GOAL_MAP/CLAUDE.md.
- Kiểm: `check_language --self-test` PASS; `ci.py --quick` PASS=25 FAIL=0. Bridge Codex thử `print(1)` OK (gpt-6.2-sol/high) nhưng L0 không dùng luồng Codex (một script, không chia phạm vi được).
- Chưa commit. Tiếp theo: L1 (MCP tiếng Anh + gọn token, một file nên làm tuần tự, có thể giao Codex 1 luồng cho phần thông báo trong plc_lint/plc_validate/plc_convert). Dịch 5 luồng song song bắt đầu ở L2 (theo nhóm instructions, cần người duyệt approvals.csv).

## S48 (tiếp) – GĐ 3B gói L1 (MCP tiếng Anh + gọn token)

- `mcp_server.py`, `plc_templates.py`: thông báo/mô tả tool tiếng Anh; JSON nén; bảng `docs` một lần/phản hồi, bỏ `path`; tra theo query mặc định trả tóm tắt; `crossref_lookup`/`map_address`/`list_sources` gọn; `get_template` nhận `G01_star_delta`, `G01_basic/star_delta`, có ngưỡng điểm. Byte trước→sau: query timer 35298→2625, ADD 19572→3260, get_template query 23k→789, crossref 25025→8342, list_sources 7632→2761, map_address 5241→2219.
- 4 luồng Codex dịch phần còn lại của tools/ (lint/property/fixtures lint, st_parser/st_interp/code_eval/mutate, validate/convert/io, harness/check_library/validate_memory_map/measure_mcp). Luồng 1 và 2 treo sau khi sửa xong file (log đứng 10 phút), đã dừng tiến trình. Claude tự chạy lại: lần đầu 82 lỗi convert_ladder do luồng 1 dịch chuỗi emitter Siemens LAD trong `ladder_ir.py` (chuỗi này đã nằm trong export của 30_templates) → hoàn tác file đó bằng git checkout, dời sang L4.
- Kiểm: `evaluate_mcp_tools` 305/305, `ci.py --quick` 25/25, `plc_templates --self-test` PASS, eval_v1 literal 83%→84% (không tụt).
- Còn tiếng Việt trong tools/: pipeline (inventory_instructions, knowledge_issues, grade_ablation, benchmark_retrieval, extract, apply_review, run_ablation, classify, extract_report), từ đồng nghĩa trong plc_templates, ~41 fixture. Chưa commit. Tiếp theo: L2 (dịch 20_structured/instructions theo nhóm, qua apply_proposal + người duyệt).

## S48 (tiếp) – GĐ 3B gói L2 (dịch 20_structured/instructions)

- Đổi cách làm: thay vì dịch từng file, gom chuỗi tiếng Việt duy nhất (4643 chuỗi, 393 k ký tự; phần lớn lặp giữa các bản ghi) vào bảng; Codex dịch theo lát 120–150 chuỗi; `tools/l2_translate.py` (extract/slices/check/merge/build) kiểm: đủ id, không còn dấu tiếng Việt/ký tự , số và định danh giữ nguyên. Cầu nối chỉ cho 5 lượt trình duyệt cùng lúc nên 4 luồng thường lỗi; chạy 2 luồng ổn định hơn. Lượt đầu (4 luồng dịch cả chunk) dừng sớm ở ~23%.
- Dựng 7 đề xuất (một issue/nhóm, op `set` theo trường cấp 1, nguồn = sources[0] của bản ghi): KI-0063 mitsubishi_fx5 (287 file), KI-0064 plcopen part1 (45), KI-0065 plcopen part4 (2), KI-0066 siemens_pid (3), KI-0067 siemens_s7_1200 (102), KI-0068 veichi_vc (264), KI-0069 iec_61131_3_1996 (84). KI-0062 ghi sổ nhầm trùng ID với file đề xuất cũ khác (memory_maps) → WONTFIX, iec nộp lại thành KI-0069. Trạng thái PROPOSED.
- Claude kiểm: `apply_proposal validate` 7/7 VALID; áp thử lên bản sao tạm rồi `validate_knowledge` 7/7 PASS (không đổi 20_structured thật); `apply_proposal --self-test` 20/20 (đã thêm cache trang nguồn để đề xuất lớn chạy ~1 giây).
- Cần người duyệt: ghi `tracking/approvals.csv` cho KI-0063…KI-0069 (có thể mẫu 5–10 bản ghi trong `plan`), rồi `knowledge_issues.py set-status … APPROVED` và `apply_proposal.py apply KI-00xx`; sau đó `build_aliases.py`, `evaluate_mcp_tools`, eval_v1.
- Còn lại của L2: README nhóm (panasonic_fp0r) và nhiễu `aliases_en.json` (tab trang, alias bị cắt) — gộp vào L3. Omron/DL405 không có tiếng Việt. Chưa commit.
- S48 (L2 áp dụng): người dùng duyệt trong chat và cho phép Claude ghi approvals.csv; ghi 7 dòng KI-0063…0069 (approver tuanhoang224q). set-status APPROVED → `apply_proposal apply` 7/7 APPLIED → set-status APPLIED. validate_knowledge 7 nhóm PASS; build_aliases 1233/1373; `evaluate_mcp_tools` 305/305; ci quick đạt. eval_v1: literal 83%→75%, assisted 100%→96%: tụt do truy vấn tiếng Việt (60/84 câu); lang=en 100%, keyword 100%; 4 assisted fail (I04, I05, I12) đều dùng truy vấn Việt. Không sửa baseline; L5 tạo eval_v2_en. Hoàn tác: `apply_proposal.py revert <change_id>` (tracking/knowledge_changes.csv). Chưa commit. Tiếp theo: L3 (memory_maps, error_codes, crossref, schemas md + README nhóm + S08–S14 md + nhiễu aliases).

## S48 (tiếp) – GĐ 3B gói L3 (memory_maps, error_codes, crossref, schemas md)

- Mở rộng `tools/l2_translate.py --scope l3` (error_codes, memory_maps, crossref; crossref lấy nguồn từ bản ghi lệnh được tham chiếu). 870 chuỗi duy nhất dịch bằng Codex (2 luồng, lát 32–125; lát 125 chuỗi lỗi ghi file do lệnh Windows quá dài → chia nhỏ 32).
- 24 file markdown (schemas CONVERSION_RULES/LADDER_IR_SPEC/ANALOG_V1_NOTES/README, memory_maps S15–S31, instructions S08–S14, README nhóm, error_codes/veichi_vc/README) Codex sửa trực tiếp (3 luồng; lượt đầu dừng ở 5/24, chạy lại 2 luồng): `check_language` không còn .md tiếng Việt trong 20_structured; `validate_memory_map` 9/9; ci quick 25/25. Lưu ý: .md không đi qua apply_proposal (chỉ hỗ trợ JSON).
- Đề xuất JSON: KI-0070 error_codes/siemens_pid (57 file), KI-0071 error_codes/veichi_vc (65), KI-0072 memory_maps (7), KI-0073 crossref (283 op). PROPOSED; `apply_proposal validate` 4/4; áp thử bản sao tạm: validate_knowledge error_code PASS cả 2 nhóm (memory_maps/crossref được `apply` kiểm lại khi áp dụng, có rollback). Chưa ghi approvals (quyền ghi trước đó chỉ cho KI-0063…0069).
- Còn: duyệt KI-0070…0073, rồi apply + build_aliases + harness; nhiễu aliases_en.json. Chưa commit.
- S48 (L3 áp dụng): người dùng duyệt và cho phép ghi approvals; ghi 4 dòng KI-0070…0073, APPROVED → `apply_proposal apply` 4/4 → APPLIED. build_aliases 1233/1373, validate_memory_map 9/9, harness 305/305, ci quick 25/25. eval_v1 báo lỗi gold vì 10 tên vùng nhớ tiếng Việt (region.name) → đổi sang tên tiếng Anh theo bảng dịch trong 50_eval/eval_v1.json (chỉ 10 dòng); điểm giữ literal 75%/assisted 96% (như sau L2, tụt do 60 câu hỏi tiếng Việt, thay ở L5). Chưa commit. Tiếp theo: L4 (30_templates, kèm chuỗi emitter Siemens LAD trong ladder_ir.py và từ đồng nghĩa trong plc_templates.py).

## S48 – L4 (dở, tạm dừng theo yêu cầu người dùng)
- Chạy 5 luồng Codex cho `30_templates/`: 7/20 lát chuỗi ladder xong (`tracking/l4/out/`), 3 luồng markdown chưa sửa file nào (md1/md2 lỗi "turn token invalid", md3 chưa ghi kết quả).
- Đã dừng toàn bộ tiến trình Codex. `30_templates/` chưa thay đổi.
- Bản dịch emitter Siemens lưu ở `tracking/l4/ladder_ir_en.patch` (đã hoàn nguyên `tools/ladder_ir.py` để export trên đĩa khớp; áp lại + regenerate export sau khi apply proposal L4).
- `tools/plc_templates.py` đã English-only (self-test PASS).
- Kiểm tra: harness 305/305, ci --quick 25/25.
- Việc còn lại: L4 (check/merge các lát, dịch markdown/testcases, proposal + duyệt, regenerate export), rồi L5–L8.

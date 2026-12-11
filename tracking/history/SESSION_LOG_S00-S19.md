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



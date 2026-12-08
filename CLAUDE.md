# PLC_LIBRARY – Thư viện tri thức cho AI lập trình PLC

Giao tiếp với người dùng bằng **tiếng Việt**.

## Bắt đầu mỗi phiên (bắt buộc)
1. Đọc `GOAL_MAP.md` (lộ trình, hạn mức mỗi phiên, quy tắc chống trùng).
2. Đọc mục cuối của `tracking/SESSION_LOG.md` để biết phiên trước dừng ở đâu.
3. Chạy `python tools/status.py` – nếu có cảnh báo `!!` thì chạy `python tools/ingest.py --session Sxx` trước.
4. Chỉ làm **1 gói việc** của giai đoạn hiện tại, theo đúng hạn mức trong GOAL_MAP.

## Kết thúc mỗi phiên (bắt buộc)
1. Cập nhật trạng thái file trong `tracking/registry.csv` (qua script, không sửa tay hàng loạt).
2. Cập nhật checklist tri thức nếu có: `tracking/instructions_done.csv`, `tracking/templates_done.csv`.
3. Thêm 1 mục vào `tracking/SESSION_LOG.md` (mẫu có sẵn trong file).
4. Tick tiến độ ở mục 5 của `GOAL_MAP.md`.

## Cấu trúc
| Thư mục | Nội dung |
|---|---|
| `00_raw/<NN_HÃNG>/` | Tài liệu gốc – **không sửa, không xóa** |
| `00_raw/<NN_HÃNG>/_unzipped/<zip>/` | Nội dung ZIP đã giải nén (code, project, PDF) |
| `00_raw/_archives/` | ZIP sao lưu của cả thư mục – không giải nén |
| `00_inbox/` | Thả file mới tải về vào đây rồi chạy `ingest.py` |
| `10_processed/` | Văn bản trích xuất, chunks (GĐ 1, 3) |
| `20_structured/` | JSON tập lệnh, vùng nhớ, mã lỗi, đối chiếu (GĐ 5) |
| `30_templates/` | Mẫu code ST + Ladder-IR + bản từng hãng (GĐ 6) |
| `40_rules/`, `50_eval/` | Quy tắc an toàn/coding, bộ đề kiểm thử (GĐ 7) |
| `60_index/` | Chỉ mục tìm kiếm (GĐ 3) |
| `tools/` | Script pipeline |
| `tracking/` | Registry, checklist, nhật ký phiên, log tải gốc (`download_logs/`) |

## Công cụ
- `tools/plclib.py` – hàm dùng chung (đường dẫn, đọc/ghi registry an toàn, sha256, đường dẫn dài Windows).
- `tools/ingest.py` – nhận file mới, giải nén ZIP, đăng ký, chống trùng. Chạy lại nhiều lần không làm lại.
- `tools/extract.py` – GĐ 1: PDF → `10_processed/text/<group>/<doc_id>.md` + `.json` (NEW → EXTRACTED). Cần `pymupdf4llm<2` (0.3.4) với PyMuPDF 1.28. Trang scan tự OCR (`--ocr-lang auto|none|vie+eng`), dữ liệu ngôn ngữ ở `tools/tessdata/` (eng, osd, vie, chi_sim, jpn); Tesseract 5.4 có sẵn ở `C:\Program Files\Tesseract-OCR\` (không cần PATH, PyMuPDF dùng thẳng tessdata).
- `tools/extract_report.py` – báo cáo chất lượng trích xuất → `tracking/extract_report.csv`. `extract.py` cũng đọc .pptx/.docx (kể cả file Office mang đuôi .zip – `ingest.py` tự nhận diện, gói có status `OFFICE`).
- `tools/classify.py` – GĐ 2.1: tự điền title/vendor/family/doc_type/doc_code/revision/lang, OLD_REV (lớp 2), đề xuất gần trùng → `tracking/near_dups.csv`; bảng rà soát → `tracking/classification_review.csv`.
- `tools/apply_review.py` – GĐ 2.2: luật ưu tiên A/B/C + quyết định gần trùng + `tracking/classification_overrides.csv` (quyết định thủ công có lý do) → `CLASSIFIED`. Luôn chạy SAU `classify.py`; muốn sửa phân loại thì thêm dòng override rồi chạy lại, KHÔNG sửa tay registry.
- `tools/status.py` – bảng tổng quan + kiểm tra nhất quán; `--todo <BƯỚC>` liệt kê file chờ xử lý.

## Quy tắc dữ liệu
- Khóa định danh tài liệu là `doc_id` = 12 ký tự đầu sha256; bản trùng có dạng `<doc_id>~N`, `status=DUP`, `dup_of=<doc_id gốc>`.
- Trạng thái: `NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED`; nhánh cuối: `DUP`, `OLD_REV`, `SKIP`, `ERROR`.
- Mọi script xử lý chỉ chọn file đang ở trạng thái liền trước bước của nó → không bao giờ xử lý lại file đã xong.
- Mọi tri thức trích xuất phải ghi nguồn: `doc_id` + số trang.
- Đường dẫn trong registry là tương đối từ thư mục gốc, dùng `/`.
- Đầu ra code PLC luôn gồm **ST (text)** và **Ladder**.


## Điều chỉnh cấu trúc 2026-12-07
- Các project đã giải nén nằm trực tiếp tại `00_raw/21_PROJECTS/<project>/`; tra `packages.csv.extracted_to` để xác định thư mục gói.
- `packages.csv.status=ZIP_DELETED`: người dùng đã xoá ZIP; giữ đường dẫn ZIP lịch sử, SHA-256 và thông tin giải nén để truy vết. Không xem đây là tài liệu mất.


## Giai đoạn 3 – đã hoàn thành S05 (2026-12-07)
- `python tools/index_library.py --session S05`: cắt đoạn theo trang, mục lục và heading; loại dòng header/footer lặp đủ ngưỡng ở biên trang; tạo JSONL + SQLite FTS5. Đầu vào không đổi thì không ghi lại; `--rebuild` để xây lại. Chỉ CLASSIFIED chuyển INDEXED, loại DUP/SKIP/OLD_REV.
- `python tools/search.py "TON timer" --vendor mitsubishi --family FX5`: tìm kiếm từ khóa ngoại tuyến. Bộ lọc: --vendor, --family (chuỗi con), --priority, --doc-type; --limit 5; --json cho đầu ra máy đọc; --fts cho cú pháp FTS5 nâng cao.
- Mặc định các từ trong truy vấn kết hợp AND. Dùng thuật ngữ trong tài liệu (đa số tiếng Anh); đây chưa phải tìm kiếm ngữ nghĩa/dịch tự động.
- Kết quả có doc_id, source, page_start/page_end, section và snippet. Trang là số thứ tự trang PDF (1-based), có thể khác số trang in trong sách. Nhãn mục lục là ngữ cảnh cấp trang; nhiều mục trên một trang vẫn cần xem nội dung đoạn.
- `python tools/evaluate_search.py`: 20 câu tra cứu mẫu (expected document trong top 5), đối chiếu nội dung trang nguồn và kiểm tra tính nhất quán chỉ mục. Báo cáo ở tracking/search_eval.json và tracking/index_report.json.
- GĐ 4 đã hoàn thành ở S06; tiếp theo là GĐ 5.1.


## Giai đoạn 4 – hoàn thành S06 (2026-12-07)
- Đọc `20_structured/schemas/LADDER_IR_SPEC.md` và `CONVERSION_RULES.md` trước khi sinh code. Schema Draft 2020-12: ladder_ir, instruction, memory_map, error_code, module. Công cụ cần Python package jsonschema.
- `tools/ladder_ir.py validate <file> [--schema <schema>]`: kiểm tra JSON và ngữ nghĩa lõi. `export <file> --out <folder>`: xuất ST profile CODESYS Standard, mnemonic FX3U IL, PLCopen XML LD và mô tả Siemens LAD.
- 3 ví dụ tại `30_templates/00_conformance/`: start_stop, on_delay, count_three. Đây là ví dụ GĐ 4, không tính là hoàn thành nhóm template GĐ 6.
- `python tools/evaluate_ladder.py` → tracking/ladder_validation.json. `powershell -File tools/evaluate_ladder_xml.ps1` → tracking/ladder_xml_validation.json. Đã kiểm tra 107 điều kiện phần mềm + 3 XML hợp XSD; chưa kiểm chứng GX Works/CODESYS/TIA import/compile hoặc PLC thật.
- Profile hiện chỉ hỗ trợ contact NO/NC, series/parallel, coil normal/set/reset, TON/CTU. Từ chối cấu trúc ngoài phạm vi. Timer FX3U T0–T191 cơ sở 100ms; preset không được làm tròn. Đọc rõ giả định reset/cold-start và địa chỉ trong mỗi mẫu.
- Registry vẫn 514 INDEXED; không tự đánh dấu STRUCTURED vì mới có schema. Tiếp theo GĐ 5.1: IEC/CODESYS/PLCopen, một gói 40–60 lệnh hoặc một bảng vùng nhớ/mã lỗi theo hạn mức GOAL_MAP.


## GĐ 5.1 – S07, đã xong gói đầu (chưa xong toàn mục 5.1)
- 51 bản ghi trong `20_structured/instructions/iec_61131_3_1996/`, đã ghi vào instructions_done.csv với verified=source_checked. Đọc README của nhóm và tracking/s07_review_sample.json.
- `python tools/validate_knowledge.py --group iec_61131_3_1996` kiểm tra schema, tính duy nhất, nguồn trang và hash PDF. Không tự nâng thành target_tested.
- Nguồn là bản trích IEC 1996, không phải chữ ký CODESYS hiện hành. Không trộn profile CTU bão hoà PV của GĐ4 với giới hạn PVmax của bảng IEC.
- Tài liệu 63b123cc9026 còn INDEXED, note ghi trích một phần; đọc checklist cấp lệnh để tránh làm lại. Gói tiếp theo: phần hàm/chuyển kiểu còn lại, timer/counter và đối chiếu CODESYS; sau đó Motion PLCopen.


### Bảo trì 15_CoDeSys – 2026-12-07
- Project ở trực tiếp `00_raw/15_CoDeSys/<repository>/`; tra packages.csv.extracted_to. Ba ZIP ngoài đã xoá, ZIP lồng APPN0061 vẫn giữ. Bộ 5 file lồng đã giải nén vào thư mục cùng tên cạnh ZIP; đường dẫn registry và chỉ mục đã đồng bộ. Tiến độ tri thức vẫn S07: GĐ 5.1 gói 1.


## GĐ 5.1 – kết quả S08
- Hai gói đã có 91 bản ghi. Gói 2 bổ sung NE, BCD, 14 chữ ký thời gian, timer/counter/RTC, 9 mục ST và 7 khối Motion đọc trục.
- Đọc 20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md khi chuyển giữa hồ sơ IEC và CODESYS. Overload thời gian phân biệt bằng kiểu. Cấu trúc riêng ST dùng ví dụ ST.
- Kiểm tra hai nhóm iec_61131_3_1996 và plcopen_motion_part1_v2 bằng tools/validate_knowledge.py. Tiếp tục gói Motion điều khiển trục và đối chiếu SoftMotion theo GOAL_MAP.


## GĐ 5.1 – hoàn tất tại S09
- 131 bản ghi đã đối chiếu nguồn. Đọc 20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md cho khác biệt interface Motion.
- Nguồn PDF vẫn INDEXED với ghi chú phạm vi. Checklist cấp bản ghi dùng source_checked. Giai đoạn tiếp theo là 5.2 Mitsubishi FX5.


## GĐ 5.2 Mitsubishi FX5 – S10
- 48 mục Sequence trong 20_structured/instructions/mitsubishi_fx5/. Đọc 20_structured/instructions/S10_MITSUBISHI_FX5_SEQUENCE.md và tra checklist để tránh trùng.
- Kiểm tra nhóm mitsubishi_fx5 bằng tools/validate_knowledge.py. Gói kế tiếp tiếp tục sau trang PDF 164; kiểm tra đúng phiên bản FX5.


## GĐ 5.2 Mitsubishi FX5 – S11
- Hai gói có 107 mục trong 20_structured/instructions/mitsubishi_fx5/. Đọc 20_structured/instructions/S11_MITSUBISHI_FX5_SHIFT_COMPARE_DATA.md để dùng đúng thứ tự chân, bit kết quả và biến thể.
- Tiếp tục các tiếp điểm so sánh, so sánh khối và cộng/trừ/nhân/chia nhị phân theo GOAL_MAP. Dùng checklist để tránh trích trùng.


## GĐ 5.2 Mitsubishi FX5 – S12

- Ba gói có 167 mục trong 20_structured/instructions/mitsubishi_fx5/. Xem 20_structured/instructions/S12_MITSUBISHI_FX5_COMPARE_ARITHMETIC.md về kiểu dữ liệu, thứ tự tham số và vùng đích.
- Theo GOAL_MAP, tiếp tục các biến thể số học còn thiếu, phép logic theo word và xử lý dữ liệu. Dùng tracking/instructions_done.csv để tránh trùng lệnh.


## GĐ 5.2 Mitsubishi FX5 – S13

- Có 227 mục FX5 qua bốn gói. Đọc 20_structured/instructions/S13_MITSUBISHI_FX5_WORD_LOGIC_CONVERSION.md về kiểu đích số học, BCD và đổi byte.
- Tiếp tục theo GOAL_MAP. Khi trích chữ ký logic word hai toán hạng, dùng chữ ký riêng để phân biệt với dạng ba toán hạng trong checklist.


## GĐ 5.2 Mitsubishi FX5 – S14

- Hoàn thành phạm vi 5.2 với 287 mục FX5 qua năm gói. Đọc 20_structured/instructions/S14_MITSUBISHI_FX5_BIT_STANDARD_BLOCKS.md để tra chữ ký Ladder/ST và phạm vi.
- Trong instructions_done.csv, một mnemonic có thể có hai chữ ký. Dùng json_path làm khóa bản ghi và đọc operands trong JSON khi rà trùng. Bước tiếp theo là GĐ 5.3 theo GOAL_MAP.


## GĐ 5.3 Mitsubishi FX đời trước – S15

- Bảng thiết bị FX3U nằm ở 20_structured/memory_maps/mitsubishi_fx3u_devices.json. Xem 20_structured/memory_maps/S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md để tra bước timer, chuyển T sang ST, C sang LC và latch.
- Biên địa chỉ lưu bằng giá trị số và được hiển thị theo radix. Ví dụ hậu tố 367 của X/Y ở hệ bát phân tương ứng giá trị 247. Dùng manual đúng model khi tiếp tục FX1S/FX1N/FX2N/FX2NC.


## GĐ 5.3 Mitsubishi FX đời trước – S16

- Hoàn thành phạm vi 5.3. Bảng đối chiếu FX1S, FX1N và FX2N/FX2NC ở 20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md. Ba JSON bên cạnh ghi dải M/S/T/C/D và cơ chế latch.
- FX1S có T32–T62 đổi bước theo M8028. FX1N tách vùng EEPROM và giữ bằng tụ. Đọc ghi chú nguồn khi tra timer tích lũy và latch cố định FX2NC. Tiếp tục GĐ 5.4 theo GOAL_MAP.

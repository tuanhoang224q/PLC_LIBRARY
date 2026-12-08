# GOAL MAP – Thư viện tri thức AI lập trình PLC (dùng cho Claude)

> Cập nhật: 2026-12-07 (sau S07) · Registry: 775 tài liệu; 514 INDEXED / 42.679 trang / 65.680 đoạn; 101 DUP, 153 SKIP, 7 OLD_REV. Gói: 105 EXTRACTED, 12 OFFICE, 8 ZIP_DELETED.
> Quyết định đã chốt: không tải bù file lỗi, bỏ qua thư mục trống (05_DELTA, 06_ROCKWELL, 22_VIETNAM),
> làm lần lượt từng giai đoạn, đầu ra cần cả **Text (ST)** và **Ladder**, dùng cho Claude, không làm giao diện.

---

## 1. Quy tắc làm việc nhiều phiên

1. **Đầu mỗi phiên**: đọc `GOAL_MAP.md` → `tracking/SESSION_LOG.md` (phiên trước dừng ở đâu) → chạy `python tools/status.py`.
2. **Mỗi phiên chỉ làm 1 "gói việc"** ghi trong bảng giai đoạn bên dưới, không làm vượt.
3. **Mọi file đều đi qua `registry`** – không có file nào được xử lý nếu chưa có dòng trong registry.
4. **Cuối mỗi phiên**: cập nhật trạng thái trong registry + ghi 1 mục vào `SESSION_LOG.md` (làm gì, xong file nào, lỗi gì, phiên sau làm gì).
5. Không sửa/xóa file gốc trong `00_raw/`. Mọi kết quả sinh ra nằm ở thư mục khác.

---

## 2. Hệ thống checklist chống làm lại & chống trùng

### 2.1 Registry (`tracking/registry.csv`) – 1 dòng / 1 tài liệu
| Cột | Ý nghĩa |
|---|---|
| `doc_id` | 12 ký tự đầu sha256 (định danh duy nhất, không phụ thuộc tên file) |
| `sha256`, `path`, `size`, `pages` | Thông tin vật lý |
| `vendor`, `family`, `doc_type`, `lang` | Phân loại (điền ở giai đoạn 2) |
| `doc_code`, `revision` | VD Mitsubishi `JY997D16601` + `R` – để phát hiện bản cũ/mới |
| `priority` | A = sách lập trình/tập lệnh · B = truyền thông/motion/module · C = lắp đặt, phần cứng, catalog |
| `status` | Trạng thái hiện tại (xem 2.2) |
| `dup_of` | `doc_id` bản gốc nếu là bản trùng |
| `session` | Phiên gần nhất xử lý file này |
| `note` | Ghi chú lỗi, OCR, v.v. |

### 2.2 Vòng đời trạng thái của 1 file
```
NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED
          │            │
          └─ ERROR     ├─ DUP        (trùng, bỏ qua)
                       ├─ OLD_REV    (bản cũ hơn của cùng doc_code, chỉ giữ index, không trích xuất)
                       └─ SKIP       (priority C hoặc không liên quan – chỉ index, không làm L2)
```
Script luôn **chỉ lấy file có trạng thái chưa xong** cho bước hiện tại → chạy lại bao nhiêu lần cũng không làm lại.

### 2.3 Chống trùng 3 lớp
1. **Trùng tuyệt đối**: cùng sha256 → `DUP`.
2. **Cùng tài liệu, khác phiên bản**: cùng `doc_code` (VD `JY997D16601R` vs `JY997D16601P`) → giữ bản revision mới nhất, bản cũ → `OLD_REV`.
3. **Gần trùng** (khác tên, khác file nhưng cùng nội dung, VD bản dịch lại/scan lại): so dấu vân tay văn bản 3 trang đầu (simhash) → đưa vào danh sách cần người xác nhận.

### 2.4 File tải thêm sau này
- Thả file mới vào `00_inbox/` (không cần đặt tên chuẩn).
- Chạy `python tools/ingest.py` → tự hash, kiểm tra 3 lớp trùng, giải nén ZIP, chuyển vào đúng thư mục hãng, thêm dòng `NEW` vào registry, in báo cáo: *X file mới, Y trùng, Z bản cũ*.
- Phiên sau chạy lại các bước pipeline → chỉ file `NEW` được xử lý.

### 2.5 Checklist cho tri thức đã trích xuất (L2, L3)
- `tracking/instructions_done.csv` – lệnh nào của hãng/dòng nào đã trích xuất + đã kiểm tra.
- `tracking/templates_done.csv` – mẫu code nào đã có ST / Ladder / bản từng hãng / test.

---

## 3. Bản đồ giai đoạn (làm lần lượt)

Ký hiệu khối lượng: 🟢 script chạy tự động (nhẹ cho Claude) · 🟡 Claude đọc có chọn lọc · 🔴 Claude làm nặng (soạn/kiểm tra nội dung)

### GĐ 0 – Dựng nền móng · **1 phiên** 🟢 ✅ Xong ở S00
- [x] Tạo cấu trúc thư mục (`00_raw`, `00_inbox`, `10_processed`, `20_structured`, `30_templates`, `40_rules`, `50_eval`, `60_index`, `tools`, `tracking`)
- [x] Chuyển các thư mục hãng hiện có vào `00_raw/` (giữ nguyên tên), file .zip gốc ở root đưa vào `00_raw/_archives/`
- [x] Viết `tools/ingest.py`, `tools/status.py`, tạo `registry.csv` từ toàn bộ PDF hiện có
- [x] Giải nén 122 ZIP → đăng ký nội dung bên trong (PDF, project mẫu, thư viện .lib…)
- [x] Tạo `CLAUDE.md` (hướng dẫn tự đọc đầu phiên) + `SESSION_LOG.md`
- **Điều kiện xong**: `status.py` in ra đủ số file, 0 file ngoài registry.

### GĐ 1 – Trích xuất văn bản toàn kho · **2 phiên** 🟢
- ✅ Phiên 1.1 (S01): viết `tools/extract.py` (PDF → Markdown theo trang, giữ số trang, phát hiện trang scan cần OCR), chạy thử 20 file, kiểm tra chất lượng.
- ✅ Phiên 1.2 (S02): chạy toàn bộ (~44k trang, script chạy nền), xử lý file lỗi, thống kê file cần OCR.
- **Điều kiện xong**: mọi file ≠ `ERROR` ở trạng thái `EXTRACTED`.

### GĐ 2 – Phân loại & ưu tiên · **2 phiên** 🟡
- ✅ Phiên 2.1 (S03): script tự đoán `vendor/family/doc_type/doc_code/revision` từ tên file + trang bìa; chạy chống trùng lớp 2 và 3.
- ✅ Phiên 2.2 (S04): Claude rà soát bảng phân loại (~600 dòng, đọc trang bìa/mục lục), gán `priority` A/B/C.
- **Điều kiện xong**: tất cả file có `doc_type` + `priority`; danh sách priority A được chốt (dự kiến 60–100 tài liệu).

### GĐ 3 – Cắt đoạn & tạo chỉ mục tìm kiếm · **1–2 phiên** 🟢 ✅ Xong ở S05
- Cắt theo chương/mục (dùng mục lục PDF), gắn metadata, lưu `10_processed/chunks/*.jsonl`.
- Chỉ mục từ khóa SQLite FTS5 (`60_index/library.db`) – không phụ thuộc dịch vụ ngoài; vector index để sau.
- `tools/search.py "TON timer" --vendor mitsubishi --family FX5` chạy được.
- **Điều kiện xong**: mọi tài liệu đủ điều kiện `CLASSIFIED` chuyển sang `INDEXED`; 20 câu tra cứu mẫu trả đúng tài liệu trong top 5.
- **Kết quả S05**: 514 tài liệu / 42.679 trang → 65.680 đoạn; 292 tài liệu có mục lục; 20/20 câu tra cứu đạt, có kiểm tra trích dẫn trang. DUP/SKIP/OLD_REV không đưa vào chỉ mục.

### GĐ 4 – Chuẩn hóa định dạng Ladder & dữ liệu · **1 phiên** 🔴 ✅ Xong ở S06
Phải làm trước GĐ 5–6 vì Ladder là định dạng khó nhất.
- [x] Định nghĩa **Ladder trung gian (Ladder-IR)** dạng text/JSON: rung, tiếp điểm NO/NC, cuộn dây, nhánh song song, hộp lệnh (FB).
- [x] Quy tắc chuyển Ladder-IR → Mitsubishi IL (LD/AND/OUT, nhập được vào GX Works), → PLCopen XML LD (CODESYS), → mô tả LAD cho Siemens.
- [x] Định nghĩa schema JSON cho: lệnh (instruction), vùng nhớ (memory map), mã lỗi, module.
- **Điều kiện xong**: 3 ví dụ (start-stop, timer, counter) biểu diễn được ở ST + Ladder-IR + IL Mitsubishi.
- **S06**: `20_structured/schemas/` có 5 schema v1.0 và quy tắc chuyển; `30_templates/00_conformance/` có 3 ví dụ. 107 kiểm tra phần mềm đạt; 3 XML qua XSD PLCopen 2.01. Chưa kiểm thử import/compile IDE hoặc PLC thật. Registry vẫn INDEXED, chưa trích tri thức GĐ 5.

### GĐ 5 – Trích xuất tri thức có cấu trúc (L2) · **nhiều phiên** 🔴 ← khối lượng lớn nhất
**Hạn mức mỗi phiên**: **40–60 lệnh** *hoặc* **1 bảng vùng nhớ/mã lỗi của 1 dòng CPU** *hoặc* **~150–250 trang tham chiếu**.
Script tách sẵn trang chứa bảng lệnh → Claude chuẩn hóa thành JSON + kiểm tra → đánh dấu vào `instructions_done.csv`.

| Thứ tự | Nhóm | Tài liệu chính | Ước tính phiên |
|---|---|---|---|
| 5.1 | IEC 61131-3 / CODESYS / PLCopen (chuẩn gốc, dùng làm "trục" đối chiếu) | 15_CoDeSys, 17_PLCOPEN | 2–3 |
| 5.2 | Mitsubishi FX5 (iQ-F) | FX5_Program_Design + manual lệnh FX5 | 4–5 |
| 5.3 | Mitsubishi FX3 / FX1-FX2 (chỉ phần khác FX5) | FX3_Programming, FX1_FX2 | 2 |
| 5.4 | Siemens S7-1200/1500 | 03_SIEMENS | 3–4 |
| 5.5 | Veichi VC/VH | VC_Programming_Manual | 1–2 |
| 5.6 | Inovance | 12_INOVANCE | 1 |
| 5.7 | Omron | 04_OMRON | 2 |
| 5.8 | Panasonic | 09_PANASONIC | 2 |
| 5.9 | AutomationDirect | 14_AUTOMATIONDIRECT | 2 |
| 5.10 | Truyền thông (Modbus, CC-Link, Profinet, EtherCAT) | 18_COMMUNICATION + phần comm từng hãng | 2 |
| 5.11 | **Bảng đối chiếu giữa các hãng** (lệnh + vùng nhớ) | Tổng hợp từ 5.1–5.9 | 2 |
| | | **Tổng** | **~23–27** |

**Điều kiện xong mỗi nhóm**: JSON hợp lệ theo schema + kiểm tra ngẫu nhiên 10% đối chiếu với PDF (ghi số trang nguồn).

### GĐ 6 – Thư viện mẫu code (L3) · **~8–10 phiên** 🔴
**Hạn mức mỗi phiên**: **5–8 mẫu**, mỗi mẫu gồm: mô tả + I/O + ST + Ladder-IR + bản Mitsubishi + bản Siemens/CODESYS + test case.

| Phiên | Nhóm mẫu |
|---|---|
| 6.1 | Cơ bản: start-stop, đảo chiều, sao-tam giác, jog, tự giữ, nhấp nháy |
| 6.2 | Timer/counter ứng dụng, đèn giao thông, đếm sản phẩm |
| 6.3 | Tuần tự: state machine, SFC/step, trộn bồn, máy rửa |
| 6.4 | Analog: scale 4-20mA, lọc, cảnh báo ngưỡng, PID |
| 6.5 | Truyền thông: Modbus RTU/TCP master-slave |
| 6.6 | Biến tần: Veichi, Inovance, Mitsubishi FR, Siemens G120 |
| 6.7 | Motion: PLCopen MC_*, phát xung, servo |
| 6.8 | Hệ thống: alarm, Auto/Manual, recipe, đếm giờ chạy |
| 6.9–6.10 | Dự án mẫu tổng hợp (từ 21_PROJECTS, 20_TEXTBOOKS) |

### GĐ 7 – Quy tắc & bộ kiểm thử (L4) · **3 phiên** 🔴
- 7.1: `40_rules/` – quy tắc an toàn bắt buộc, chuẩn đặt tên, cấu trúc chương trình.
- 7.2: `50_eval/` – 100–150 đề bài (lấy từ sách giáo khoa + dự án) kèm đáp án và test case.
- 7.3: Công cụ kiểm tra: parser ST, kiểm tra Ladder-IR (cuộn dây trùng, thiếu interlock…), mô phỏng logic đơn giản bằng Python.

### GĐ 8 – Đóng gói cho Claude · **2 phiên** 🟡
- 8.1: MCP server: `search_manual`, `get_instruction`, `map_address`, `get_template`, `validate_code`, `convert_ladder`.
- 8.2: Skill/CLAUDE.md hướng dẫn quy trình lập trình PLC (hỏi I/O → chọn mẫu → sinh ST + Ladder → kiểm tra → trích nguồn); chạy bộ eval, ghi điểm cơ sở.

### GĐ 9 – Bảo trì (lặp lại khi có file mới) · **theo nhu cầu** 🟢
`00_inbox/` → `ingest.py` → chạy lại GĐ 1–3 (chỉ file `NEW`) → nếu priority A thì thêm vào hàng đợi GĐ 5.

---

## 4. Tổng quan

| GĐ | Nội dung | Số phiên |
|---|---|---|
| 0 | Nền móng, registry, giải nén | 1 |
| 1 | Trích xuất văn bản | 2 |
| 2 | Phân loại, ưu tiên, chống trùng | 2 |
| 3 | Chỉ mục tìm kiếm | 1–2 |
| 4 | Chuẩn Ladder-IR + schema | 1 |
| 5 | Tri thức có cấu trúc | 23–27 |
| 6 | Thư viện mẫu | 8–10 |
| 7 | Quy tắc + kiểm thử | 3 |
| 8 | Đóng gói MCP cho Claude | 2 |
| **Tổng** | | **~43–50 phiên** |

**Mốc dùng được sớm**: sau GĐ 3 (~6 phiên) Claude đã tra cứu được toàn kho có trích nguồn. Sau GĐ 5.2 + 6.1 đã sinh được code Mitsubishi FX5 cơ bản cả ST và Ladder.

---

## 5. Tiến độ
| GĐ | Trạng thái | Phiên hoàn thành |
|---|---|---|
| 0 | ✅ Xong | S00 |
| 1 | ✅ Xong – 770 tài liệu / 45.656 trang EXTRACTED | S01, S02 |
| 2 | ✅ Xong – 514 CLASSIFIED (A 57 / B 239 / C 218) | S03, S04 |
| 3 | ✅ Xong – 514 INDEXED / 65.680 đoạn; 20/20 câu tra cứu đạt | S05 |
| 4 | ✅ Xong – 5 schema + 3 ví dụ ST/IR/FX3U IL/XML; kiểm tra phần mềm đạt | S06 |
| 5 | 🟡 Đã xong 5.1, phạm vi 5.2 và 5.3. Tiếp theo 5.4 Siemens S7-1200/1500 | S07–S16 |
| 6 | ⬜ | |
| 7 | ⬜ | |
| 8 | ⬜ | |


### Bảo trì đường dẫn – 2026-12-07
- [x] Đồng bộ đường dẫn 269 tài liệu project sau khi bỏ tầng `_unzipped`; giữ nguyên doc_id và trạng thái xử lý.
- [x] Ghi nhận 6 ZIP project và 2 ZIP sao lưu đã xoá (`ZIP_DELETED`). 1.098 file project còn đủ theo số lượng gói; SHA-256 của 269 tài liệu khớp registry.
- Tại thời điểm bảo trì, giai đoạn kế tiếp là GĐ 3 (sau đó hoàn thành ở S05).


### GĐ 5.1 – chi tiết tiến độ
- [x] S07: gói 1 gồm 51 hàm/FB cơ bản từ IEC 61131-3 Common Elements (bản trích 1996), doc_id 63b123cc9026. Có schema, nguồn trang, ST và LD ký hiệu; 6/51 mẫu ngẫu nhiên đối chiếu ảnh PDF đạt, kiểm tra thêm 5 mục nhạy cảm.
- [x] S08: gói 2 thêm 40 bản ghi (NE, BCD, thời gian, timer/counter/RTC, ST, Motion đọc trục) và đối chiếu CODESYS Standard 3.5.22.0. Kiểm tra schema/nguồn đạt. Đối chiếu ảnh PDF 4/40 mục ngẫu nhiên đạt.
- [x] S09: gói 3 thêm 40 khối Motion và đối chiếu CODESYS SoftMotion. Kiểm tra schema/nguồn và mẫu ảnh PDF 4/40 đạt.
- [x] Chốt 5.1 với 131 bản ghi (84 IEC/ST, 47 Motion). Tiếp theo GĐ 5.2 Mitsubishi FX5.
- Nguồn mới trích một phần vẫn INDEXED; checklist cấp lệnh là điểm tiếp tục. Không chuyển cả tài liệu sang STRUCTURED/VERIFIED khi còn thiếu nội dung đã lên kế hoạch.


### Bảo trì 15_CoDeSys – 2026-12-07
- Project ở trực tiếp `00_raw/15_CoDeSys/<repository>/`; tra packages.csv.extracted_to. Ba ZIP ngoài đã xoá, ZIP lồng APPN0061 vẫn giữ. Bộ 5 file lồng đã giải nén vào thư mục cùng tên cạnh ZIP; đường dẫn registry và chỉ mục đã đồng bộ. Tiến độ tri thức vẫn S07: GĐ 5.1 gói 1.


### GĐ 5.2 – chi tiết tiến độ
- [x] S10 gói 1: 48 lệnh/biến thể FX5 từ JY997D55801-AC, trang PDF 120–164. Tiếp điểm, logic Ladder, coil, timer/counter, annunciator. Schema/nguồn đạt 48/48 và mẫu đối chiếu PDF đạt 5/48.
- [x] S11 gói 2: thêm 59 mục dịch bit/word, điều khiển sequence, CMP/ZCP, tăng/giảm và MOV/DMOV/BMOV/FMOV. Đạt schema/nguồn và 6/59 mẫu đối chiếu PDF.
- [x] S12 gói 3 đã bổ sung 60 mục có dấu, gồm 36 tiếp điểm so sánh, 12 so sánh khối và 12 phép cộng, trừ, nhân, chia. Kiểm tra schema và nguồn đạt 167/167 mục FX5. Đối chiếu ảnh PDF đạt 6/60 mẫu mới.
- [x] S13 gói 4 đã bổ sung 60 mục, gồm 28 biến thể số học, 16 lệnh logic word ba toán hạng, 8 chuyển đổi BCD và 8 thao tác đảo bit hoặc đổi byte. Schema và nguồn đạt 227/227 mục FX5. Đối chiếu ảnh PDF đạt 6/60 mẫu mới.
- [x] S14 gói 5 thêm 60 mục, gồm 16 chữ ký logic word dạng hai toán hạng, 12 lệnh xử lý bit và reset dải, 18 tiếp điểm so sánh 32 bit không dấu và 14 hàm/FB chuẩn. Schema và nguồn đạt 287/287 mục FX5. Đối chiếu ảnh PDF đạt 6/60 mẫu mới, cộng dồn 29/287.
- [x] Chốt phạm vi FX5 qua 5 gói theo kế hoạch. Tiếp theo là GĐ 5.3 về phần khác FX5 của Mitsubishi FX3 và FX1/FX2.
- Mở rộng FX5 khi cần gồm 18 tiếp điểm so sánh 16 bit không dấu và 36 biến thể so sánh khối (có dấu theo cạnh lên và không dấu) tại trang PDF 58–59, 195–197 và 208–213.

### GĐ 5.3 – Mitsubishi FX3 và FX1/FX2

- [x] S15 gói 1 hoàn thành bảng thiết bị FX3U gồm 32 vùng theo JY997D16601-R, kèm đối chiếu FX5U cho timer, counter, latch và thiết bị đặc biệt. Schema hợp lệ, khớp biên địa chỉ 32/32, đối chiếu ảnh PDF 4/32.
- [x] S16 gói 2 hoàn thành bảng đối chiếu FX1S, FX1N, FX2N và FX2NC. Có 3 hồ sơ với 57 vùng M/S/T/C/D theo manual lập trình và phần cứng đúng model. Schema hợp lệ, khớp biên 57/57 và đối chiếu ảnh PDF 6/57 mẫu.
- [x] Chốt phạm vi 5.3 sau hai gói, gồm bảng FX3U đối chiếu FX5U và bảng thiết bị FX1/FX2. Tiếp theo là 5.4 Siemens S7-1200/1500.

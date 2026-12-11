# GOAL MAP – Thư viện tri thức AI lập trình PLC (dùng cho Claude)

> Cập nhật: 2026-12-08 (sau S16, điều chỉnh thứ tự – xem mục 3A) · Registry: 775 tài liệu; 514 INDEXED / 42.679 trang / 65.680 đoạn; 101 DUP, 153 SKIP, 7 OLD_REV. Gói: 105 EXTRACTED, 12 OFFICE, 8 ZIP_DELETED.
> **2026-12-11: việc ưu tiên là mục 3B (thư viện chỉ tiếng Anh + giảm token), làm trước hàng đợi GĐ 5 còn lại.**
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

## 3A. Thứ tự thực hiện điều chỉnh (chốt 2026-12-08)

**Định hướng kiến trúc**: lõi là *File-based Knowledge* (JSON có schema, có nguồn trang). Thư viện được đóng gói cho Claude bằng *Agent Skills + MCP tools*. Phần tìm kiếm nâng lên *Hybrid* (từ khóa + ngữ nghĩa) **chỉ khi eval cho thấy cần**.
Lý do: với PLC, độ chính xác và khả năng kiểm chứng quan trọng hơn kiến trúc truy xuất phức tạp. Thư viện cần được dùng thật sớm và đo bằng eval.

**Thứ tự làm tiếp** (số hiệu giai đoạn gốc giữ nguyên; các bước mới có hậu tố .0 / 3.1):

| Bước | Gói việc | Số phiên | Trạng thái |
|---|---|---|---|
| 1 | **GĐ 8.0** – Skill + MCP tối giản (chỉ đọc dữ liệu đã có) | 1 | ✅ S17 |
| 2 | **GĐ 7.0** – Eval sớm 30–50 câu, đo điểm cơ sở | 1 | ✅ S18 – kết luận cần 3.1 |
| 3 | **GĐ 3.1** – Tìm kiếm bằng thuật ngữ tiếng Anh + alias từ manual | 1 | ✅ S19 – assisted 100%, không cần embedding |
| 4 | GĐ 5.4 → 5.10 theo bảng GĐ 5; mỗi gói hãng thêm luôn trường đối chiếu chéo (xem 5.11). Sau mỗi gói chạy `python tools/build_aliases.py` | ~14–17 | ⬜ ← **làm tiếp theo** |
| 5 | GĐ 6 thư viện mẫu, xen kẽ với GĐ 5 sau khi có 5.4 (Siemens) | 8–10 | ⬜ |
| 6 | GĐ 7.1–7.4: quy tắc, mở rộng eval, công cụ kiểm tra, vòng cập nhật có người duyệt | 3–4 | ✅ 7.1–7.3 S45; 7.4 S46 |
| 7 | GĐ 8.1–8.2 đầy đủ: thêm `get_template`, `validate_code`, `convert_ladder` | 1–2 | 🟡 8.1 ✅ S42 |

**Không làm** (đã cân nhắc, loại vì chi phí/rủi ro lớn hơn lợi ích):
- GraphRAG với graph DB hoặc trích thực thể tự động bằng LLM. Thay vào đó dùng **bảng đối chiếu JSON** giữa các hãng (lệnh, thiết bị, model ↔ manual), tiếp nối cách làm của S15/S16.
- Framework Agentic RAG riêng. Claude cùng MCP tools đã đảm nhận việc truy xuất nhiều nguồn.
- Tri thức tự tiến hoá không có người duyệt. AI không tự ghi vào `20_structured/` hay `30_templates/`. Mọi thay đổi phải đi qua validate và được người dùng chấp nhận.

---

## 3B. Chuyển thư viện sang CHỈ TIẾNG ANH + tối ưu token/truy xuất (chốt 2026-12-11) ← **ưu tiên trước hàng đợi GĐ 5 còn lại**

**Quyết định của người dùng**: thư viện chỉ hỗ trợ **tiếng Anh**. Dữ liệu tri thức, mẫu code, quy tắc, eval, thông báo/đầu ra của tool và chỉ dẫn cho agent đều viết bằng tiếng Anh; tham số tra cứu chỉ nhận tiếng Anh. Giao tiếp với người dùng trong chat vẫn bằng tiếng Việt (theo CLAUDE.md): Claude tự dịch câu hỏi sang thuật ngữ tiếng Anh khi gọi tool và dịch câu trả lời khi trình bày.
Lý do: manual nguồn là tiếng Anh nên thuật ngữ khớp chỉ mục FTS và alias; tiếng Việt có dấu tốn nhiều token hơn; bỏ được lớp so khớp tiếng Việt kém chính xác (ví dụ `get_template "sao tam giac"` trả cả `car_wash`, `tank_mixing`).

**Hiện trạng đo ngày 2026-12-11** (file còn chữ tiếng Việt / tổng): `20_structured` 942/1540 (917 JSON) · `30_templates` 358/623 · `40_rules` 6/6 · `50_eval` 65/96 · `tools` 92/157 (30 .py, 62 .json fixture) · skill 2/2 · `docs` 1/1.
Phản hồi MCP đo được: `get_instruction query=timer` 35 KB, `crossref_lookup TON→siemens` 25 KB, `get_template query` 23 KB, `get_instruction ADD` 19 KB, `list_sources` 7,6 KB, `map_address X10 FX3U` 5,2 KB (11 nguồn của cả bảng, mỗi nguồn lặp title + path).

**Nguyên tắc dịch (bắt buộc cho mọi gói L*)**
- Chỉ dịch trường văn bản tự do: `name`, `description`, `constraints`, `note`, `semantics.*`, `verification.method/limitations`, `examples[].code` dạng mô tả, README, vendor_*.md, chú thích trong code. **Không đổi** `id`, `mnemonic`, `doc_id`, số trang, địa chỉ, tên biến/định danh trong ST/IL/IR, giá trị số.
- Ưu tiên dùng **nguyên văn thuật ngữ của manual** (mở trang nguồn `10_processed/text/<nhóm>/<doc_id>.md`) thay vì dịch ngược từ tiếng Việt; đối chiếu ≥10% bản ghi với trang PDF như GĐ 5.
- `20_structured/` và `30_templates/` là tri thức đã duyệt → đi qua `tools/apply_proposal.py` (mỗi nhóm một lô đề xuất), **người dùng ghi `tracking/approvals.csv`**; AI không tự ghi approvals. Nếu `apply_proposal.py` chưa hỗ trợ lô lớn thì gói L1 mở rộng trước.
- Gộp làm sạch nhiễu vào cùng lô: ký tự `\u0007` (313 file trong `20_structured`), chuỗi tab trang `"1 2 3 4 S 6 7 8 9 10 11 12 13 14 A B C D |"` (80 mục `aliases_en.json`), alias bị cắt `…` (100 mục).
- Sau mỗi lô: `validate_knowledge.py --group <nhóm>` → `build_aliases.py` → `evaluate_mcp_tools.py` → eval (L5 trở đi dùng eval tiếng Anh). Không được tụt so với baseline.

**Gói việc (mỗi gói = 1 phiên)**

| Gói | Nội dung | Điều kiện xong | Trạng thái |
|---|---|---|---|
| L0 | **Kiểm tra ngôn ngữ trong CI**: script `tools/check_language.py` (đếm/chặn ký tự tiếng Việt theo thư mục, có allowlist cho `tracking/`, `GOAL_MAP.md`, `CLAUDE.md`, `00_raw/`, `10_processed/`); thêm vào `ci.py` ở chế độ báo cáo (chưa chặn). Ghi số đếm ban đầu vào `tracking/optimization/language_baseline.json` | CI chạy, có số đếm theo thư mục | ✅ S48 (1466/2426 file còn tiếng Việt) |
| L1 | **Tool + MCP tiếng Anh và gọn token** (làm chung vì cùng sửa một file): mọi thông báo/hint/note/lỗi trong `mcp_server.py`, `plc_templates.py`, `plc_lint.py`, `plc_validate.py`, `plc_convert.py`… sang tiếng Anh; nguồn gọn dạng `{"doc":"…","p":"90-93"}` + bảng `docs {doc_id: title}` một lần/phản hồi, bỏ `path`; tra theo `query` mặc định trả tóm tắt (`full=false`, `limit=5`); `crossref_lookup` trả tóm tắt hai phía; `map_address` chỉ trả nguồn của vùng khớp; gom `verification.limitations` lặp lại thành 1 `note`; `list_sources` chỉ số lượng + `gaps` ngắn (`detail=true` mới có category); JSON không thụt lề; `get_template` có ngưỡng điểm, nhận id dạng `G01_star_delta` và `G01_basic/star_delta`; bỏ so khớp tiếng Việt. Cập nhật fixture/harness | `evaluate_mcp_tools.py` PASS; 6 lệnh đo ở trên giảm ≥60% byte; eval_v1 assisted không tụt | ✅ S48 (giảm byte: query tóm tắt −93%, ADD −83%, template search −97%, crossref −67%, list_sources −64%, map_address −58%; chưa dịch: từ đồng nghĩa tiếng Việt của plc_templates → L4, chuỗi emitter Siemens LAD trong `ladder_ir.py` → L4 cùng tái sinh export, công cụ pipeline và fixtures lint2/property/proposals/st → dọn ở L7) |
| L2 | **Dịch `20_structured/instructions/`** theo nhóm, mỗi phiên 1–2 nhóm (thứ tự: iec_61131_3_1996 + plcopen → mitsubishi_fx5 → siemens_s7_1200 + siemens_pid → veichi_vc → omron_cp1e → panasonic_fp0r → automationdirect_dl405) kèm làm sạch nhiễu. Ước tính 5–7 phiên | Nhóm đó 0 ký tự tiếng Việt, validator PASS, proposal đã apply | ✅ S48 (phần JSON): 4643 chuỗi dịch qua `tools/l2_translate.py`, KI-0063…0069 APPLIED (787 file, 5254 op), validate_knowledge 7/7 PASS, harness 305/305. Còn chữ Việt: README nhóm và S08–S14 `*.md` (~3,4 k ký tự) + nhiễu `aliases_en.json` → gộp L3. eval_v1 literal 83%→75%, assisted 100%→96% chỉ vì 84 câu hỏi tiếng Việt (I04, I05, I12 dùng truy vấn Việt); các câu tiếng Anh/keyword vẫn 100% → thay bằng eval_v2_en ở L5 |
| L3 | **Dịch `memory_maps/`, `error_codes/`, `crossref/`, `schemas/*.md`** (LADDER_IR_SPEC, CONVERSION_RULES, ANALOG_V1_NOTES) | `validate_memory_map.py` PASS, 0 tiếng Việt | ✅ S48: 24 file markdown dịch bằng Codex; KI-0070…0073 APPLIED (129 file, 1037 op); validate_knowledge/memory_map PASS, harness 305/305, ci quick 25/25. Còn nhiễu `aliases_en.json` (gộp L4/L5); eval_v1 gold đổi 10 tên vùng sang tiếng Anh |
| L4 | **Dịch `30_templates/`** (README, vendor_*.md, testcases mô tả, chú thích ST/IL) theo nhóm G01–G10, 2–3 nhóm/phiên; giữ nguyên định danh biến. Ước tính 4 phiên | `evaluate_templates.py` + `mutate_templates.py` PASS | ✅ S48: 3498 dòng markdown/testcases dịch qua `tools/l4_md.py` (112 file) + 1790 chuỗi ladder qua KI-0074 (76 `program.ladder.json`, 223 op, APPLIED); emitter Siemens tiếng Anh, export tái sinh 82 mẫu; evaluate_templates 2264/76, harness 305/305, ci quick 25/25. Còn chữ Việt: `G09…/pneumatic_pick_place_station/.build_s43.py` (script dựng cũ, dọn ở L7) |
| L5 | **`40_rules/` và `50_eval/`**: dịch quy tắc; tạo `eval_v2_en.json` (câu hỏi tiếng Anh, giữ đáp án/nguồn), đo lại baseline mới `tracking/eval_baseline_en.json`; bản tiếng Việt cũ chuyển sang lưu trữ, không xoá | Có baseline tiếng Anh; điểm assisted ≥ baseline cũ | ✅ S48: 849 chuỗi dịch (`l4_md.py --scope l5`, 70 file: `40_rules`, `eval_v2_en.json`, `eval_v0.json`, 30 đề code, README/retrieval/mcp_bench); `eval_v1.json` + `parts/B_items.json` lưu ở `50_eval/archive/`; baseline `tracking/eval_baseline_en.json` (84 câu): literal 95%, assisted 100%; eval_v0 literal 83%→93%; code 30/30 (232/232 ca); validate_rules 0 lỗi (đồng bộ tiêu đề md theo rules.json) |
| L6 | **Chỉ dẫn agent + khởi động phiên**: viết lại skill `plc-programming` bằng tiếng Anh, gọn ~4 KB (sửa đánh số 6/6a/6b/6c0/6c1/6c; quy tắc địa chỉ từng hãng chuyển vào `hint` của `map_address`); skill `library-autopilot` bằng tiếng Anh. Tách `GOAL_MAP.md` còn ~4 KB (quy tắc + hàng đợi), lịch sử chuyển nguyên văn sang `tracking/history/GOAL_MAP_HISTORY.md`; lưu các phiên cũ của `SESSION_LOG.md` (99 KB) theo giai đoạn; thêm `status.py --brief` in mục log cuối + gói kế tiếp; giữ một nguồn hàng đợi duy nhất | Đầu phiên đọc ≤ 6 KB; ablation/eval không tụt | ⬜ |
| L7 | **Bật chặn trong CI**: `check_language.py` chuyển sang chế độ lỗi cho các thư mục đã xong; skill/tool từ chối hoặc cảnh báo tham số không phải tiếng Anh | CI quick PASS với chặn bật | ⬜ |
| L8 | **Vệ sinh repo (cần người đồng ý từng việc vì xoá khỏi Git)**: bỏ `tools/tessdata/chi_sim` (44 MB, 0 tài liệu tiếng Trung), xem lại `jpn` (4 tài liệu ja), cân nhắc thêm `deu` (135 tài liệu tiếng Đức); đưa `tracking/_eval82`, `_prompts_s45`, `_prompts_s47`, `audit_s46` (296 file) và `50_eval/ablation/runs` (30 MB) ra khỏi Git hoặc nén; kiểm tra `eval_baseline.json` vs `eval_last.json` trùng | Người dùng duyệt danh sách; `.gitignore` cập nhật | ⬜ |

**Câu hỏi để người dùng chốt khi tới gói liên quan** (không tự quyết): (1) 135 tài liệu tiếng Đức vẫn giữ trong chỉ mục tìm kiếm hay loại (L1/L8)? (2) Tài liệu quản lý dự án (`CLAUDE.md`, `GOAL_MAP.md`, `SESSION_LOG.md`) có chuyển sang tiếng Anh không (mặc định giữ tiếng Việt vì người dùng đọc)?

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

#### GĐ 3.1 – Hybrid search (có điều kiện) · **0–2 phiên** 🟢
- **Chỉ làm khi** eval GĐ 7.0 cho thấy nhóm câu tiếng Việt hoặc diễn đạt theo ý có top-5 < 80%, hoặc thấp hơn nhóm câu từ khóa ≥ 15 điểm. Nếu không đạt điều kiện này thì ghi "bỏ qua" vào SESSION_LOG và chuyển bước.
- Phương án 1 (rẻ, làm trước): bảng thuật ngữ Việt–Anh `20_structured/glossary_vi_en.json`, dùng mở rộng truy vấn trong `search.py`.
- Phương án 2 (chỉ khi phương án 1 chưa đủ): embedding đa ngôn ngữ chạy cục bộ (ví dụ bge-m3), lưu cạnh `library.db`, trộn với FTS5 bằng Reciprocal Rank Fusion. Không dùng dịch vụ ngoài.
- **Điều kiện xong**: nhóm câu tiếng Việt/diễn đạt theo ý vượt ngưỡng trên; nhóm câu từ khóa không giảm điểm; `evaluate_search.py` vẫn đạt 20/20.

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
| 5.11 | **Bảng đối chiếu giữa các hãng** (lệnh + vùng nhớ) – làm dần: mỗi gói 5.4–5.9 ghi luôn lệnh/thiết bị tương đương với IEC và FX5; 5.11 chỉ còn tổng hợp và rà soát | Tổng hợp từ 5.1–5.9 | 1–2 |
| | | **Tổng** | **~23–27** |

**Điều kiện xong mỗi nhóm**: JSON hợp lệ theo schema + kiểm tra ngẫu nhiên 10% đối chiếu với PDF (ghi số trang nguồn).

### GĐ 6 – Thư viện mẫu code (L3) · **~8–10 phiên** 🔴
**Hạn mức mỗi phiên**: **5–8 mẫu**, mỗi mẫu gồm: mô tả + I/O + ST + Ladder-IR + bản Mitsubishi + bản Siemens/CODESYS + test case.

| Phiên | Nhóm mẫu |
|---|---|
| 6.1 ✅ S33 | Cơ bản: start-stop, đảo chiều, sao-tam giác, jog, tự giữ, nhấp nháy |
| 6.2 ✅ S34 | Timer/counter ứng dụng, đèn giao thông, đếm sản phẩm |
| 6.3 ✅ S35 | Tuần tự: state machine, SFC/step, trộn bồn, máy rửa |
| 6.4 ✅ S37 | Analog: scale 4-20mA, lọc, cảnh báo ngưỡng, PID |
| 6.5 ✅ S38 | Truyền thông: Modbus RTU/TCP master-slave |
| 6.6 ✅ S39 | Biến tần: Veichi, Inovance, Mitsubishi FR, Siemens G120 |
| 6.7 ✅ S40 | Motion: PLCopen MC_*, phát xung, servo |
| 6.8 ✅ S41 | Hệ thống: alarm, Auto/Manual, recipe, đếm giờ chạy |
| 6.9 ✅ S43 | Dự án mẫu tổng hợp từ 21_PROJECTS: 5 dự án `30_templates/G09_projects/` |
| 6.10 ✅ S44 | Dự án mẫu tổng hợp từ 20_TEXTBOOKS: 5 dự án `30_templates/G10_textbook_projects/` |

### GĐ 7 – Quy tắc & bộ kiểm thử (L4) · **1 + 3–4 phiên** 🔴
- **7.0 (làm sớm, ngay sau 8.0)**: `50_eval/` – 30–50 câu hỏi thực tế, trong đó ≥ 30% bằng tiếng Việt, ≥ 20% diễn đạt theo ý (không chứa mnemonic). Gồm 4 loại: tra lệnh/chữ ký, tra vùng nhớ/địa chỉ, khác biệt giữa dòng/hãng, viết đoạn code nhỏ (ST + Ladder). Mỗi câu có đáp án kèm `doc_id` + trang và tiêu chí chấm. Có script chấm `tools/evaluate_eval.py`. Ghi điểm cơ sở theo từng nhóm vào `tracking/eval_baseline.json`.
  - **Điều kiện xong**: chạy được trên MCP/Skill của 8.0; có điểm cơ sở cho từng nhóm; kết luận có cần GĐ 3.1 hay không.
- 7.1: `40_rules/` – quy tắc an toàn bắt buộc, chuẩn đặt tên, cấu trúc chương trình.
- 7.2: Mở rộng `50_eval/` lên 100–150 đề bài (lấy từ sách giáo khoa + dự án) kèm đáp án và test case.
- 7.3: Công cụ kiểm tra: parser ST, kiểm tra Ladder-IR (cuộn dây trùng, thiếu interlock…), mô phỏng logic đơn giản bằng Python.
- 7.4: Vòng cập nhật tri thức có kiểm soát. Câu eval sai → `tracking/knowledge_issues.csv` (nguyên nhân: thiếu dữ liệu / sai dữ liệu / truy xuất sai) → sửa → `validate_knowledge.py` → người dùng duyệt → chạy lại eval. Mức kiểm chứng chỉ được nâng từ `source_checked` lên `target_tested` khi có bằng chứng import/compile hoặc chạy PLC thật.

### GĐ 8 – Đóng gói cho Claude · **1 + 1–2 phiên** 🟡
- **8.0 (làm tiếp theo, trước 5.4)**: bản tối giản, chỉ đọc dữ liệu đã có.
  - MCP server `tools/mcp_server.py` với 3–4 tool: `search_manual` (bọc `search.py`), `get_instruction` (tra `20_structured/instructions/`), `map_address` (tra `20_structured/memory_maps/`), tuỳ chọn `list_sources`.
  - Skill quy trình lập trình PLC: hỏi PLC/dòng CPU và I/O → tra lệnh và vùng nhớ → sinh ST + Ladder-IR → kiểm tra bằng `ladder_ir.py validate` → trích nguồn `doc_id` + trang → nêu rõ giới hạn (chưa kiểm thử trên PLC thật). Nếu dữ liệu chưa có thì nói rõ, không đoán.
  - **Điều kiện xong**: Claude gọi được các tool từ một phiên mới; 5 câu thử (FX5, IEC, FX3U) trả lời đúng kèm nguồn; ghi các chỗ thiếu vào SESSION_LOG để định hướng GĐ 7.0.
- 8.1 ✅ S42: Bổ sung `get_template`, `validate_code` (IR + lint + test mô phỏng; ST viết tay chờ 7.3), `convert_ladder`. Harness `tools/evaluate_mcp_tools.py` 274/274.
- 8.2: Hoàn thiện Skill/CLAUDE.md theo kết quả eval đầy đủ; chạy bộ eval 7.2, ghi điểm so với điểm cơ sở 7.0. **✅ S45b: end-to-end 84 câu TB 0,972 (cite 81/84); 30 đề code Ladder 30/30 + ST 30/30; Skill/MCP đã chỉnh.**

### GĐ 9 – Bảo trì (lặp lại khi có file mới) · **theo nhu cầu** 🟢
`00_inbox/` → `ingest.py` → chạy lại GĐ 1–3 (chỉ file `NEW`) → nếu priority A thì thêm vào hàng đợi GĐ 5.

---

## 4. Tổng quan

| GĐ | Nội dung | Số phiên |
|---|---|---|
| 0 | Nền móng, registry, giải nén | 1 |
| 1 | Trích xuất văn bản | 2 |
| 2 | Phân loại, ưu tiên, chống trùng | 2 |
| 3 | Chỉ mục tìm kiếm (+ 3.1 Hybrid có điều kiện) | 1–2 (+0–2) |
| 4 | Chuẩn Ladder-IR + schema | 1 |
| 5 | Tri thức có cấu trúc | 22–26 |
| 6 | Thư viện mẫu | 8–10 |
| 7 | Eval sớm 7.0 + quy tắc, kiểm thử, vòng cập nhật | 1 + 3–4 |
| 8 | MCP/Skill tối giản 8.0 + đầy đủ | 1 + 1–2 |
| **Tổng** | | **~45–55 phiên** |

**Mốc dùng được sớm**: sau GĐ 3 (~6 phiên) Claude đã tra cứu được toàn kho có trích nguồn. **Sau 8.0 + 7.0 (S17–S18)** Claude tra được lệnh và vùng nhớ IEC/FX5/FX3 qua MCP, có điểm eval cơ sở. Sau GĐ 6.1 sinh được code Mitsubishi FX5 cơ bản cả ST và Ladder.

---

## 5. Tiến độ
| GĐ | Trạng thái | Phiên hoàn thành |
|---|---|---|
| 0 | ✅ Xong | S00 |
| 1 | ✅ Xong – 770 tài liệu / 45.656 trang EXTRACTED | S01, S02 |
| 2 | ✅ Xong – 514 CLASSIFIED (A 57 / B 239 / C 218) | S03, S04 |
| 3 | ✅ Xong – 514 INDEXED / 65.680 đoạn; 20/20 câu tra cứu đạt | S05 |
| 4 | ✅ Xong – 5 schema + 3 ví dụ ST/IR/FX3U IL/XML; kiểm tra phần mềm đạt | S06 |
| 5 | 🟡 Đã xong 5.1, 5.2, 5.3. 5.4 Siemens: gói 1–4 xong (102 lệnh S7-1200; vùng nhớ S7-1200, S7-200 SMART; S7-1500 định tính; PID + 57 mã lỗi). 5.5 Veichi: xong (264 lệnh, soft element VC1S/VC1, 65 mã lỗi). S30–S32: Omron 320 lệnh CP1E + vùng nhớ CP1H/CP1L; Panasonic 166 lệnh FP0R + vùng nhớ FP0R; AutomationDirect 100 IBox DL405 (hết manual). Inovance thiếu manual lệnh | S07–S16, S20–S32 |
| 6 | ✅ Xong 6.1–6.10. 6.1 xong: 6 mẫu cơ bản `30_templates/G01_basic/`. 6.2 xong: 10 mẫu timer/counter `30_templates/G02_timer_counter/` (đèn giao thông, ngã tư, đếm lô, đếm thùng/pallet, trễ tắt, nút đảo, khởi động/dừng tuần tự, giám sát kẹt, bôi trơn định kỳ). Test ST+IL, XSD đạt. 6.3 xong: 8 mẫu tuần tự `30_templates/G03_sequence/` (state machine 4 bước, rẽ nhánh chọn lọc, trộn bồn, gia nhiệt-khuấy, máy giặt, rửa xe, chuỗi xi lanh A+B+B−A−, trạm khoan). S36: mở rộng Ladder-IR profile analog_v1 (INT/DINT/REAL, so sánh, MOVE, số học, chuyển kiểu, LIMIT) + 3 ví dụ conformance analog. 6.4 xong: 9 mẫu analog `30_templates/G04_analog/` (scale 4–20 mA REAL và số nguyên, lọc bậc 1, trung bình trượt, cảnh báo ngưỡng có trễ, trip cao-cao, bơm theo mức, gia nhiệt on/off, PI). 6.5 xong: 8 mẫu Modbus `30_templates/G05_comm/` (poll RTU vòng tròn, timeout/retry, TCP client chu kỳ, heartbeat, slave handshake lệnh, slave setpoint/status word, ghép DINT 2 register, chẩn đoán lỗi) – tầng ứng dụng quanh driver trừu tượng + vendor_comm.md. 6.6 xong: 8 mẫu biến tần `30_templates/G06_drive/` (thuận/nghịch, giám sát trạng thái, dựng control word, giải mã status word, tự reset lỗi có giới hạn, mất liên lạc, chọn tốc độ preset, dốc tần số) – adapter VFD trừu tượng + vendor_drive.md; bit/thanh ghi Veichi/Inovance/G120 chờ manual biến tần. 6.7 xong: 8 mẫu motion `30_templates/G07_motion/` (power/reset, jog, home, MoveAbsolute handshake, giới hạn mềm, Stop/Halt, scale xung kiểu DRVA, tay gắp 2 trục) – trục trừu tượng kiểu PLCopen + vendor_motion.md; qua đột biến hệ thống `tools/mutate_templates.py`. 6.8 xong: 9 mẫu hệ thống `30_templates/G08_system/` (alarm tự giữ/Ack/Silence, first-out, Off/Manual/Auto dừng chu kỳ có kiểm soát, máy trạng thái kiểu PackML rút gọn, nạp recipe, sửa/kiểm recipe, đếm giờ chạy, đếm lần khởi động/chặn khởi động dày, luân phiên bơm duty/standby); đột biến `--all` (coil set/reset, move, compare), mọi đột biến lọt có lý do tương đương. 6.9 xong: 5 dự án tích hợp `30_templates/G09_projects/` (băng tải Auto/Manual giám sát kẹt, mức bồn bơm/van, động cơ DOL lỗi + HMI, trạm gắp đặt khí nén 14 bước, trạm bơm áp suất PI + VFD) từ 21_PROJECTS; đột biến `--all`, đột biến lọt đều tương đương. 6.10 xong: 5 dự án từ giáo trình `30_templates/G10_textbook_projects/` (motor đảo chiều có permissive/coast/còi, phễu đo siêu âm, làm sạch lưới chắn rác, cascade nhiệt độ-lưu lượng, điều khiển tỷ lệ pha trộn); nguồn là khái niệm trong sách nên phần thiết kế thêm ghi riêng | S33–S41, S43, S44 |
| 7 | 🟡 7.0 xong (44 câu). 7.1–7.3 xong S45: 60 quy tắc `40_rules/`, eval_v1 84 câu (assisted 99%) + 30 đề code có test, parser/interp ST, lint L013–L024 + plc_property. 7.4 xong S46: sổ lỗi `knowledge_issues.csv` (61 lỗi), `apply_proposal.py` có cổng duyệt, `verification_levels.py` (0 mục target_tested) | S18 |
| 8 | 🟡 8.0 xong: tools/mcp_server.py (4 tool) + Skill plc-programming; 5/5 câu thử đạt. 8.1 xong: 8 tool (thêm get_template, validate_code + lint 12 luật, convert_ladder), Skill dùng quy trình mẫu → kiểm tra → chuyển đổi; harness 274/274. Còn 8.2 | S17, S42 |
| 3.1 | ✅ Agent tra bằng tiếng Anh; alias tiếng Anh 372/418 lệnh lấy từ manual; eval assisted 100% | S19 |
| 3B | 🟡 Chuyển thư viện sang chỉ tiếng Anh + tối ưu token (L0–L8, xem mục 3B). L0–L5 xong; tiếp theo L6 | S48 |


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

### GĐ 5.4 – Siemens S7-1200/1500
- [x] S20 gói 1: 56 lệnh S7-1200 chương 8.1–8.5 (2858fe1bb0a9 tr.193–224), validator PASS, đối chiếu PDF 6/56. Bảng đối chiếu chéo `20_structured/crossref/instruction_equivalents.json`. Trích bằng Codex, Claude rà soát.
- [x] S21 gói 2: 46 lệnh chương 8.6–8.10 (tr.227–302), tổng 102; validator PASS, đối chiếu PDF 6/46. Phần phức tạp (Serialize, Scatter/Gather, Variant, Array, legacy) để gói tùy chọn.
- [x] S22 gói 3: bảng vùng nhớ S7-1200 `20_structured/memory_maps/siemens_s7_1200_memory.json` (6 region I/Q/I:P/Q:P/M theo model; 2858fe1bb0a9 tr.25–28, 62–64, 81–95, 528) + đối chiếu FX3U/FX5U. `map_address` hiểu byte.bit/B/W/D/:P/DB; `tools/validate_memory_map.py` PASS 5/5 map. Đối chiếu PDF 8 nhóm số liệu khớp. Manual không nêu dải số DB → không tạo region DB.
- [x] S23 gói 3b: `siemens_s7_200_smart_memory.json` (37 region theo model, e01b21f7169d tr.67–76, 137–138, 865–907) + S7-1500 định tính từ Programming Guideline (fed04eaddbee tr.13–19, 61–66, 99). Chưa có System Manual S7-1500 nên chưa có dải I/Q/M. Validator PASS 6/6.
- [x] S24 gói 4: PID_Compact V2/V3, PID_3Step V2, PID_Temp (8a53125452ab tr.245–430) → `instructions/siemens_pid/` (3 lệnh, 75 operand) + `error_codes/siemens_pid/` (57 ErrorBits). MCP thêm `get_error_code`. Validator PASS, mã lỗi khớp nguồn 57/57.
- [ ] Gói tùy chọn sau: PID basic functions (CONT_C/CONT_S/TCONT_*), hàm 11.5–11.12 (Polyline, SplitRange, Ramp, Filter), Motion S7-1500 (9c929f5727b6).

### GĐ 5.5 – Veichi VC/VH
- [x] S25 gói 1: 60 lệnh VC (8d9225e42bea tr.70–107: chương 5 và 6.1–6.2.8, tới XCH) → `instructions/veichi_vc/`; đối chiếu chéo +24 dòng (tổng 105), validator PASS, đối chiếu PDF 6/60.
- [x] S26 gói 2: `memory_maps/veichi_vc_devices.json` (33 region VC1S/VC1, 8d9225e42bea tr.25, 31, 48–58, 341–342, 357–358): X/Y bát phân, T 100/10/1 ms, C 16/32 bit/high-speed, M/S/C/D giữ theo System block. Không tạo R và VC2/3/5 (Planning). map_address lọc model VC1S/VC1; validator PASS 7/7.
- [x] S27 gói 3: 46 lệnh 6.2.9–6.4.20 (DXCH → DEG, 8d9225e42bea tr.107–130): stack/FIFO/LIFO/WSFR/WSFL, số học nguyên 16/32 bit, số thực và lượng giác. Nhóm có 106 bản ghi, crossref 143 dòng, validator PASS, eval 100%.
- [x] S28 gói 4: 47 lệnh 6.5.1–6.5.17, 6.6, 6.7, 6.8.1–6.8.8 (DTI → EROMWR, tr.130–158). Nhóm có 153 bản ghi, crossref 182 dòng, validator PASS, eval 100%.
- [x] S29 gói 5 (3 luồng Codex song song): 111 lệnh: ATI/LCNV/RLCNV, PR/TKY, 6.9–6.23 (tr.137–263). Nhóm có 264 bản ghi, phủ hết chương 5–6. Crossref 283 dòng, validator PASS, eval 100%.
- [x] Sửa nhỏ S27 (theo rà chéo luồng Codex 2): thêm số hiệu cờ SM80/81/82 (tr.69, 344) cho WSFR, DSUM, RSQT, POWER, DEG; WSFR thêm kết quả D100–D109, RSQT thêm đầu vào 10000.2. (S30 luồng A)
- [x] S30: mã lỗi VC `error_codes/veichi_vc/` 65 mã (37 hệ thống Appendix E tr.375–376, 19 Modbus Appendix D tr.374, 9 bit SD105/125/145 tr.361–365). Khớp số mã với bảng nguồn. **Chốt 5.5.**

### GĐ 5.6–5.9 – S30 (5 luồng Codex song song)
- [~] 5.6 Inovance: **BỎ QUA theo quyết định người dùng 2026-12-10** (không tải manual, không làm; không tính vào phần còn lại của GĐ 5). Ghi chú cũ: kho chỉ có 2 hướng dẫn phần cứng (Easy320 40ed6fcc29a3, H3U-XA c4649808d19c, tổng 77 trang), không có bảng lệnh hay soft element. Cần tải Programming Manual H3U/Easy rồi mới làm.
- [x] 5.7 Omron gói 1: 56 lệnh CP1E (a06e9257be1d tr.41–68, LD → SETA/RSTA) `instructions/omron_cp1e/`; bảng vùng nhớ CP1H/CP1L `memory_maps/omron_cp1_memory.json` (54e35e85ab3a, 14 region), map_address nhận CIO/W/H/A/T/C/D/TR/IR/DR. Gói tiếp: SETB/RSTB tr.69, Sequence Control, Timer/Counter, Comparison; vùng nhớ CP1E.
- [x] 5.8 Panasonic gói 1: 58 lệnh FP0R (cf83f16babc5 tr.38–185: chương 2–4 và so sánh 9.1–9.2) `instructions/panasonic_fp0r/`. Gói tiếp: 9.3 trở đi, chương 5–8, 10 Transfer; bảng vùng nhớ FP0R.
- [x] 5.9 AutomationDirect gói 1: 50 IBox DL405 (a2e86730511d tr.10–119, ANSCL → NETWX) `instructions/automationdirect_dl405/` + 125 hình ladder nguồn. Gói tiếp: CTRIO tr.120; bảng V-memory DL405 cần manual khác.
- [x] S31 (5 luồng): Omron CP1E gói 2: +108 lệnh (tr.69–126 SETB/RSTB, sequence control, timer/counter, so sánh bằng; tr.144–188 data movement/shift, ++/--), tổng 164. Còn: so sánh tr.127–143, BCD inc/dec + symbol math tr.189–220, rồi conversion tr.221+.
- [x] S31: Panasonic FP0R gói 2: +56 lệnh (chương 5–8, so sánh 9.3–9.9), tổng 114; bảng vùng nhớ `memory_maps/panasonic_fp0r_devices.json` (37 region C10–C32/T32/F32), map_address nhận R10F/WR10/DT90000. Còn: chương 10 Transfer tr.201 trở đi.
- [x] S31: AutomationDirect DL405 gói 2: +50 IBox (CTRIO → hết, tr.120–240), tổng 100, **hết manual IBox**. Còn: lệnh cơ bản và V-memory DL405 cần manual khác (DL405 User Manual).
- [x] S32 (5 luồng): Omron CP1E gói 3: +156 lệnh, tổng 320. Gồm 60 biến thể tiếp điểm so sánh <>/</<=/>/>= (tr.124–126, đủ 72 biến thể); so sánh thời gian/CMP/CPS/ZCP… tr.127–143; ++B/--B tr.189–193; cộng và trừ nhị phân không carry tr.194–205; conversion/logic/special math tr.221–264. Còn: trừ có carry/BCD, nhân, chia tr.206–220; số thực tr.265 trở đi.
- [x] S32: Panasonic FP0R gói 3: +52 lệnh (chương 10 Transfer 18, chương 11 số học nhị phân 18, chương 12 BCD 16; tr.201–318), tổng 166. Còn: chương 13 Data Comparison tr.319 trở đi.

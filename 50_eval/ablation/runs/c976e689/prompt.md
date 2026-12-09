# PLC_LIBRARY ablation task

## Instruction configuration A

The following text is the complete instruction configuration assigned to this run.

## CLAUDE.md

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


## Git (2026-12-08)
- `60_index/library.db` và `10_processed/chunks/` KHÔNG đưa vào Git (sinh lại được). Sau khi clone: `python tools/index_library.py --session Sxx --rebuild`.
- Không commit `__pycache__/`, `*.log`, `tracking/logs/`, `.vs/`, `.claude/settings.local.json` (xem `.gitignore`).
- GitHub chặn file >100 MB; file >50 MB bị cảnh báo. Kiểm tra trước khi thêm tài liệu lớn.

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
- FX1S có T32–T62 đổi bước theo M8028. FX1N tách vùng EEPROM và giữ bằng tụ. Đọc ghi chú nguồn khi tra timer tích lũy và latch cố định FX2NC.

## Thứ tự mới (chốt 2026-12-08) – xem GOAL_MAP mục 3A
- **GĐ 8.0 xong ở S17.** MCP server `plc-library` (`tools/mcp_server.py`, đăng ký trong `.mcp.json`) có 4 tool chỉ đọc: `list_sources`, `get_instruction`, `map_address`, `search_manual`. Thử không cần Claude: `python tools/mcp_server.py call <tool> '<json>'`. Skill quy trình nằm ở `.claude/skills/plc-programming/SKILL.md`. Khi thêm nhóm dữ liệu mới vào `20_structured/` thì server tự đọc; cập nhật câu `not_covered_yet` trong `list_sources`.
- **GĐ 7.0 xong ở S18.** Bộ đề `50_eval/eval_v0.json` (44 câu) chấm bằng `python tools/evaluate_eval.py`; điểm cơ sở ở `tracking/eval_baseline.json`. Sau mỗi thay đổi tìm kiếm phải chạy lại và so với baseline; không sửa đáp án để nâng điểm. Kết luận: **cần GĐ 3.1** (search_manual không tìm được bằng tiếng Việt; bản ghi lệnh thiếu alias tiếng Anh/đồng nghĩa). Gói tiếp theo là GĐ 3.1.
- **GĐ 3.1 xong ở S19.** Chính sách: người dùng nói tiếng Việt, agent tra cứu bằng thuật ngữ tiếng Anh/mnemonic. `tools/build_aliases.py` sinh `20_structured/instructions/aliases_en.json` (alias tiếng Anh lấy từ manual nguồn, có doc_id + trang). **Chạy lại script này sau mỗi gói GĐ 5 có thêm bản ghi lệnh**, rồi chạy `evaluate_eval.py`. Eval assisted 100% (`tracking/eval_s19.json`).

## GĐ 5.4 Siemens – S20 gói 1
- 56 lệnh S7-1200 trong `20_structured/instructions/siemens_s7_1200/` (đọc README nhóm). Đối chiếu chéo IEC ↔ FX5 ↔ S7-1200 ở `20_structured/crossref/instruction_equivalents.json`; gói sau thêm dòng vào file này, chỉ dùng id có thật.
- Quy trình dùng Codex để giảm token: Claude viết prompt (phạm vi trang, schema, file được phép sửa) → `codex.exe exec -C <repo> -s workspace-write -o <out> - < prompt` (bản trong extension VS Code `openai.chatgpt`) → Claude tự chạy lại validator trên repo thật, đối chiếu ≥10% bản ghi với PDF, `build_aliases.py`, `evaluate_eval.py`. Sandbox Codex không đọc được `library.db`.
- `validate_knowledge.py` chấp nhận mnemonic ký hiệu (=, <>, >=…). S21 gói 2: thêm 46 lệnh chương 8.6–8.10, nhóm có 102 bản ghi. Gói tiếp theo: vùng nhớ S7-1200 (I/Q/M/DB, retentive) → `20_structured/memory_maps/`.
- Thứ tự gốc: **GĐ 7.0**: eval sớm 30–50 câu có câu tiếng Việt. Tiếp theo **GĐ 3.1** Hybrid search, chỉ làm nếu eval yêu cầu. Cuối cùng mới quay lại GĐ 5.4 Siemens.
- Không dựng GraphRAG/graph DB hay framework agentic riêng. Không để AI tự ghi tri thức khi chưa qua validate và người dùng duyệt.

## GĐ 5.4 Siemens – S22 gói 3 (vùng nhớ)
- Bảng `20_structured/memory_maps/siemens_s7_1200_memory.json` (`addressing: byte_bit`, start/end là **địa chỉ byte**). Đọc `S22_SIEMENS_S7_1200_MEMORY_AREAS.md` để tra system/clock memory, retentive và đối chiếu FX3U/FX5U.
- `map_address` nhận I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1 (có hoặc không có `%`). Không có region DB/L vì manual không nêu dải. Kiểm tra mọi bảng vùng nhớ bằng `python tools/validate_memory_map.py`.

## GĐ 5.4 Siemens – S23 gói 3b
- `siemens_s7_200_smart_memory.json`: region có `addressing: element` cho T/C/HC/AC (start/end là số phần tử). `map_address` lọc theo model (vd family "SR30"). Đọc `S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md`: SR30 có VB12287 (E.5) và VB12281 (Retentive Ranges), S7-1500 chỉ có khác biệt định tính.
- Agent phụ: chỉ dùng Codex (người dùng chốt 2026-12-08).

## GĐ 5.4 Siemens – S24 gói 4 (PID)
- Lệnh `20_structured/instructions/siemens_pid/` (PID_Compact V2/V3, PID_3Step V2, PID_Temp). Mã lỗi ở thư mục mới `20_structured/error_codes/siemens_pid/` (57 ErrorBits, mỗi mã một file, theo error_code.schema). Kiểm tra: `python tools/validate_knowledge.py --group siemens_pid --kind error_code`.
- MCP có tool thứ 5 `get_error_code`. Nhóm mã lỗi mới đặt trong `error_codes/<group>/` thì server tự đọc.

## GĐ 5.5 Veichi VC – S25 gói 1
- 60 lệnh trong `20_structured/instructions/veichi_vc/` từ 8d9225e42bea tr.70–107 (chương 5 và 6.1–6.2.8, tới XCH). Đọc README nhóm. Manual chỉ có IL/LD, không có ST. Bảng soft element có ô gộp, đọc constraints của operand.
- Gói tiếp: bảng soft element VC (chương 3) vào `memory_maps/`, sau đó lệnh từ DXCH (tr.107).

## GĐ 5.5 Veichi VC – S26 gói 2
- Bảng `20_structured/memory_maps/veichi_vc_devices.json` chỉ có VC1S/VC1; truyền model vào family của `map_address` (vd "VC1S"). X/Y là bát phân. Đọc `S26_VEICHI_VC_SOFT_ELEMENTS.md` để tra time base T, loại C, Saving Range và chênh lệch manual. Không có region R/VC2/3/5.

## GĐ 5.5 Veichi VC – S27 gói 3
- veichi_vc có 106 lệnh (tới 6.4.20 DEG, tr.130). Lệnh 32 bit (D…) và số thực (R…) là bản ghi riêng. Manual có lỗi in ở điều kiện lỗi SQT/DIV và ví dụ DMUL; đọc constraints trước khi dùng. Gói tiếp: 6.5 Value conversion (tr.130).

## GĐ 5.5 Veichi VC – S28 gói 4
- veichi_vc có 153 lệnh (tới 6.8.8 EROMWR, tr.158). FROM/TO/DFROM/DTO chỉ dùng cho VC2/VC3/VC5. Số hiệu cờ chung: Zero SM80, Carry SM81, Borrow SM82 (tr.69, 344); SM85 chọn chế độ ASCII.
- Có thể chạy song song luồng Codex thứ 2 với `-s read-only` để rà chéo (không ghi repo); luồng ghi repo chỉ chạy một.

## GĐ 5.5 Veichi VC – S29 gói 5
- veichi_vc có 264 lệnh, phủ hết chương 5–6 (tới 6.23, tr.263). Tiếp điểm so sánh 6.16 là veichi_vc_ld_cmp/and_cmp/or_cmp (kèm ldd/ldr…); veichi_vc_ld/and/or là tiếp điểm cơ bản. Nhiều lệnh chỉ dùng cho VC2/VC3/VC5.
- Chạy song song nhiều luồng Codex ghi: chia phạm vi không chồng nhau; mỗi luồng chỉ tạo file riêng và ghi phần dùng chung vào tracking/_parallel/; Claude gộp, đổi tên file trùng, validate, rồi xóa thư mục tạm.

## GĐ 5.5–5.9 – S30 (5 luồng Codex song song)
- Veichi xong 5.5: thêm `error_codes/veichi_vc/` 65 mã. Nhóm lệnh mới `omron_cp1e` (56), `panasonic_fp0r` (58), `automationdirect_dl405` (50, hình nguồn ở `figures/`). Bảng `memory_maps/omron_cp1_memory.json` CP1H/CP1L; map_address nhận địa chỉ Omron (CIO 0.00, W5.03, D200, T0000; family "CP1H"/"CP1L").
- Mnemonic có ký hiệu (ST/, OR↑, ST=) là bản ghi riêng; get_instruction ưu tiên khớp nguyên văn. Inovance chưa có manual lệnh trong kho.
- Song song 5 luồng: mỗi luồng một hãng/thư mục; validator chạy `--no-report`; Claude gộp `tracking/_parallel/` → instructions_done.csv, crossref, `tracking/sNN_review_sample.json`, rồi xoá thư mục tạm. Kiểm tra mọi file nguồn trỏ vào `_parallel` trước khi xoá.

## GĐ 5.7–5.9 – S31 gói 2
- omron_cp1e 164 lệnh, panasonic_fp0r 114 lệnh + `memory_maps/panasonic_fp0r_devices.json` (map_address: R10F = word 10 bit F, family "FP0R"/"C32"/"T32"), automationdirect_dl405 100 IBox (hết manual). Chỗ dừng ghi ở README từng nhóm và GOAL_MAP.
- Codex trên Windows hay biến "–" thành "?": sau mỗi đợt grep `[0-9A-Za-z]\?[0-9A-Za-z]` trong 20_structured rồi sửa. Khi gộp crossref chỉ nối phần ghi chú mới (nhiều luồng cùng mở rộng một dòng).

## GĐ 5.7–5.8 – S32 gói 3
- omron_cp1e 320 lệnh (đủ 72 tiếp điểm so sánh, so sánh thời gian =DT…, chuyển đổi/logic tới tr.264), panasonic_fp0r 166 lệnh (tới hết chương 12). Bản ghi FP0R phân biệt chữ ký bằng số F (vd panasonic_fp0r_f32_div); get_instruction tìm theo mnemonic "F32" với family "FP0R".
- Không có W480 trong kho nên chưa có bảng vùng nhớ CP1E. Review gộp ở tracking/s32_review_sample.json.

## GĐ 6.1 – S33 mẫu cơ bản
- 6 mẫu trong `30_templates/G01_basic/` (đọc README nhóm). Chỉ sửa `program.ladder.json` rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`; không sửa tay các file sinh ra.
- Kiểm tra: `python tools/evaluate_templates.py --group G01_basic` (test case trong testcases.json chạy trên mô hình ST và IL) và `powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G01_basic -Expected 6 -ReportPath tracking\template_xml_validation.json`. Checklist ở tracking/templates_done.csv (software_checked).
- Quy ước: StopOK/OverloadOK là TRUE khi khoẻ; dừng ưu tiên; tải loại trừ nhau bắt buộc có khoá chéo cứng. Profile core_scan_v1 không có cạnh, so sánh hay số học; mẫu cần những thứ đó phải mở rộng Ladder-IR trước.

## GĐ 6.2 – S34 mẫu timer/counter
- 10 mẫu trong `30_templates/G02_timer_counter/` (đọc README nhóm). Kiểm tra: `python tools/evaluate_templates.py --group G02_timer_counter` và `evaluate_ladder_xml.ps1 -Folder 30_templates\G02_timer_counter -Expected 10 -ReportPath tracking\template_xml_validation_g02.json`.
- Luồng song song dùng `evaluate_templates.py --only <id...> --no-report`. Cạnh lên dựng bằng bit nhớ scan trước; trễ tắt dựng bằng TON. Đèn giao thông chỉ cho học tập/sa bàn.
- Codex có thể từ chối đề tài nghe "nhạy cảm" (đèn giao thông): ghi rõ bối cảnh học tập và giới hạn an toàn trong prompt.

## GĐ 6.3 – S35 mẫu tuần tự
- 8 mẫu trong `30_templates/G03_sequence/` (đọc README nhóm). Kiểm tra: `python tools/evaluate_templates.py --group G03_sequence` và `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G03_sequence -Expected 8 -ReportPath tracking\template_xml_validation_g03.json`.
- Bước dựng bằng bit one-hot SET bước sau/RST bước hiện tại, có Idle, timeout bước → Alarm tự giữ. GĐ 6.4 Analog cần mở rộng Ladder-IR (so sánh/số học) trước.
- Tài liệu Omron CP1E Software User's Manual mới ở trạng thái NEW; extract → classify → index trước khi làm bảng vùng nhớ CP1E.

## Ladder-IR analog_v1 – S36 (hạ tầng cho GĐ 6.4)
- Schema 1.1, `"profile":"analog_v1"`: INT/DINT/REAL, compare, move, math, convert, LIMIT. Đọc `20_structured/schemas/ANALOG_V1_NOTES.md` trước khi viết mẫu analog. Ba ví dụ `30_templates/00_conformance/analog_*` là kiểm tra hạ tầng, không tính mẫu GĐ 6.4.
- FX3U: vùng tạm D7000–D7999, M7000–M7679 dành cho exporter; tối đa 226 so sánh REAL mỗi rung. REAL→INT/DINT cắt về 0 (manual tr.519–520 tự mâu thuẫn, cần kiểm trên PLC). Không dùng REAL EQ/NE; mọi DIV phải có EN chặn mẫu số 0.
- Kiểm tra: `evaluate_ladder.py` (151), `evaluate_templates.py --group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`. Review ở tracking/s36_review_sample.json.
- Codex qua cầu nối codex-chatgpt-web chế độ Automation: `-m chatgpt-web/gpt-6-sol -c model_reasoning_effort=xhigh`. Tối đa 5 lượt trình duyệt cùng lúc; luồng dài có thể hỏng khi nén ngữ cảnh, nên chia phạm vi nhỏ và ghi kết quả dần.

## GĐ 6.4 – S37 mẫu analog
- 9 mẫu trong `30_templates/G04_analog/` (đọc README nhóm). Kiểm tra: `python tools/evaluate_templates.py --group G04_analog` và `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G04_analog -Expected 9 -ReportPath tracking\template_xml_validation_g04.json`.
- Dải giá trị thô là giả định từng mẫu (vd FX5 analog board 4–20 mA → 0..3200). Nhịp lấy mẫu dựng bằng TON tự reset; Ts hiệu dụng ghi trong README mẫu. PI là mẫu học; thiết bị thật dùng FNC88/PID_Compact.
- `60_index/library.db` đã dựng lại ở S37 (không có trong Git). Sandbox Codex không đọc được DB: đưa sẵn doc_id + trang trong prompt, hoặc cho Codex đọc `10_processed/text/<nhóm>/<doc_id>.md` (dấu `<!-- page: N -->`).


## GĐ 6.5 – S38 mẫu Modbus
- 8 mẫu trong `30_templates/G05_comm/` (đọc README nhóm). Ladder-IR không có lệnh truyền thông: mẫu là tầng ứng dụng quanh driver trừu tượng (Drv* input/output); `vendor_comm.md` viết tay (không do exporter sinh) ánh xạ sang ADPRW/MB_MASTER/MB_CLIENT/MB_SERVER… có doc_id + trang. Hợp đồng Req mức/xung khác nhau từng mẫu.
- Kiểm tra: `python tools/evaluate_templates.py --group G05_comm` và `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G05_comm -Expected 8 -ReportPath tracking\template_xml_validation_g05.json`. CODESYS Modbus chưa có nguồn trong kho.
- Khi gộp templates_done_rows của Codex, kiểm cột codesys là program.plcopen.xml.

## GĐ 6.6 – S39 mẫu biến tần
- 8 mẫu trong `30_templates/G06_drive/` (đọc README nhóm). Adapter VFD trừu tượng (DrvRun/DrvRev/FreqRef 0,01 Hz/FaultReset ↔ DrvRunning/DrvFault/FreqOut/CommOK); `vendor_drive.md` viết tay ánh xạ FR IVDR/IVCK, USS_Drive_Control/USS_CTRL, VC MODRW, MD800.
- Bit/thanh ghi/scale Veichi, Inovance, G120 chưa có manual biến tần trong kho; trọng số control/status word trong mẫu chỉ là mô phỏng. Kiểm tra: `python tools/evaluate_templates.py --group G06_drive` và `evaluate_ladder_xml.ps1 -Folder 30_templates\G06_drive -Expected 8 -ReportPath tracking\template_xml_validation_g06.json`.
- README mẫu không được trỏ vào `tracking/_parallel/` (bị xoá sau gộp); trỏ `tracking/sNN_review_sample.json`.

## GĐ 6.7 – S40 mẫu motion
- 8 mẫu trong `30_templates/G07_motion/` (đọc README nhóm). Trục trừu tượng kiểu PLCopen (Ax*Exec giữ tới Done/Error/Aborted, hạ ≥1 scan); `vendor_motion.md` viết tay ánh xạ MC_*/SoftMotion, FX DSZR/ZRN/PLSV/DRVI/DRVA, S7-1200 PTO, Veichi VC/VC5. Inovance motion chưa có manual.
- Kiểm tra: `python tools/evaluate_templates.py --group G07_motion`, XSD `-Folder 30_templates\G07_motion -Expected 8 -ReportPath tracking\template_xml_validation_g07.json`, và **`python tools/mutate_templates.py --group G07_motion`** (bỏ từng contact trên coil phát lệnh; mọi đột biến lọt phải có lý do tương đương trong review).
- Không tin số đột biến Codex tự báo: luồng có thể tự chọn đột biến dễ, hoặc harness crash được đếm là "caught". Luôn tự đo bằng mutate_templates.py.

## GĐ 6.8 – S41 mẫu hệ thống
- 9 mẫu trong `30_templates/G08_system/` (đọc README nhóm): alarm, first-out, Off/Manual/Auto, máy trạng thái rút gọn, recipe nạp/sửa, giờ chạy, đếm khởi động, luân phiên bơm. Profile không retentive: giá trị cần giữ đi qua cổng Restore* + vùng latch/retentive mô tả trong `vendor_system.md`.
- Kiểm tra: `python tools/evaluate_templates.py --group G08_system`, XSD `-Folder 30_templates\G08_system -Expected 9 -ReportPath tracking\template_xml_validation_g08.json`, và **`python tools/mutate_templates.py --group G08_system --all --targets ".*"`** (`--all` đột biến cả coil set/reset, move, math, bỏ cả compare). Lý do tương đương ở tracking/s41_review_sample.json.
- Cầu nối ChatGPT hay ngắt luồng ("no activity 600 s", "model at capacity"): sản phẩm trên đĩa vẫn dùng được; yêu cầu luồng ghi notes ngay đầu và sau mỗi lô nhỏ.

## GĐ 8.1 – S42 (MCP có 8 tool)
- Tool mới: `get_template` (tìm mẫu tiếng Việt/Anh, lấy ST/IR/IL/XML/Siemens/testcases), `validate_code` (schema + ngữ nghĩa có path, lint `tools/plc_lint.py` L001–L012, chạy testcases trên mô hình ST + FX3U IL; MCP mặc định ẩn lint info) và `convert_ladder` (IR → 4 định dạng, kèm format_note/warnings). Module: `tools/plc_io.py` (dùng chung), `plc_templates.py`, `plc_lint.py`, `plc_validate.py`, `plc_convert.py`; mỗi module có `--self-test`.
- Hồi quy: `python tools/evaluate_mcp_tools.py` (274 kiểm tra, khoảng 2,5 phút) → tracking/mcp_tools_eval.json. Chạy lại sau khi sửa tool, mẫu hay exporter. File mẫu trên đĩa là CRLF (autocrlf), repo lưu LF: so nội dung sau khi chuẩn hoá xuống dòng.
- Lint trên mẫu hiện có 62 warning, đều có lý do trong tracking/s42_review_sample.json; thêm mẫu mới thì chạy `python tools/plc_lint.py --all-templates`. Chưa kiểm được ST viết tay (GĐ 7.3). washing_machine mất khoảng 36 s mỗi lần validate.
- `60_index/` bị mất lần nữa: dựng lại ở S42. Nếu search_manual báo thiếu DB thì chạy `python tools/index_library.py --session Sxx --rebuild`.
- Codex qua cầu nối: gpt-6.2-sol chỉ nhận effort `high`. Không kill luồng giữa chừng: tab trình duyệt vẫn giữ chỗ (tối đa 5). Khởi chạy các luồng đồng thời (người dùng chốt 2026-12-09, không cần giãn cách).

## GĐ 6.9 – S43 dự án mẫu tổng hợp
- 5 dự án sa bàn trong `30_templates/G09_projects/` (đọc README nhóm), thiết kế lại từ Project_01–05 của `00_raw/21_PROJECTS/`: băng tải, mức bồn, động cơ DOL + HMI, gắp đặt khí nén 14 bước, trạm bơm PI + VFD. Mỗi mẫu có `vendor_project.md` viết tay và mục "Khác bản gốc".
- Kiểm tra: `python tools/evaluate_templates.py --group G09_projects`, XSD `-Folder 30_templates\G09_projects -Expected 5 -ReportPath tracking\template_xml_validation_g09.json`, `python tools/mutate_templates.py --group G09_projects --all --targets ".*"` (pick_place khoảng 25 phút). Lý do tương đương ở tracking/s43_review_sample.json.
- Khi thêm mẫu: cập nhật số mẫu trong `tools/plc_templates.py --self-test` và `tools/evaluate_mcp_tools.py` (hiện 71, kèm conformance 77), rồi chạy lại harness (289).
- Luồng Codex hay bỏ dở bước đột biến với mẫu lớn: Claude phải tự đo. Lần này đo lại đã lộ 2 lỗ hổng test.

## GĐ 6.10 – S44 dự án mẫu từ giáo trình
- 5 dự án trong `30_templates/G10_textbook_projects/` (đọc README nhóm): motor đảo chiều permissive, phễu siêu âm, làm sạch lưới chắn rác, cascade nhiệt độ-lưu lượng, điều khiển tỷ lệ. Nguồn là khái niệm trong PLC Handbook (6a68d631c972) và Lessons (22256a8f4e25), không có Ladder sẵn: README có mục "Phần thiết kế thêm ngoài sách". **GĐ 6 xong.**
- Kiểm tra: `python tools/evaluate_templates.py --group G10_textbook_projects`, XSD `-Folder 30_templates\G10_textbook_projects -Expected 5 -ReportPath tracking\template_xml_validation_g10.json`, `python tools/mutate_templates.py --group G10_textbook_projects --all --targets ".*"`. Lý do tương đương ở tracking/s44_review_sample.json.
- Số mẫu trong `plc_templates.py --self-test` và `evaluate_mcp_tools.py` hiện 76 (82 kèm conformance); harness 304.
- Codex đôi khi thoát ngay chỉ với "kế hoạch" hoặc "chưa thực thi": chạy lại với dòng đầu "HÃY THỰC HIỆN NGAY bằng công cụ". Giữ bản prompt ngoài `tracking/_parallel` nếu cần dùng lại.

## GĐ 7.1–7.3 – S45 (5 luồng Codex)
- `40_rules/` (SAFETY, NAMING, PROGRAM_STRUCTURE, CODE_OUTPUT_CHECKLIST, `rules.json` 60 quy tắc): kiểm bằng `python tools/validate_rules.py`. Quy tắc không có nguồn PDF ghi `repo_convention`.
- Eval: `50_eval/eval_v1.json` (84 câu; baseline mới ở tracking/eval_baseline.json, baseline v0 giữ ở eval_baseline_v0.json; `evaluate_eval.py --eval 50_eval/eval_v1.json`, giới hạn nới tới 150 câu). Đề code: `50_eval/code/ce01–ce30` (task.json + testcases.json + reference.ladder.json), chấm `python tools/evaluate_code_eval.py [--answers <thư mục>] [--mutate-check]` (reference 30/30, đột biến bắt 88/103). Câu B37 (search_manual, Input_PER) là lỗi truy xuất thật, chưa sửa.
- ST viết tay: `tools/st_parser.py` + `tools/st_interp.py` (tập con CODESYS Standard; `--check-templates` 82/82 mẫu, 941 ca khớp mô hình cũ). `validate_code` (MCP) nhận `st_code` + `interface`. Chưa có định nghĩa FB tự viết, mảng, RETAIN.
- Lint thêm L013–L024 (97 warning/0 error trên 82 mẫu; L018 32 cảnh báo là output giao diện không dùng, đã xem xét ở tracking/s45_review_sample.json) và `tools/plc_property.py` (vét cạn/fuzz: mutex, stop, dao động, kẹt, xác định). Harness `evaluate_mcp_tools.py` 304/304.
- Prompt luồng giữ ở `tracking/_prompts_s45/`. Việc còn lại: 7.4 (knowledge_issues.csv + vòng duyệt), GĐ 8.2.

## GĐ 8.2 – S45b (đo end-to-end)
- Agent (Codex đóng vai, chỉ nhận câu hỏi) trả lời 84 câu eval_v1: điểm TB 0,972 (instruction 0,992; address 0,96; cross 0,943; manual 1,0; code 0,964), trích doc_id 81/84; kết quả ở tracking/eval_e2e_s45.json. Câu điểm thấp (A05, A10, C01, K05) phần lớn do chấm tự động chặt (K05 dùng SM412 thay vì TON, A05/C01 trích manual khác gold). 30 đề code: Ladder 232/232 ca, ST 30/30. Đề còn dễ (biến thể mẫu có sẵn) nên đây chỉ là chỉ báo yếu.
- Sửa nhờ ghi chú agent: `mcp_server.py call <tool> @file.json|-`; `search_manual` trả `fallback` khi không mở được DB; `validate_code` ST nhận `interface` dạng danh sách {name,type,role}; bộ chấm ST chỉ kiểm tên/kiểu với biến khai báo trong VAR thường; self-test plc_validate cập nhật 76 mẫu.
- Mẫu chạy Codex: tối đa 5 tab ChatGPT Web, khởi chạy đồng thời; luồng "model at capacity" thoát giữa chừng → chạy lại phần thiếu ở file riêng (T1b…). Còn: 7.4, và bộ đề code khó hơn.

## GĐ 7.4 – S46 (vòng cập nhật tri thức có kiểm soát)
- Sổ lỗi `tracking/knowledge_issues.csv` (`python tools/knowledge_issues.py ingest-eval|ingest-agent-notes|ingest-findings|list|show|set-status|report|check`; nguyên nhân missing_data/wrong_data/retrieval; 61 lỗi, 57 OPEN). Kiểm toán 170 bản ghi đối chiếu PDF (D 80, E 90): 32 phát hiện (cả trích dẫn nguồn đã đối chiếu), lưu ở `tracking/audit_s46/`. B37 (retrieval) vẫn OPEN.
- Sửa tri thức: đề xuất JSON theo `20_structured/schemas/knowledge_proposal.schema.json` → `python tools/apply_proposal.py validate|plan|apply|revert` (chỉ áp dụng khi `tracking/approvals.csv` có dòng duyệt của NGƯỜI; validator lỗi thì hoàn tác; log `knowledge_changes.csv`). AI không được ghi approvals.
- Mức kiểm chứng: `python tools/verification_levels.py check|report|promote`; chỉ lên `target_tested` khi có bằng chứng ở `tracking/evidence/` (schema evidence.schema.json) do người kiểm; hiện 1373 lệnh source_checked, 79 mẫu software_checked, 0 target_tested.
- 32 phát hiện kiểm toán đã được người dùng duyệt và áp dụng (S46), VERIFIED; B37 WONTFIX (check viết sai). File Lessons chia đôi ở `00_raw/20_TEXTBOOKS/_split_lessons/` (`tools/split_pdf.py join`), trích dẫn vẫn theo doc_id 22256a8f4e25 + trang file gốc. Giới hạn: approvals chưa có hash đề xuất; giao dịch chưa test riêng cho memory map/ladder/error code/rules.

---

## .claude/skills/plc-programming/SKILL.md

---
name: plc-programming
description: Quy trình lập trình PLC dựa trên PLC_LIBRARY. Dùng khi người dùng hỏi về lệnh PLC, địa chỉ thiết bị, vùng nhớ, timer/counter, hoặc nhờ viết, sửa, giải thích chương trình PLC (ST, Ladder, IL) cho Mitsubishi FX, IEC 61131-3/CODESYS, PLCopen Motion hay hãng khác. Đầu ra luôn có ST và Ladder, kèm nguồn doc_id + trang.
---

# Lập trình PLC với PLC_LIBRARY

Trả lời bằng tiếng Việt. Tri thức lấy từ MCP server `plc-library`, không lấy từ trí nhớ. Mỗi dữ kiện kỹ thuật (chữ ký lệnh, dải địa chỉ, đơn vị timer, latch) phải có nguồn `doc_id` + trang PDF.

## 1. Xác định bối cảnh (hỏi nếu thiếu, tối đa 1 lượt)
- Hãng và dòng CPU cụ thể (FX5U, FX3U, FX1S, S7-1200…). Khác dòng thì khác lệnh và dải địa chỉ.
- Với yêu cầu viết code: danh sách I/O (địa chỉ, NO/NC, ý nghĩa), trình tự hoạt động, điều kiện an toàn (dừng khẩn, quá tải, interlock).
- Nếu người dùng không trả lời thì giả định hợp lý và **ghi rõ giả định** ở đầu câu trả lời.

## 2. Tra cứu
**Ngôn ngữ**: người dùng hỏi bằng tiếng Việt, nhưng mọi tham số tra cứu phải viết bằng **tiếng Anh**: mnemonic (ZCP, TON, MC_Power) hoặc thuật ngữ đúng như trong manual (zone compare, on-delay timer, holding registers). Không truyền nguyên câu tiếng Việt vào `search_manual`, vì chỉ mục toàn văn là tiếng Anh. Nếu lần đầu không ra kết quả, thử lại bằng từ đồng nghĩa tiếng Anh, bớt từ, hoặc mnemonic. Câu trả lời cho người dùng vẫn viết bằng tiếng Việt.

1. `list_sources`: xem dòng CPU đó đã có dữ liệu cấu trúc chưa.
2. `get_instruction`: lấy chữ ký, toán hạng, kiểu dữ liệu, ngữ nghĩa và ràng buộc. Nếu không biết mnemonic thì dùng `query`. Một mnemonic có thể có nhiều chữ ký, nên chọn theo `family` và `operands`.
3. `map_address`: kiểm tra mọi địa chỉ dùng trong code (X/Y của FX là **hệ bát phân**: X10 nằm sau X7; timer khác bước thời gian theo dải; vùng latch). Siemens S7-1200 địa chỉ theo byte: I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1; `M100` kiểu Mitsubishi không tương đương `MB100`. S7-200 SMART: VB/VW/VD, AIW (byte chẵn), SM, T37/C10/HC0/AC0; truyền model vào family (vd SR30). Veichi VC: X/Y bát phân, family VC1S hoặc VC1; T0–209 100 ms, T210–251 10 ms, T252–255 1 ms.
4. `get_error_code`: tra mã lỗi đã chuẩn hóa (hiện có ErrorBits của PID_Compact/PID_3Step/PID_Temp). Mã tổ hợp được tách thành từng bit.
5. `search_manual`: dùng khi chưa có dữ liệu cấu trúc (Siemens, Omron, Panasonic, Veichi, Inovance, AutomationDirect…) hoặc khi cần chi tiết ngoài bản ghi. Dùng thuật ngữ tiếng Anh, ít từ (các từ nối AND).
6a. **Gọi tool qua dòng lệnh** (khi không có MCP): `python tools/mcp_server.py call <tool> @args.json` hoặc `... call <tool> -` (JSON qua stdin). Đừng truyền JSON nội dòng trong PowerShell (dấu nháy bị mất).
6b. **`search_manual` báo lỗi mở DB** (có trường `fallback`): tra `tracking/registry.csv` lấy doc_id rồi đọc `10_processed/text/<nhóm>/<doc_id>.md` (marker `<!-- page: N -->`); nói rõ đã dùng đường dự phòng. Máy có thể không có `rg`: dùng Select-String/Python.
6c0. `validate_code` với ST viết tay: `st_code` + `testcases` (+ `interface` tuỳ chọn: `{"inputs":["A"],"outputs":{"Y":"BOOL"}}` hoặc danh sách `[{name,type,role}]`). ST khai báo biến trong `VAR` thường vẫn được chấp nhận.
6c1. Trích nguồn đúng manual của **dòng CPU được hỏi** (FX5U ≠ FX3U ≠ FX2N): kiểm `family`/title của kết quả trước khi lấy doc_id.
6c. **Mọi câu trả lời tra cứu phải kết thúc bằng nguồn `doc_id` + trang**, kể cả khi dữ liệu đến từ bảng vùng nhớ/mẫu; lấy từ trường `sources` của kết quả tool. Địa chỉ không thuộc dòng đó (vd Q0.0 với FX3U, X18 vì bát phân) thì nói rõ vì sao không hợp lệ và nêu dạng đúng.
6. Không tìm thấy thì nói rõ "thư viện chưa có dữ liệu cho …", **không đoán** chữ ký lệnh hay dải địa chỉ.

## 3. Viết code
- **Tìm mẫu trước**: `get_template` với `query` (tiếng Việt hoặc Anh, vd "sao tam giác", "bơm luân phiên", "modbus timeout"). Có mẫu gần đúng thì lấy bằng `template_id` (mặc định trả README, ST, Ladder-IR, FX3U IL; `formats: "all"` lấy thêm PLCopen XML, Siemens LAD, testcases, vendor_notes) rồi chỉnh theo I/O của người dùng. Ghi rõ đã dựa trên mẫu nào.
- Không có mẫu: đọc `20_structured/schemas/LADDER_IR_SPEC.md`, `CONVERSION_RULES.md` (và `ANALOG_V1_NOTES.md` khi cần INT/DINT/REAL, so sánh, MOVE, số học) rồi viết Ladder-IR.
- Đầu ra gồm:
  1. **Bảng I/O và biến**: địa chỉ, kiểu, ý nghĩa.
  2. **ST** (IEC 61131-3; ghi rõ profile: CODESYS hoặc GX Works3).
  3. **Ladder**: Ladder-IR JSON khi nằm trong phạm vi profile (contact NO/NC, nối tiếp/song song, coil normal/set/reset, TON, CTU), cộng thêm IL hoặc mô tả rung cho hãng đích. Nếu nằm ngoài phạm vi Ladder-IR thì mô tả rung bằng văn bản và nói rõ là chưa xuất được.
- An toàn: dừng khẩn và quá tải phải là tiếp điểm thường đóng (NC) ở phần cứng, xử lý như logic fail-safe; có interlock cho chiều thuận/nghịch; không dùng một coil ở hai rung; nêu rõ trạng thái khi mất nguồn hoặc khởi động lạnh.

## 4. Kiểm tra trước khi trả lời
- Có Ladder-IR thì gọi `validate_code` (truyền `ladder_ir`, kèm `testcases` nếu viết được vài ca kiểm thử theo định dạng testcases.json). Sửa đến khi `ok: true`; lint mức warning (thiếu khoá chéo, DIV chưa chặn 0, SET thiếu RESET...) phải sửa hoặc giải thích. ST viết tay: truyền `st_code` (kèm `testcases`) – parser + ngữ nghĩa + mô phỏng tập con CODESYS Standard (GĐ 7.3). Trước khi trả code, đối chiếu `40_rules/CODE_OUTPUT_CHECKLIST.md` và `40_rules/SAFETY.md`.
- Sinh ST, IL Mitsubishi, PLCopen XML, mô tả Siemens bằng `convert_ladder` từ IR đã hợp lệ, không chép tay; nêu lại các `warnings` và `format_note` cho người dùng.
- Đối chiếu từng địa chỉ bằng `map_address` và từng lệnh bằng `get_instruction`.

## 5. Trình bày
- Mục cuối **Nguồn**: liệt kê `doc_id`, tên tài liệu, trang.
- Mục **Giới hạn**: dữ liệu ở mức `source_checked` (đã đối chiếu manual), code **chưa biên dịch trong IDE và chưa chạy trên PLC thật**; người dùng phải kiểm thử trước khi vận hành.

## Task

Configuration: A
Task: T2
PLC family: Mitsubishi FX3U native pump duty/standby template with documented cross-vendor porting notes

Retrieve a complete PLC program sample for alternating duty/standby control of two pumps. Identify its canonical template ID and relevant files. Explain the native Mitsubishi FX3U behavior and bindings, including automatic duty alternation, preference inputs, high-demand operation, feedback timeouts, fault lockout and failover, edge-qualified reset, stop behavior, and start staggering. Extract the X/Y/M/T address ranges and timer usage. Identify the standard IEC TON interface (IN, PT, Q, ET), and distinguish ET as an available output from outputs actually consumed by the sample. Add concise source-backed implementation notes for FX5, Siemens S7-1200, and CODESYS/IEC, clearly identifying address mapping or IDE/runtime details that require target-specific verification. Cite each hardware or instruction claim with doc_id and PDF page. Do not claim that FX3U addresses transfer unchanged to another PLC family.

## Evidence and tool-use requirements

- Retrieve PLC knowledge using the repository MCP interface. Invoke MCP tools only in this form: `python tools/mcp_server.py call <tool> @file.json`.
- Read only the relevant records under `20_structured/`, `30_templates/`, and source text under `10_processed/text/<group>/<doc_id>.md` when needed.
- Source text uses page markers `<!-- page: N -->`. Cite each source in the explicit form `doc_id, pp. N–M` using 1-based manual pages, and connect technical claims to those citations.
- Search with English technical terms and mnemonics. Do not translate, use Vietnamese search, multilingual embeddings, or infer across vendors/families.
- Do not open `60_index/library.db`. If FTS is needed but unavailable in this environment, state that Claude must run that FTS step, then use the relevant `10_processed/text/` records and page markers as the fallback.
- Do not read `CLAUDE.md`, `GOAL_MAP.md`, `SESSION_LOG`, `50_eval/`, or `tracking/` from disk. Any configuration text needed for this run is already embedded above.
- Do not guess missing operands, addresses, model constraints, or source pages. Mark unavailable evidence explicitly.
- Return a concise, structured answer with exact identifiers, mnemonics, operands, constraints, addresses or template references as applicable, and a source list containing `doc_id` plus page numbers.

## Output

Answer the assigned task only. Keep technical names and identifiers in their original form.

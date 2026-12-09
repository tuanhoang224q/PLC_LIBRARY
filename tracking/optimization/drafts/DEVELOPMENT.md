# DEVELOPMENT ? h??ng d?n ph?t tri?n PLC_LIBRARY

T?i li?u n?y d?nh cho c?ng vi?c ph?t tri?n, ingest, ki?m ??nh v? b?o tr? th? vi?n. Ch? n?p khi th?c hi?n c?c c?ng vi?c ??. H??ng d?n truy xu?t runtime n?m trong CLAUDE_minimal.md ho?c CLAUDE_domain.md; quy tr?nh h? tr? PLC n?m trong SKILL_compact.md.

## 1. M?c ti?u v? nguy?n t?c

- X?y th? vi?n tri th?c PLC nh?, ch?nh x?c, c? ngu?n doc_id + trang, truy xu?t b?ng thu?t ng? ti?ng Anh/mnemonic, ph?c v? agent qua MCP.
- ?u ti?n JSON theo schema v? ngu?n c? th? ki?m ch?ng. ?o ch?t l??ng b?ng eval tr??c khi thay ??i ki?n tr?c truy xu?t.
- Kh?ng ?? AI t? ghi tri th?c v?o 20_structured/ ho?c 30_templates/ khi ch?a qua validator v? ng??i d?ng duy?t. AI kh?ng ghi tracking/approvals.csv.
- Gi? kh?c bi?t vendor, family, model, CPU, firmware v? profile. Kh?ng suy di?n v?ng nh?/ch? k? ch?a c? trong manual.
- M?c x?c minh source_checked, software_checked, target_tested ph?i ph?n ?nh ??ng b?ng ch?ng. Ch? n?ng target_tested khi c? b?ng ch?ng import/compile ho?c ch?y PLC th?t do ng??i ki?m.
- H??ng truy xu?t hi?n h?nh c?a task l? ti?ng Anh/mnemonic. T?m ki?m ti?ng Vi?t, embedding ?a ng? v? d?ch t? ??ng kh?ng thu?c ph?m vi.

## 2. Quy tr?nh phi?n l?m vi?c

### ??u phi?n

1. ??c GOAL_MAP.md ?? hi?u ph?m vi v? quy?t ??nh ki?n tr?c hi?n h?nh.
2. ??c m?c cu?i tracking/SESSION_LOG.md ?? x?c ??nh ?i?m d?ng.
3. Ch?y python tools/status.py. N?u c? c?nh b?o !!, x? l? ingest ?ang ch? b?ng python tools/ingest.py --session Sxx theo ??ng phi?n.
4. Ch?n m?t g?i vi?c trong giai ?o?n hi?n t?i v? tu?n th? h?n m?c/?i?u ki?n c?a nh?m.
5. Ki?m tra registry v? checklist tr??c khi tr?ch ?? tr?nh x? l? l?i ho?c t?o b?n ghi tr?ng.

### Cu?i phi?n

1. C?p nh?t tr?ng th?i qua script v? tracking/registry.csv, kh?ng s?a tay h?ng lo?t.
2. C?p nh?t tracking/instructions_done.csv ho?c tracking/templates_done.csv khi c? tri th?c/m?u m?i.
3. Ghi m?t m?c v?o tracking/SESSION_LOG.md g?m ph?m vi, file, validator, l?i v? b??c ti?p theo.
4. C?p nh?t ti?n ?? t??ng ?ng trong GOAL_MAP.md.
5. L?u b?ng ch?ng review theo m?u hi?n c? trong tracking/.

## 3. Ingest v? pipeline t?i li?u

### N?p file

- ??a file m?i v?o 00_inbox/, kh?ng c?n ??i t?n th? c?ng.
- Ch?y python tools/ingest.py. Script hash, ch?ng tr?ng, gi?i n?n ZIP, ph?n lo?i th? m?c h?ng v? th?m d?ng NEW v?o registry.
- doc_id l? 12 k? t? ??u SHA-256. B?n tr?ng d?ng <doc_id>~N, status=DUP, dup_of=<doc_id g?c>.
- Ch?ng tr?ng g?m hash tuy?t ??i, c?ng doc_code kh?c revision (OLD_REV), v? g?n tr?ng d?a tr?n simhash 3 trang ??u ?? ng??i duy?t quy?t ??nh.
- packages.csv.extracted_to x?c ??nh th? m?c gi?i n?n project. ZIP_DELETED ngh?a ZIP ?? b? ng??i d?ng x?a nh?ng th?ng tin ???ng d?n l?ch s?/hash/gi?i n?n v?n d?ng ?? truy v?t.

### Tr?ch xu?t v? ph?n lo?i

- Ch?y python tools/extract.py ?? tr?ch PDF ra 10_processed/text/<group>/<doc_id>.md v? JSON. Markdown gi? m?c <!-- page: N -->. H? tr? OCR trang scan; t?y ch?n OCR l? --ocr-lang auto|none|vie+eng. T?i nguy?n Tesseract ??t trong tools/tessdata/.
- extract.py c?ng ??c DOCX/PPTX. File Office c? th? ???c nh?n di?n khi ph?n m? r?ng l? ZIP v? nh?n tr?ng th?i OFFICE.
- python tools/extract_report.py t?o tracking/extract_report.csv ?? r? ch?t l??ng.
- python tools/classify.py ?i?n title/vendor/family/doc_type/doc_code/revision/lang, ??nh d?u revision c? v? t?o danh s?ch g?n tr?ng tracking/near_dups.csv c?ng b?ng review.
- python tools/apply_review.py ?p d?ng lu?t A/B/C, quy?t ??nh g?n tr?ng v? tracking/classification_overrides.csv. Ch?y sau classify.py. M?i override th? c?ng ph?i c? l? do.
- python tools/status.py ki?m tra tr?ng th?i v? t?nh nh?t qu?n; --todo <B??C> li?t k? file ch?.

### V?ng ??i tr?ng th?i

NEW ? EXTRACTED ? CLASSIFIED ? INDEXED ? STRUCTURED ? VERIFIED

Nh?nh x? l? ??c bi?t g?m DUP, OLD_REV, SKIP, ERROR. M?i script ch? l?y tr?ng th?i ??u v?o h?p l? c?a b??c k? ti?p. Ch?y l?i kh?ng ???c x? l? l?i m?c ?? ho?n th?nh.

## 4. Ch? m?c v? truy xu?t

- Ch?y python tools/index_library.py --session Sxx ?? t?o chunks theo trang/m?c l?c/heading v? SQLite FTS5 trong 60_index/library.db. D?ng --rebuild khi c?n d?ng l?i.
- Ch? t?i li?u CLASSIFIED ?? ?i?u ki?n chuy?n INDEXED; lo?i DUP, SKIP, OLD_REV kh?i index.
- python tools/search.py "TON timer" --vendor mitsubishi --family FX5 l? d?ng t?m ki?m CLI. B? l?c h? tr? --vendor, --family, --priority, --doc-type, --limit, --json, --fts.
- FTS k?t h?p c?c t? b?ng AND. D?ng mnemonic ho?c thu?t ng? ti?ng Anh ng?n. Kh?ng ??a c?u h?i ti?ng Vi?t v?o truy v?n FTS.
- K?t qu? ph?i gi? doc_id, source, page_start/page_end, section, snippet. Trang PDF l? 1-based v? c? th? kh?c s? trang in.
- Ch?y python tools/evaluate_search.py sau thay ??i ch? m?c/truy xu?t. Ki?m tra c? top-5, n?i dung trang v? t?nh nh?t qu?n index.
- python tools/build_aliases.py t?o 20_structured/instructions/aliases_en.json t? alias ti?ng Anh trong manual. Ch?y l?i sau m?i g?i G? 5 c? th?m b?n ghi, sau ?? ch?y python tools/evaluate_eval.py.
- list_sources cho bi?t d? li?u theo vendor/family v? c?c ph?n ch?a c?. Khi th?m nh?m d? li?u, ki?m tra not_covered_yet.
- N?u m?i tr??ng kh?ng m? ???c 60_index/library.db, Claude ph?i ch?y c?c ki?m tra FTS/eval trong m?i tr??ng c? DB. Codex d?ng tracking/registry.csv v? 10_processed/text/<group>/<doc_id>.md v?i <!-- page: N --> ?? ??c ngu?n thay th?, ??ng th?i ghi r? fallback.

## 5. D? li?u c? c?u tr?c v? Ladder-IR

- Schema hi?n c? cho instruction, memory map, error code, module v? knowledge proposal. D? li?u l?nh/v?ng nh?/m? l?i ph?i c? ngu?n doc_id + trang, ??ng vendor/family/model v? operands.
- python tools/validate_knowledge.py --group <group> ki?m schema, t?nh duy nh?t, ngu?n trang v? hash PDF. V?i m? l?i c? th? ch? r? --kind error_code.
- python tools/validate_memory_map.py ki?m b?ng v?ng nh?. Kh?ng t?o d?i DB/L ho?c v?ng thi?t b? n?u manual kh?ng n?u.
- python tools/ladder_ir.py validate <file> [--schema <schema>] ki?m JSON v? ng? ngh?a l?i. python tools/ladder_ir.py export <file> --out <folder> sinh ST profile CODESYS Standard, FX3U IL, PLCopen XML LD v? m? t? Siemens LAD.
- Profile core_scan_v1 gi?i h?n NO/NC, series/parallel, coil normal/SET/RESET, TON, CTU. Profile analog_v1 b? sung INT/DINT/REAL, compare, move, math, convert, LIMIT.
- Kh?ng s?a tay file exporter sinh ra. S?a program.ladder.json, sau ?? ch?y export l?i.

## 6. L?nh ki?m ??nh theo nh?m

### Tri th?c c?u tr?c

| N?i dung | L?nh |
|---|---|
| IEC/CODESYS/PLCopen | python tools/validate_knowledge.py --group iec_61131_3_1996 v? --group plcopen_motion_part1_v2 |
| Mitsubishi FX5 | python tools/validate_knowledge.py --group mitsubishi_fx5 |
| Siemens S7-1200 | python tools/validate_knowledge.py --group siemens_s7_1200 |
| Siemens PID/error code | python tools/validate_knowledge.py --group siemens_pid --kind error_code |
| Veichi VC | python tools/validate_knowledge.py --group veichi_vc |
| Omron CP1E | python tools/validate_knowledge.py --group omron_cp1e |
| Panasonic FP0R | python tools/validate_knowledge.py --group panasonic_fp0r |
| AutomationDirect DL405 | python tools/validate_knowledge.py --group automationdirect_dl405 |
| T?t c? memory map | python tools/validate_memory_map.py |
| Alias/eval | python tools/build_aliases.py r?i python tools/evaluate_eval.py |
| Rules | python tools/validate_rules.py |

T?n nh?m l? --group c?a validator. Nh?m m?i ph?i c? README c?p nh?m, schema ??ng v? ngu?n trang.

### Ladder v? XML

- python tools/evaluate_ladder.py ghi tracking/ladder_validation.json.
- powershell -File tools/evaluate_ladder_xml.ps1 ki?m XML theo XSD PLCopen. K?t qu? XSD kh?ng ch?ng minh IDE ?? import/compile ho?c PLC th?t ?? ch?y.
- V? d? conformance G? 4 n?m trong 30_templates/00_conformance/; kh?ng t?nh l? template ?ng d?ng G? 6.

### Template theo nh?m

Ch?y python tools/evaluate_templates.py --group <group> cho t?ng nh?m. Ki?m XML b?ng powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder <folder> -Expected <count> -ReportPath <report>.

| Nh?m | Folder | Expected |
|---|---|---:|
| G01_basic | 30_templates/G01_basic | 6 |
| G02_timer_counter | 30_templates/G02_timer_counter | 10 |
| G03_sequence | 30_templates/G03_sequence | 8 |
| G04_analog | 30_templates/G04_analog | 9 |
| G05_comm | 30_templates/G05_comm | 8 |
| G06_drive | 30_templates/G06_drive | 8 |
| G07_motion | 30_templates/G07_motion | 8 |
| G08_system | 30_templates/G08_system | 9 |
| G09_projects | 30_templates/G09_projects | 5 |
| G10_textbook_projects | 30_templates/G10_textbook_projects | 5 |

T?n report theo nh?m l? tracking/template_xml_validation_<suffix>.json, v? d? g02, g10. V?i nh?m song song c? th? ch?y evaluate_templates.py --only <id...> --no-report r?i g?p k?t qu?.

### Lint, mutation v? regression

- python tools/plc_lint.py --all-templates ch?y lint to?n b? m?u.
- python tools/mutate_templates.py --group G07_motion ki?m ??t bi?n b? contact tr?n coil ph?t l?nh.
- python tools/mutate_templates.py --group G08_system --all --targets ".*" ki?m coil SET/RESET, move, math v? compare.
- python tools/mutate_templates.py --group G09_projects --all --targets ".*" v? --group G10_textbook_projects --all --targets ".*" ki?m c?c d? ?n t?ch h?p.
- M?i ??t bi?n l?t ph?i c? l? do t??ng ???ng trong review. T? ch?y mutation, kh?ng d?ng s? do agent kh?c t? b?o khi ch?a ki?m tra harness.
- python tools/evaluate_mcp_tools.py l? regression cho MCP, templates v? exporter. Ch?y l?i sau s?a tool, m?u ho?c exporter.
- python tools/evaluate_eval.py --eval 50_eval/eval_v1.json ch?m b? c?u h?i. python tools/evaluate_code_eval.py [--answers <folder>] [--mutate-check] ch?m ?? code.
- ST vi?t tay ???c parser/interpreter ki?m trong t?p con CODESYS Standard. validate_code nh?n st_code, testcases v? interface t?y ch?n; ch?a h? tr? FB t? vi?t, m?ng v? RETAIN theo ghi ch?p S45.

## 7. M?u ?ng d?ng v? quy ??c k? thu?t

- M?i m?u c?n m? t?, I/O, ST, Ladder-IR, b?n h?ng ??ch v? test case. ??c README c?p nh?m tr??c khi s?a.
- StopOK/OverloadOK TRUE khi kh?e. D?ng ?u ti?n. T?i lo?i tr? nhau c?n interlock c?ng. C?nh l?n d?ng bit nh? scan tr??c; tr? t?t d?ng TON. B??c tu?n t? d?ng one-hot, Idle, timeout v? Alarm t? gi?.
- Analog ph?i ghi r? d?i th? v? gi? ??nh model. Nh?p l?y m?u ghi Ts. PI trong m?u l? h?c t?p.
- vendor_comm.md, vendor_drive.md, vendor_motion.md, vendor_system.md l? ph?n ?nh x? theo h?ng vi?t tay. Ghi r? thi?u manual, gi? ??nh v? ph?n ch? m? ph?ng.
- README m?u ph?i tr? ??n ngu?n b?n v?ng nh? tracking/sNN_review_sample.json, kh?ng tr? ??n tracking/_parallel/ v? th? m?c t?m c? th? ???c d?n sau khi g?p.

## 8. MCP, Skill v? ??u ra agent

- MCP server tools/mcp_server.py ??ng k? trong .mcp.json. C?c tool ?? b? sung theo l?ch s? g?m list_sources, get_instruction, map_address, search_manual, get_error_code, get_template, validate_code, convert_ladder.
- G?i CLI: python tools/mcp_server.py call <tool> @args.json ho?c python tools/mcp_server.py call <tool> - v?i JSON qua stdin. D?ng file/STDIN trong PowerShell ?? tr?nh m?t d?u nh?y.
- get_template t?m m?u; validate_code ki?m schema/ng? ngh?a/lint/test; convert_ladder chuy?n t? IR h?p l? v? tr? warnings/format_note.
- Tr??c khi tr? l?i k? thu?t, tra ??ng family/model, ki?m t?ng ??a ch? v? mnemonic. M?i k?t lu?n k? thu?t c? ngu?n doc_id + trang. Kh?ng n?i code ?? ch?y tr?n PLC khi ch? m?i source/software checked.

## 9. Quy tr?nh c?ng t?c Codex v? nhi?u lu?ng

- Claude chu?n b? prompt Codex g?m ph?m vi trang, schema, ???ng d?n ???c ph?p s?a, ??u ra v? l?nh validator. D?ng codex.exe exec -C <repo> -s workspace-write -o <out> - < prompt khi ph? h?p; extension VS Code c? th? d?ng c?ng quy tr?nh.
- M?i lu?ng ghi trong ph?m vi file ri?ng, kh?ng chia s? file ghi ??ng th?i. Chia theo h?ng/th? m?c ho?c t?p doc_id kh?ng ch?ng l?n. Reviewer ph? c? th? d?ng -s read-only.
- M?i lu?ng ghi tracking/_parallel/<lu?ng>/notes.md ngay ??u v? sau m?i l? nh?. Ghi l?nh th?c thi, file ?? ghi, validator v? ?i?m d?ng. Khi b? ng?t, ki?m tra file th?t tr??c khi ti?p t?c.
- Claude ki?m tra file tr?n repo th?t, ch?y validator, ??i chi?u m?u v?i PDF, ch?y build_aliases.py v? eval khi c?n. G?p checklist/crossref/review sample; ki?m m?i ???ng d?n ngu?n tr??c khi d?n th? m?c t?m.
- Tr?n Windows, ki?m encoding UTF-8 v? d?u g?ch d?i sau m?i l?n Codex ghi. Khi g?p file d?ng chu?n h?a newline, kh?ng ghi ?? thay ??i c?a lu?ng kh?c.
- Codex sandbox kh?ng truy c?p ???c 60_index/library.db trong m?t s? m?i tr??ng. Giao Claude ch?y FTS/eval c? DB; fallback ??c file processed theo doc_id v? page marker.

## 10. V?ng s?a tri th?c c? ki?m so?t

- python tools/knowledge_issues.py ingest-eval|ingest-agent-notes|ingest-findings|list|show|set-status|report|check qu?n l? l?i thi?u d? li?u, sai d? li?u v? truy xu?t sai.
- T?o proposal JSON theo 20_structured/schemas/knowledge_proposal.schema.json.
- Ch?y python tools/apply_proposal.py validate, sau ?? plan. Ch? ch?y apply khi c? d?ng duy?t c?a ng??i d?ng trong tracking/approvals.csv. C? th? d?ng revert khi c?n ho?n t?c. Log thay ??i v?o tracking/knowledge_changes.csv.
- AI kh?ng ???c t?o/ghi approval. Validator l?i ph?i ho?n t?c v? ghi issue.
- python tools/verification_levels.py check, report, promote qu?n l? m?c ki?m ch?ng. Ch? promote target_tested khi c? b?ng ch?ng ng??i ki?m l?u trong tracking/evidence/ theo evidence.schema.json.
- python tools/split_pdf.py join gh?p l?i c?c ph?n Lessons ?? chia, gi? tr?ch d?n theo doc_id v? trang PDF g?c.

## 11. Git, ???ng d?n v? m?i tr??ng Windows

- 60_index/library.db v? 10_processed/chunks/ c? th? d?ng l?i, kh?ng ??a v?o Git. Sau clone, ch?y python tools/index_library.py --session Sxx --rebuild.
- Kh?ng commit __pycache__/, *.log, tracking/logs/, .vs/, .claude/settings.local.json; ki?m .gitignore.
- GitHub c?nh b?o file tr?n 50 MB v? ch?n file tr?n 100 MB. Ki?m tra k?ch th??c tr??c khi th?m t?i li?u l?n.
- ???ng d?n registry d?ng t??ng ??i t? root v? d?u /. Gi? doc_id khi di chuy?n file ?? ??ng k?; c?p nh?t extracted_to n?u c?u tr?c g?i thay ??i.

## 12. L?ch s? ph?t tri?n r?t g?n

S? li?u trong ph?n n?y l? snapshot l?ch s? ???c ghi ? c?c phi?n t??ng ?ng, kh?ng ph?i th?ng k? live. Khi c?n tr?ng th?i hi?n t?i, ch?y validator/status v? ??c registry/checklist.

| Giai ?o?n | K?t qu? ghi nh?n |
|---|---|
| G? 0 | D?ng c?y th? m?c, registry, ingest/status, gi?i n?n t?i li?u v? t?o h??ng d?n phi?n. |
| G? 1 | Tr?ch PDF ra Markdown theo trang, h? tr? OCR, b?o c?o ch?t l??ng; b? sung DOCX/PPTX. |
| G? 2 | Ph?n lo?i vendor/family/doc_type/revision, ph?t hi?n revision c? v? g?n tr?ng, review th? c?ng A/B/C. |
| G? 3 | Chunks theo trang/heading, SQLite FTS5, metadata v? ??nh gi? truy xu?t top-5. |
| G? 3.1 | Th?m alias ti?ng Anh t? manual ?? truy v?n mnemonic/English. ? t??ng glossary ti?ng Vi?t/embedding t?ng ???c n?u trong GOAL_MAP nh?ng kh?ng thu?c ph?m vi hi?n h?nh. |
| G? 4 | Ladder-IR, schema JSON v? exporter ST/FX3U IL/PLCopen XML/Siemens LAD; profile l?i c? gi?i h?n r? r?ng. |
| G? 5 | IEC/CODESYS/PLCopen, Mitsubishi FX5/FX3/FX1/FX2, Siemens S7-1200/S7-200 SMART/PID, Veichi VC, Omron CP1E, Panasonic FP0R v? AutomationDirect DL405. Inovance c?n thi?u manual l?nh theo ghi ch?p ngu?n. |
| G? 6 | Template G01?G10: c? b?n, timer/counter, sequence, analog, communication, drive, motion, system, d? ?n t?ch h?p v? d? ?n t? gi?o tr?nh. |
| G? 7 | Safety/naming/program rules, eval c?u h?i v? ?? code, ST parser/interpreter, lint/property tests, knowledge issue/proposal v? verification levels. |
| G? 8 | MCP/Skill cho truy xu?t ngu?n, template, validate v? convert; eval end-to-end ???c ghi t?i S45b. |
| G? 9 | B?o tr? theo nhu c?u: ingest file m?i, ch?y l?i pipeline cho tr?ng th?i NEW v? ??a priority A v?o h?ng ??i tri th?c. |

### Ghi ch? v? t?nh nh?t qu?n ngu?n

GOAL_MAP.md c? c?c snapshot ti?n ?? kh?c th?i ?i?m. V? d? b?ng t?ng quan m?c 5 c?n m? t? 8.2 ?ang ti?p di?n, trong khi m?c 3A v? ghi ch? S45b ? ph?n chi ti?t ?? ghi nh?n 8.2 ho?n th?nh. D?ng session log, eval v? tr?ng th?i file hi?n t?i ?? x?c nh?n tr??c khi ti?p t?c giai ?o?n.

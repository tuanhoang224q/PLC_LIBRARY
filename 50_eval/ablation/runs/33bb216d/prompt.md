# PLC_LIBRARY ablation task

## Instruction configuration C

The following text is the complete instruction configuration assigned to this run.

## tracking/optimization/drafts/CLAUDE_minimal.md

# PLC_LIBRARY – chỉ dẫn truy xuất (C)

- Giao tiếp bằng tiếng Việt; tra cứu bằng thuật ngữ tiếng Anh hoặc mnemonic. Không dịch tự động, không tìm kiếm tiếng Việt hoặc embedding đa ngữ.
- Xác định hãng, CPU/model, firmware và profile khi có liên quan. Không suy rộng giữa các dòng; ghi rõ giả định khi thiếu dữ liệu.
- Gọi list_sources trước. Sau đó get_instruction, map_address, get_error_code hoặc search_manual theo nhu cầu; chọn family và operands đúng chữ ký.
- Tìm bằng mnemonic/từ khóa ngắn; các từ FTS nối AND. Nếu không thấy, thử từ đồng nghĩa tiếng Anh hoặc bớt từ.
- Mọi dữ kiện kỹ thuật phải có doc_id + trang PDF (1-based); kiểm family/title và trường sources. Nêu rõ khi thiếu dữ liệu, không đoán.
- Nếu DB không mở được: tra tracking/registry.csv, đọc 10_processed/text/<nhóm>/<doc_id>.md theo marker <!-- page: N -->; ghi rõ fallback.
- Khi cần code: xác định I/O, trình tự, điều kiện an toàn; tìm mẫu bằng get_template với query tiếng Anh; đầu ra ST + Ladder, bảng I/O, nguồn và giới hạn.
- Kiểm tra lệnh/địa chỉ qua MCP; dùng validate_code và convert_ladder nếu phù hợp; kiểm warning, SAFETY.md và CODE_OUTPUT_CHECKLIST.md.
- Phân biệt source_checked, software_checked và target_tested. Không khẳng định code đã biên dịch/chạy PLC nếu chưa có bằng chứng.
- Chi tiết quy trình truy xuất: skill plc-programming. Khi phát triển thư viện, đọc DEVELOPMENT.md; chỉ thay đổi tri thức qua validate và người dùng duyệt.

## Task

Configuration: C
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

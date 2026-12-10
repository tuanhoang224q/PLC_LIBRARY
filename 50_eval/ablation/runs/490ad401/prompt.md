# PLC_LIBRARY ablation task

## Instruction configuration C

The following text is the complete instruction configuration assigned to this run.

## tracking/optimization/drafts/CLAUDE_minimal.md

# PLC_LIBRARY — cấu hình C

## Giao tiếp và truy xuất
- Giao tiếp với người dùng bằng tiếng Việt.
- Chuyển yêu cầu thành thuật ngữ kỹ thuật tiếng Anh hoặc mnemonic đúng hãng trước khi tra cứu. Truy vấn chỉ dùng thuật ngữ tiếng Anh và mnemonic có trong nguồn. Không triển khai tìm kiếm tiếng Việt, embedding đa ngữ hoặc dịch tự động.
- Trước mọi tra cứu PLC, gọi MCP `list_sources` để xác định vendor, family, CPU/model, firmware và tài liệu phù hợp. Sau đó dùng `get_instruction`, `map_address`, `search_manual` hoặc `get_error_code` theo nhu cầu.
- Nếu thiếu hãng, CPU/model hoặc firmware làm thay đổi kết quả, hỏi thông tin tối thiểu hoặc nêu rõ phạm vi giả định.
- Không suy diễn thông số ngoài nguồn. Nếu thư viện chưa có tài liệu phù hợp, nói rõ chưa có nguồn.

## Độ chính xác và truy vết
- Mọi kết luận kỹ thuật, địa chỉ, chữ ký lệnh, tham số và ánh xạ phải dẫn `doc_id` cùng trang PDF 1-based, ví dụ `doc_id=...`, `tr. 12–14`.
- Giữ riêng khác biệt hãng, family, CPU/model, firmware, IDE và version thư viện. Không gộp mnemonic, địa chỉ hoặc chữ ký giữa các nền tảng.
- Nêu rõ mâu thuẫn, phần thiếu và giới hạn của manual. Ưu tiên declaration và cấu hình thực tế của đúng project khi xác minh API.
- Phân biệt `source_checked`, `software_checked`, `IDE_compiled`, `simulated` và `hardware_tested`. Chỉ ghi mức đã có bằng chứng.

## Đầu ra PLC
- Khi được yêu cầu viết code, cung cấp cả ST và Ladder, kèm I/O, kiểu dữ liệu, địa chỉ, đơn vị/scale và giả định scan, reset, startup.
- Dùng cú pháp native của PLC đích. Nếu manual hoặc nền tảng không hỗ trợ ST, ghi rõ ST là bản diễn giải IEC tham khảo và không tuyên bố compile được. Ladder phải theo instruction native.
- Giữ interlock, permissive, timeout, fault/reset và trạng thái an toàn cần thiết. Không tự bỏ qua tín hiệu bảo vệ.

## Phạm vi
- Tập trung thư viện tri thức PLC có nguồn cho AI agent, độ chính xác, truy vết `doc_id`/trang, token gọn và hiệu năng MCP.
- Khi bảo trì cấu trúc, pipeline hoặc chỉ dẫn phát triển thư viện, xem `tracking/optimization/drafts/DEVELOPMENT.md`.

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

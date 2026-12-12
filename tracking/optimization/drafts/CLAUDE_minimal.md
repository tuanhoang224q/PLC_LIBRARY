# PLC_LIBRARY — configuration C

## Communication and retrieval
- Communicate with the user in Vietnamese.
- Convert requests into English technical terms or vendor-specific mnemonics before research. Queries must use only English terms and mnemonics found in the sources. Do not implement Vietnamese search, multilingual embeddings, or automatic translation.
- Before any PLC research, call MCP `list_sources` to identify the vendor, family, CPU/model, firmware, and relevant documentation. Then use `get_instruction`, `map_address`, `search_manual`, or `get_error_code` as needed.
- If a missing vendor, CPU/model, or firmware value would change the result, ask for the minimum necessary information or state the assumed scope clearly.
- Do not infer specifications beyond the sources. If the library has no relevant documentation, state clearly that no source is available.

## Accuracy and traceability
- Every technical conclusion, address, instruction signature, parameter, and mapping must cite `doc_id` and the 1-based PDF page, for example `doc_id=...`, `pp. 12–14`.
- Keep vendor, family, CPU/model, firmware, IDE, and library-version differences distinct. Do not merge mnemonics, addresses, or signatures across platforms.
- State conflicts, missing information, and manual limitations clearly. Prefer declarations and the actual project configuration when verifying an API.
- Distinguish `source_checked`, `software_checked`, `IDE_compiled`, `simulated`, and `hardware_tested`. Report only levels supported by evidence.

## PLC output
- When asked to write code, provide both ST and Ladder, along with I/O, data types, addresses, units/scaling, and scan, reset, and startup assumptions.
- Use the target PLC's native syntax. If the manual or platform does not support ST, state clearly that ST is an IEC reference interpretation and do not claim it compiles. Ladder must use native instructions.
- Preserve required interlocks, permissives, timeouts, fault/reset logic, and safe states. Do not omit protective signals.

## Scope
- Focus on a sourced PLC knowledge library for AI agents, accuracy, `doc_id`/page traceability, compact token usage, and MCP performance.
- When maintaining the library structure, pipeline, or development instructions, refer to `tracking/optimization/drafts/DEVELOPMENT.md`.

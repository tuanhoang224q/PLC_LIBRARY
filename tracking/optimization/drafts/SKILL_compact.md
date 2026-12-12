---
name: plc-programming
description: Research PLCs and assist with writing, editing, and explaining ST/Ladder/IL for Mitsubishi FX, IEC 61131-3/CODESYS, PLCopen Motion, and other vendors. Always include ST + Ladder, with source doc_id + page.
---

# PLC_LIBRARY — PLC workflow

Respond in Vietnamese. Obtain technical knowledge only from MCP `plc-library`, without relying on memory. Every fact (signature, address range, timer unit, latch...) must include `doc_id` + PDF page.

## Context
- If the vendor, CPU/model, or firmware is missing, ask at most once. When writing code, obtain the I/O (address, NO/NC, meaning), sequence, and safety requirements (emergency stop, overload, interlock). If there is no response, make reasonable assumptions and state them at the beginning of the answer.

## Research
- Search for instructions/manuals only in English, using mnemonics or terms from the manual. Do not send Vietnamese sentences to `search_manual`, perform Vietnamese searches, use multilingual embeddings, or use automatic translation. If there are no results, try synonyms, shorten the query, or use a mnemonic. Respond to the user in Vietnamese.
- Call tools in the following order.
  1. `list_sources` — check whether structured data is available for the CPU.
  2. `get_instruction` — retrieve signature, operands, data types, semantics, and constraints. If the mnemonic is unknown, use `query`. If there are multiple signatures, select by `family` + `operands`.
  3. `map_address` — check every address. FX X/Y addresses are octal (X10 follows X7), timer time bases vary by range, and latch behavior must be considered. Siemens S7-1200 uses byte addressing (I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1), while Mitsubishi `M100` differs from Siemens `MB100`. S7-200 SMART has VB/VW/VD, AIW at even byte offsets, SM, T37/C10/HC0/AC0. Pass the model in `family` (for example, SR30). Veichi VC uses octal X/Y, `family` VC1S or VC1, T0–209 = 100 ms, T210–251 = 10 ms, T252–255 = 1 ms.
  4. `get_error_code` — look up normalized error codes. ErrorBits are available for PID_Compact, PID_3Step, and PID_Temp. Split combined codes into individual bits.
  5. `search_manual` — use when structured data is missing or details beyond the records are needed (Siemens, Omron, Panasonic, Veichi, Inovance, AutomationDirect). Use a short query with English technical terms and AND-connected terms.
- If MCP is unavailable, call `python tools/mcp_server.py call <tool> @args.json` or `python tools/mcp_server.py call <tool> -` with JSON via stdin. Avoid inline JSON in PowerShell because quotation marks can be lost.
- If `search_manual` fails to open the DB and provides a `fallback`, check `tracking/registry.csv` for the `doc_id`, read `10_processed/text/<nhóm>/<doc_id>.md` using `<!-- page: N -->`, and state clearly that the fallback was used. If `rg` is unavailable, use Select-String/Python.
- For handwritten ST, call `validate_code` with `st_code` + `testcases`, and optionally provide `interface` in the form `{"inputs":["A"],"outputs":{"Y":"BOOL"}}` or `[{name,type,role}]`. Declarations in `VAR` are generally accepted.
- Check `family`/title to obtain the correct manual and CPU `doc_id` (FX5U differs from FX3U/FX2N). End every research answer with `doc_id` + page, including address-table/template data, using the tool's `sources`. For an invalid address, explain why and give the correct form if a source is available (Q0.0 for FX3U, X18 due to octal addressing). If nothing is found, say the library has no data and do not guess the signature or address range.

## Writing code
- First find a template using `get_template` with a Vietnamese or English `query`. Retrieve it by `template_id`, adapt it to the I/O, and state which template was used. By default, it includes README, ST, Ladder-IR, and FX3U IL. `formats: "all"` adds PLCopen XML, Siemens LAD, testcases, and vendor_notes.
- If no template is available, read `20_structured/schemas/LADDER_IR_SPEC.md` and `CONVERSION_RULES.md`. Also read `ANALOG_V1_NOTES.md` when using INT/DINT/REAL, compare, MOVE, or arithmetic, then write Ladder-IR.
- Output an I/O/variable table (address, type, meaning), ST IEC 61131-3 (specify the CODESYS or GX Works3 profile), and Ladder. In the profile, output Ladder-IR JSON with NO/NC contacts, series/parallel branches, normal/SET/RESET coils, TON/CTU, plus IL or a rung description for the target vendor. Outside the Ladder-IR scope, describe the rung in text and state clearly that it cannot be exported.
- Safety: E-stop/overload are hardwired NC, use fail-safe handling, include forward/reverse interlocks, do not use one coil in two rungs, and state behavior on power loss/cold start.

## Validation and limitations
- If Ladder-IR is available, call `validate_code` with `ladder_ir`, and add `testcases` from `testcases.json` if test cases can be written. Fix issues until `ok: true`. Warnings (missing cross-interlocks, DIV without zero protection, SET without RESET...) must be fixed or explained.
- For handwritten ST, pass `st_code` + `testcases`. The parser, semantics, and simulation support only the CODESYS Standard subset (Phase 7.3).
- Before returning code, check `40_rules/CODE_OUTPUT_CHECKLIST.md` and `40_rules/SAFETY.md`. Use `map_address` for every address and `get_instruction` for every instruction.
- `convert_ladder` generates ST, Mitsubishi IL, PLCopen XML, and Siemens descriptions from valid IR. Do not copy these manually. State `warnings` and `format_note`.
- The final **Sources** section must list `doc_id`, document name, and page. **Limitations** must state that `source_checked` means the manual was cross-checked. Code has not been compiled in the IDE or run on a physical PLC. The user must test it before operation.

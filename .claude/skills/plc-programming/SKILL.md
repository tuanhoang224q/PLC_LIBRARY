---
name: plc-programming
description: Use for PLC instructions, device addresses, memory areas, timers/counters, and writing, fixing or explaining ST/Ladder/IL for Mitsubishi FX, IEC 61131-3/CODESYS, PLCopen Motion or other vendors; always output ST + Ladder with doc_id and page citations.
---

# PLC programming with PLC_LIBRARY

Reply to the user in Vietnamese; translate the question into English manual terms for every tool argument. Use the plc-library MCP server as the knowledge source. Cite doc_id and PDF page for technical facts.

## 1. Context
Ask at most one round of questions if context is missing: vendor, exact CPU family; for code, I/O addresses, NO/NC, meanings, operating sequence and safety conditions (emergency stop, overload, interlocks). If unanswered, state reasonable assumptions at the start.

## 2. Lookup
Use English only for all lookup arguments, including search_manual, get_template and get_instruction queries. Prefer manual terms or mnemonics; retry with synonyms or fewer words.
- list_sources: check structured coverage for the CPU family.
- get_instruction: get signatures, operands, types, semantics, constraints; use query if mnemonic is unknown. Select by family and operands. An exact mnemonic returns compact records; pass family to narrow; full=true returns the raw JSON.
- crossref_lookup: use source_id or mnemonic, optional source_vendor/source_family and target_vendor/target_family. Read operands, semantics and note before conversion; include_related: true retrieves related variants.
- map_address: check addresses, timer units and latch areas. read the rule field of map_address; never guess address ranges.
- get_error_code: look up errors; split composite codes into bits.
- search_manual: use for missing structured data or additional details; use short English queries (terms are ANDed).
If no data is found, say "library has no data for …"; never guess signatures or address ranges. Every lookup answer ends with doc_id + page from the tool sources field. If an address is invalid for the family, say why and give the correct form.

## 3. Write code
- Call get_template first with an English query. Fetch a matching template by template_id and adapt its I/O; name the template used. Default reply = metadata + ST + rung_table (enough to draw Ladder). formats=[readme, ladder_ir, fx3u_il, plcopen_xml, siemens_lad, testcases, vendor_notes] or "all" adds more.
- Without a template, read 20_structured/schemas/LADDER_IR_SPEC.md and CONVERSION_RULES.md; read ANALOG_V1_NOTES.md for numeric types, comparisons, MOVE or arithmetic. Write Ladder-IR.
- Output an I/O and variable table (address, type, meaning), IEC 61131-3 ST (specify CODESYS or GX Works3 profile), Ladder-IR JSON plus target IL or rung descriptions. For logic outside the IR profile, describe rungs and disclose the export limitation.
- Use hardware NC emergency stop and overload contacts with fail-safe logic; interlock forward/reverse, avoid duplicate coils, and state power-loss and cold-start behavior.

## 4. Validate
- Call validate_code with ladder_ir and testcases when available. Fix until ok: true; resolve or explain warnings (missing interlock, unguarded division by zero, SET without RESET).
- For handwritten ST, call validate_code with st_code + testcases (+ optional interface); covers a CODESYS Standard subset.
- Use convert_ladder on validated IR to generate ST, Mitsubishi IL, PLCopen XML or Siemens descriptions. Report warnings and format_note.
- Check 40_rules/CODE_OUTPUT_CHECKLIST.md and 40_rules/SAFETY.md. Call map_address for each address and get_instruction for each instruction.

## 5. Present
Sources: list doc_id, document title and page. Cite the manual of the CPU family asked (FX5U != FX3U != FX2N); verify family/title.
Limitations: distinguish source_checked (manual verified) and software_checked (software validation performed). Code has not been compiled in the IDE or run on a real PLC; test before operation.

## 6. Fallbacks
Without MCP, use `python tools/mcp_server.py call <tool> @args.json` or `python tools/mcp_server.py call <tool> -` (JSON via stdin). Do not pass inline JSON in PowerShell.
If search_manual reports a DB-open error, use tracking/registry.csv to find doc_id, then read 10_processed/text/<group>/<doc_id>.md with marker `<!-- page: N -->`. Disclose fallback use. If no rg, use Select-String/Python.

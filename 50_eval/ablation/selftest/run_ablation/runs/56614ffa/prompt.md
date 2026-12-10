# PLC_LIBRARY ablation task

## Instruction configuration C

The following text is the complete instruction configuration assigned to this run.

## 50_eval/ablation/selftest/run_ablation/configs/C.md

Fixture configuration C

## Task

Configuration: C
Task: T1
PLC family: Veichi VC

Identify the instruction signature, operands, constraints, pulse addresses, and manual pages for the specified family.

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

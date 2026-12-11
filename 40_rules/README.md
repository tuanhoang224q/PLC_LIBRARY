# PLC code generation rules — phase 7.1

Version 1.0.0. Read before code generation and before delivery; use with the schema, templates, and manual for the correct target. The rules are software verification criteria and do not replace machine safety assessment or actual acceptance testing.

| Document | Scope |
|---|---|
| [SAFETY](SAFETY.md) | S-01…S-26, protection and fault response |
| [NAMING](NAMING.md) | N-01…N-08, names and addresses |
| [PROGRAM_STRUCTURE](PROGRAM_STRUCTURE.md) | P-01…P-18, scan and logic organization |
| [CODE_OUTPUT_CHECKLIST](CODE_OUTPUT_CHECKLIST.md) | C-01…C-08, delivery |
| [rules.json](rules.json) | Machine-readable version with the same IDs |

**MUST** mandatory when applicable; if safety information is missing, ask for it and do not skip it. **SHOULD** recommended; document the reason for any deviation. **MAY** optional. Safety and verified target requirements take precedence over convenience; the schema determines what can be represented in IR; do not downgrade MUST based on a lint warning. Older templates may contain exceptions; review each machine individually and do not claim compliance with all rules.

**Procedure:** read S first, N/P during design, and C before returning code. Use `get_template`, `validate_code`, and `convert_ladder` within their MCP scope. Use `python tools/ladder_ir.py validate <file>`, `python tools/plc_lint.py --help`, and `python tools/evaluate_templates.py --group <group> --only <template> --no-report` according to the output type. Lint is heuristic; lint L012 does not prove hardware interlocking, L009 does not prove all execution paths, and L010 does not prove suitable tolerances. For testcase/property, run the model and check the log; manual requires human review. Do not mark as passed before verification.

**Sources:** `source` is a doc_id and an array of 1-based PDF page numbers, or `repo_convention` with `example` as the template path. Additional rules are explicitly identified as design additions if no source is available. Original data resides in the registry and extracted text; do not modify the sources. `rules.json` is an object with version and rules. When updating, synchronize ID headings, content, and Markdown/JSON sources.

Check the rule set using `python tools/validate_rules.py` and `python tools/validate_rules.py --self-test`. The validator checks metadata, ID links, sources, and lint IDs; it does not prove source content or functional safety. Maximum level: software_checked; human review is required before production integration.

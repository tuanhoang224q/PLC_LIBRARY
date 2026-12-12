# PLC_LIBRARY – Knowledge library for PLC-programming AI

Talk to the user in **Vietnamese** (all files in the repo are English).

## Start of every session (mandatory)
1. Run `python tools/status.py --brief` (last log entry, next package, warnings), then read `GOAL_MAP.md` (~3 KB). If there is a `!!`, run `python tools/ingest.py --session Sxx` first.
2. Do only **1 work package** of the current phase, within the limits in GOAL_MAP.

## End of every session (mandatory)
1. Update status in `tracking/registry.csv` through scripts; do not hand-edit in bulk.
2. Update `tracking/instructions_done.csv` and `tracking/templates_done.csv` if applicable.
3. Add 1 entry to `tracking/SESSION_LOG.md`.
4. Tick progress in section 5 of `GOAL_MAP.md`.

## Structure
| Folder | Content |
|---|---|
| `00_raw/` | Original documents – **do not edit, do not delete** (projects are unpacked in `00_raw/21_PROJECTS/`; look up `packages.csv.extracted_to`) |
| `00_inbox/` | Drop new files here, then run `ingest.py` |
| `10_processed/` | Extracted text (`text/<group>/<doc_id>.md`, pages `<!-- page: N -->`) |
| `20_structured/` | JSON instructions, memory areas, error codes, schemas |
| `30_templates/` | ST + Ladder-IR templates (G01–G10) |
| `40_rules/`, `50_eval/` | Safety/coding rules, test sets |
| `60_index/` | Search index (not in Git) |
| `tools/`, `tracking/` | Scripts; registry, checklists, logs |

## Data rules
- Document key `doc_id` = first 12 characters of sha256; duplicates are `<doc_id>~N`, `status=DUP`.
- Status: `NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED`; branches: `DUP`, `OLD_REV`, `SKIP`, `ERROR`.
- Scripts process only files in the immediately preceding status → finished work is never redone.
- All extracted knowledge cites its source: `doc_id` + PDF page number (1-based).
- Paths in the registry are relative and use `/`.
- PLC code output always includes **ST** and **Ladder** (read `20_structured/schemas/LADDER_IR_SPEC.md`).
- Knowledge is changed only through `tools/apply_proposal.py` when `tracking/approvals.csv` holds an approval by a HUMAN; the AI does not write approvals.
- Current verification levels: `source_checked` / `software_checked`; no `target_tested` yet.

## Git
Do not commit `60_index/library.db`, `10_processed/chunks/`, `__pycache__/`, `*.log`, `tracking/logs/`, `.claude/settings.local.json`. Files >100 MB are blocked by GitHub. After cloning: `python tools/index_library.py --session Sxx --rebuild`.

## Look up when needed (do not read upfront)
- Pipeline tools and commands: `docs/TOOLS.md`
- Notes per package/phase (phase 3 → 7.4, check commands per group, traps met): `tracking/optimization/CLAUDE_archive/PHASE_NOTES.md`
- PLC knowledge: use the MCP `plc-library` and the skill `plc-programming`; automatic project run: skill `library-autopilot`.

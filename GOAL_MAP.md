# GOAL MAP – Knowledge library for PLC-programming AI
Updated: 2026-12-12 (S50)
Registry: 775 documents; 514 INDEXED / 42,679 pages / 65,680 chunks.

## Decisions made

- Output is ST + Ladder; for use by Claude, no UI.
- Do not re-download broken files.
- Dropped 05_DELTA/06_ROCKWELL/22_VIETNAM and Inovance 5.6.
- 3B: knowledge, templates, tools, eval and instructions are English-only; chat is Vietnamese.
- 3B-M (decided 2026-12-12): management docs (CLAUDE.md, GOAL_MAP, SESSION_LOG, history, notes) are English too.
- Knowledge is changed only through apply_proposal and human approval (approvals.csv).
- No GraphRAG/Agentic RAG.

## 1. Multi-session working rules

- At session start read GOAL_MAP.md and run `python tools/status.py --brief`.
- Each session does one package from the queue.
- Every document must be in the registry; process only what is not done.
- Never edit/delete original files in 00_raw/.
- At session end update the registry, SESSION_LOG.md and tick section 5.

## 2. Status lifecycle

NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED; branches DUP/OLD_REV/SKIP/ERROR.

De-duplication: SHA-256; doc_code + revision (keep the newer); simhash of first 3 pages (human confirms).

## 3. Queue

**Single source of work to do**, in order:

- 3B-M done (S50).
- Ingest the NEW Omron file (490 pages).
- Phase 5 remaining:
  - 5.4 optional: Siemens basic PID, functions 11.5–11.12, S7-1500 Motion.
  - 5.7 Omron CP1E: the rest (carry/BCD, multiply/divide, floating point).
  - 5.8 Panasonic FP0R: chapter 13.
  - 5.10 communication; 5.11 summary, review the vendor cross-reference table.
  - After each phase-5 package, run build_aliases.py.
- 7.2: harder code tasks; instruction ablation.
- Done in S50: 6 FAIL cases of 50_eval/mcp_bench.json fixed (old template hashes), bench 64/64.

## 4. Phases

| Phase | Content | Status | Sessions done |
|---|---|---|---|
| 0 | Foundation | ✅ | S00 |
| 1 | Extraction | ✅ | S01–S02 |
| 2 | Classification | ✅ | S03–S04 |
| 3 | Index; 3.1 English aliases | ✅ | S05, S19 |
| 4 | Schema, Ladder-IR | ✅ | S06 |
| 5 | Structured knowledge | 🟡 | S07–S16, S20–S32 |
| 6 | Templates 6.1–6.10 | ✅ | S33–S41, S43–S44 |
| 7 | Eval, rules, testing | 🟡 | S18, S45–S46 |
| 8 | Skill/MCP 8.0–8.2 | ✅ | S17, S42, S45b |
| 9 | Maintenance on demand | ⬜ | — |
| 3B L0 | Language check | ✅ | S48 |
| 3B L1 | English tools/MCP, fewer tokens | ✅ | S48 |
| 3B L2 | Translate instruction tables | ✅ | S48 |
| 3B L3 | Translate memory areas, errors, cross-ref, schema | ✅ | S48 |
| 3B L4 | Translate templates | ✅ | S48 |
| 3B L5 | English rules, eval | ✅ | S48 |
| 3B L6 | Instructions, session start | ✅ | S48 |
| 3B L7 | CI gate | ✅ | S48 |
| 3B L8 | Repo hygiene | ✅ | S48 |
| 3B-M | Management docs to English | ✅ | S50 |

## 5. Progress

Tick the table in section 4 directly when a package is done; update the queue only in section 3.

Full history, 3B translation rules, full L0–L8 table, phase-5.x notes: tracking/history/GOAL_MAP_HISTORY.md

# Session log

Log S00–S47 and detailed S48: `tracking/history/` (SESSION_LOG_S*.md). This file keeps only the most recent entries.

## S48 – 2026-12-11 – Phase 3B L0–L5 (switch to English-only)
- L0: checker, 1466/2426 Vietnamese files, 213,555 characters; CI 25/25.
- L1: English MCP, timer bytes 35298→2625, ADD 19572→3260, template 23k→789, crossref 25025→8342, sources 7632→2761, map 5241→2219; harness 305/305, CI 25/25, eval 84%.
- L2: instructions 4643 strings; KI-0063–0069 APPLIED; harness 305/305, CI passed, eval 75/96%, en 100%.
- L3: 870 strings, 24 md; KI-0070–0073 APPLIED; map 9/9, harness 305/305, CI 25/25, eval 75/96%.
- L4: templates 3498+1790 strings; KI-0074 APPLIED, 82 exports; eval 2264/76, harness 305/305, CI 25/25.
- L5: rules/eval 849 strings/70 files; eval_v2_en 95/100%, v0 83→93%, code 30/30, rules 0 errors, CI passed.
- New tools: tools/check_language.py, tools/l2_translate.py (--scope l2|l3|l4), tools/l4_md.py (--scope l4|l5); Codex translates in slices, check/merge, written in batches.
- Traps met: Windows command truncated when given a whole file; bridge ~5 sessions; loosen the checker when changing decimal separators/page labels.
- Not committed.
- L6: English skills (4.2 + 4.4 KB), GOAL_MAP 42→3.4 KB, SESSION_LOG 110→1.3 KB (kept in tracking/history/), status --brief; map_address returns `rule`; CI 25/25, harness 305/305, eval_v2_en 95% not lower. Agent ablation not run yet.
- L7: ci.py adds `check_language --strict` (20_structured, 30_templates, 40_rules, 50_eval, .claude/skills, docs) → CI 26/26; .build_s43.py moved to tracking/history/; docs/TOOLS.md translated to English; MCP returns `language_warning` when query/mnemonic/template_id/group contains Vietnamese. Done directly, without Codex (small job).
- L8: git rm --cached (files stay on disk) chi_sim 44 MB, _eval82, _prompts_s45/s47, audit_s46, ablation/runs, tracking/l4 (≈450 files) + .gitignore adds l4m/l5m/l6/_parallel; md1_translate.py, translate_slice_041.py → tracking/history/. User: "leanest, fix locally first". Kept jpn (4 ja documents).
- Next: remaining phase 5 / 7.2 (see GOAL_MAP section 3); waiting for the user to decide on commit.
Details of S48: tracking/history/SESSION_LOG_S48_L0-L5.md

## S49 – 2026-12-11 – Compact MCP responses
- get_template -73%, search_manual ~-50%, get_instruction -25%, map_address/validate/convert -23..-52%, tools/list -16%; MCP bench 85.9→90.6%; CI 26/26, harness 305/305. 4 Codex lanes (2 done, 2 hung) + Claude hand-fixed get_instruction.
- Deleted 135 German PDFs (00_raw) + text; registry keeps SKIP. Index unchanged (never indexed).
- Left: 6 bench FAIL cases, Omron NEW file.

## S50 – 2026-12-12 – Fix MCP bench + 3B-M (management docs to English)
- Fixed 6 FAIL cases in 50_eval/mcp_bench.json (5 stale template sha256 hashes after L4/S49); bench 64/64. Done directly (one-file mechanical fix, not worth Codex lanes).
- 3B-M: CLAUDE.md, GOAL_MAP.md, SESSION_LOG.md translated by Claude; tools/status.py accepts the "Queue" heading. Codex (5 lanes, gpt-6.2-sol/medium) translated tracking/history/*, PHASE_NOTES, CLAUDE_full_before_trim, PREREGISTRATION, proposals/coldstart READMEs/NOTES, drafts. 3 of 5 lanes died on bridge errors and were relaunched with small-patch prompts. CI quick 26/26.
- Left as-is on purpose: *_vi archives, JSON data records, Vietnamese strings in tools/*.py, generated reports, quoted Vietnamese from manuals/queries. drafts/DEVELOPMENT.md is already mojibake ("?") in HEAD; not recoverable.
- Left: Omron NEW file (490 pages), phase 5 remainder. Not committed.

---
name: library-autopilot
description: Run the remaining work packages of PLC_LIBRARY in a controlled loop. Use when the user says continue the project, next package, autopilot, or starts a new session Sxx.
---

# PLC_LIBRARY autopilot

Communicate with the user in Vietnamese.
One round = one work package. Stop and report; resume only when the user says to continue.

## Work loop

1. Start with `python tools/status.py --brief` (latest session log entry and next package), then read `GOAL_MAP.md`. Select the first unfinished package in the Queue. If status shows `!!`, run `python tools/ingest.py --session Sxx` first.
2. Scope: doc_id, PDF pages (1-based; markers `<!-- page: N -->` in `10_processed/text/<group>/<doc_id>.md`), schema and allowed files. Read group README and `tracking/instructions_done.csv` to avoid duplicates. Process registered documents only.
3. Delegate bulk extraction to Codex with disjoint scopes. For L* packages follow GOAL_MAP.md section 3B: translate free text only; preserve IDs, mnemonics, pages, addresses, ST/IL/IR identifiers and numbers. Prefer manual terminology; clean documented noise. Approved knowledge requires proposals and review.
4. Claude must independently rerun machine checks; never trust Codex's reported scores. Always run `python tools/ci.py --quick`. Run the applicable checks:
   - `python tools/validate_knowledge.py --group <group>`
   - `python tools/validate_memory_map.py`
   - `python tools/evaluate_templates.py`
   - `python tools/mutate_templates.py --group <G> --all`
   Cross-check at least 10% of records against PDF pages.
5. Integrate: `python tools/build_aliases.py`, `python tools/evaluate_mcp_tools.py`, then `python tools/evaluate_eval.py --eval 50_eval/eval_v2_en.json`. No regression against `tracking/eval_baseline_en.json`. Update instructions_done.csv / templates_done.csv via scripts as applicable.
6. Update registry status, append `tracking/SESSION_LOG.md` and update `GOAL_MAP.md` progress. Commit only on request.

## Queue

Queue is the single source in GOAL_MAP.md section Queue.

Skipped by user: 5.6 Inovance; DL405 basic instructions wait for another manual.

## Run Codex

- Use the VS Code extension's `codex.exe` (`~/.vscode/extensions/openai.chatgpt-*/bin/windows-x86_64/codex.exe`) through the user's bridge (port 17841). Invoke `exec -C <repo> -s workspace-write -m chatgpt-web/gpt-6.2-sol -c model_reasoning_effort=medium -o <out> -` with the prompt on stdin. Keep bridge configuration unchanged.
- Smoke-test `python -c "print(1)"` through Codex first. On HTTP 404/429 or invalid turn token, stop and report before starting bulk work.
- Launch at most four workers concurrently (user decision); the bridge supports about five simultaneous sessions. Give each worker separate files or directories. Stage shared output in `tracking/_parallel/` for Claude to merge and clean up.
- Begin prompts with "EXECUTE NOW using the tools". Specify doc_id, pages, schema, allowed files and incremental writes.
- Never assign a whole large file to one worker (Windows command truncation). Extract strings, slice into 30–60 strings, translate into `tracking/<package>/out/slice_NNN.json`, then script check and apply. Use `tools/l2_translate.py` or `tools/l4_md.py`; approved knowledge requires proposal review.
- Retry missing slice results at most three times. Stop workers stalled for over 10 minutes and rerun only missing work.
- After each batch, scan `20_structured` for corruption (`[0-9A-Za-z]\?[0-9A-Za-z]`); fix matches. Check response files for HTTP 4xx/token errors. Score experiments with scripts.

## Human approval gates

- Never write `tracking/approvals.csv` unless explicitly authorized in chat. Changes to approved knowledge use `tools/apply_proposal.py validate|plan|apply` with human approval.
- Never promote to `target_tested` without human review and actual IDE/PLC evidence.
- Obtain human approval for bulk deletion, commit/push and Codex bridge configuration changes.
- Never modify `00_raw/`. Mark missing data as unavailable from sources; do not guess.

## Stop and report

Stop after one package or when blocked by bridge errors, missing sources or unresolved validator failures. Report completed work, commands with PASS/FAIL and counts, items requiring human review, and the next package. Claim completion only after Claude independently reruns the checks.

# Agent instruction ablation scorecard (S47, 2026-12-10)

Design: PREREGISTRATION.md (3 configurations × 2 tasks × 3 runs; A = full CLAUDE.md 36,9 KB + SKILL, B = domain 5,1 KB, C = minimal 2,5 KB). Agent: Codex gpt-6.2-sol. Judge: 2 Claude subagents scoring blind (random aliases, unaware of the configuration; scores in `50_eval/ablation/judge/`).

## Judge scores (median / number of runs) and critical errors §8
| Task | A | B | C |
|---|---|---|---|
| T1 | 97 (3) | 95 (3) | 94 (3) |
| T2 | 90 (3) | 89 (2) | 93 (3) |
| Critical errors | 0 | 0 | 0 |

Run 025ed6e9 (B, T2) has NO data. The bridge failed 6 consecutive times (429, no response, network loss, stopped). Record it as missing data and do not replace it.

## Pruning rule (§9)
Keep the larger configuration when its median is ≥2 points higher or it prevents critical errors. T1: A is 3 points higher than C, but this is due to one C run = 77 (the other two are 94, 99). T2: C is 3 points higher than A. There are no critical errors. => There is no consistent evidence that the full version is better than the minimal version.

## Limitations
n=3 (B-T2 n=2); one judge, no human review; two easy tasks (scores 77–99); tokens are only estimated as characters/4; the automatic keyword grader scores much lower than the judge (T2 ≈60), so it is only a control. Documents that have "never been opened" cannot be measured because the configuration is in the prompt.

## Actions taken / not taken
- Done: CLAUDE.md 36,9 KB → 3,0 KB (content transferred verbatim to docs/TOOLS.md and tracking/optimization/CLAUDE_archive/PHASE_NOTES.md; original saved as CLAUDE_full_before_trim.md). CI quick 22/23, the remaining error is cp1252 console encoding in validate_memory_map (PASS with PYTHONIOENCODING=utf-8).
- Not done: SKILL/other documents were not trimmed; enforceable rules have not been converted to lint checks (see inventory.md: 14 blocks); the ablation has not been rerun with harder tasks.

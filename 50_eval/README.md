# 50_eval – PLC_LIBRARY test suite

`eval_v0.json` (phase 7.0, S18) contains 44 questions: 29 Vietnamese questions, 14 paraphrased questions. Divided into 5 groups: instruction 15, address 11, cross 8, manual 3, code 7.

## Question structure
| Field | Meaning |
|---|---|
| `question`, `answer` | Question and reference answer |
| `sources` | `doc_id` + PDF page (1-based) of the answer |
| `facts` | Required points. Each group lists equivalent wordings; points ≤ 3 characters must match whole words |
| `code` | For the code group: ST and/or Ladder required |
| `checks` | MCP calls simulating the questioner. `as=literal`: use the exact words of the question. `as=translated`: English keywords or mnemonic as the model would translate them |

## Run
```
python tools/evaluate_eval.py                      # check gold + retrieval → tracking/eval_last.json, compare with baseline
python tools/evaluate_eval.py --baseline --session Sxx   # write tracking/eval_baseline.json (only when finalizing a new milestone)
python tools/evaluate_eval.py --answers a.json     # score end-to-end answers {id: "text"}
```
- `literal` measures raw search capability. `assisted` passes if literal passes or the translated checks pass.
- End-to-end scoring includes: facts coverage, citation of source `doc_id`, presence of ST/Ladder (code group). This is coarse automated scoring; code questions still require human review of logic and safety.

## Rules
- Do not modify answers to "improve" scores. When changing the question set, increment `version` and record a new baseline with the reason in SESSION_LOG.
- New questions must have verifiable sources. The script rejects question sets containing nonexistent doc_id, pages, record IDs, or memory areas.

# Knowledge Issue Tracker (Phase 7.4)

`knowledge_issues.csv` stores issues from evals, agent notes, and audits. The Python standard-library CLI runs from the repository root. It does not edit knowledge data or write to `approvals.csv`.

Lifecycle: OPEN → PROPOSED (a proposal exists at `tracking/proposals/<issue_id>.json`) → APPROVED (the user's decision is recorded in `tracking/approvals.csv`) → APPLIED (after application and validation) → VERIFIED (the rerun eval passes and evidence is recorded in `--note`). OPEN/PROPOSED can move to REJECTED or WONTFIX. APPLIED can return to OPEN if the eval fails. Separate tools handle application and validation. Four historical S45b issues were imported as VERIFIED as requested, with their fixes recorded and no retroactive approval. Do not use this exception for new issues. VERIFIED in the issue tracker does not raise PLC verification to `target_tested`.

Columns: `issue_id,created,source,area,record,doc_id,pages,cause,severity,summary,evidence,suggested_fix,status,proposal,approval,verified_by,notes`. `doc_id` and `pages` come from the gold source or audit. Leave them blank for tool defects that have no PDF source. Pages are 1-based PDF page numbers, stored as `277`, `138-140`, or a comma-separated list. `notes` records classifications that require human review and the CLI status-transition history. Duplicate detection uses Unicode-normalized area, record, cause, and summary, with whitespace and letter case normalized. `check` validates the history if present, the proposal, and approval against the status. The CSV has no independent history for manual edits.

```text
python tools/knowledge_issues.py ingest-eval
python tools/knowledge_issues.py ingest-agent-notes tracking/_eval82/out/T1_issues.md
python tools/knowledge_issues.py ingest-findings path/to/findings.json
python tools/knowledge_issues.py list --status OPEN --cause retrieval --area search
python tools/knowledge_issues.py show KI-0014
python tools/knowledge_issues.py set-status KI-0014 PROPOSED
python tools/knowledge_issues.py report
python tools/knowledge_issues.py check
python tools/knowledge_issues.py --self-test
```

`ingest-findings` checks required fields, enums, `doc_id` in the registry, and page ranges before writing. Audit evidence must be checked verbatim by a person or audit workflow. `ingest-agent-notes` uses patterns to identify errors and missing data, so new wording requires manual review. `ingest-eval` reads both `eval_last`/baseline and E2E scores below 0.8. A low score does not by itself confirm that the knowledge is wrong. Run CSV-writing commands sequentially to prevent two processes from overwriting each other.

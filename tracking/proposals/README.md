# Knowledge Update Proposals (Phase 7.4)

Each issue has one proposal at `tracking/proposals/KI-xxxx.json`, following the schema
`20_structured/schemas/knowledge_proposal.schema.json` (Draft 2020-12).
`source.pages` is a pair of physical PDF pages `[first_page, last_page]`, numbered from 1.
The source must exist in the registry and have a page marker in the extracted Markdown.

## Workflow

1. The agent prepares a proposal, then runs `python tools/apply_proposal.py validate <file>` and
   `python tools/apply_proposal.py plan <issue_id|file>`. Both commands are read-only.
2. Move the issue to `PROPOSED` using `tools/knowledge_issues.py`.
3. **The user** reviews the diff and records the decision in `tracking/approvals.csv`
   (`issue_id,decision,approver,date,note`). The agent must not write approval rows. Keep the
   proposal unchanged after approval. Any change requires approval again. The CSV has no
   mechanism for verifying identity through a signature or proposal hash.
4. Move the issue to `APPROVED` using the issue-tracker tool after valid approval is recorded.
   Run `python tools/apply_proposal.py apply KI-xxxx --dry-run` to review the diff,
   then run `python tools/apply_proposal.py apply KI-xxxx`.
5. If all validators pass, the tool writes the audit log and prints the command to move the
   issue to `APPLIED`. Rerun the relevant eval and record its result before moving it to
   `VERIFIED`. If the eval still fails, move `APPLIED` back to `OPEN` using the issue-tracker workflow.

## JSON Operations

 - `set`: pointer to an existing value. `old` is required and must match exactly, and `value` must be present.
 - `remove_field`: pointer to an existing field or element. `old` is required and must match.
 - `add_alias`: for `20_structured/instructions/aliases_en.json`, the pointer is a new
   `/instruction_id`, and `value` contains `text`, `doc_id`, and `pages` matching `source`.
   For an existing alias array, the pointer ends with `/aliases/-` or `/aliases_en/-`, and
   `value` is a unique string. The target validator must allow this field.
 - `add_record`: an empty pointer `""` for a new JSON file in an existing group directory.
   `value` is a complete record with an ID matching the filename and no duplicate. It must
   pass the group schema.

Supports records for instructions, error_codes, memory_maps, aliases_en, crossref
instruction_equivalents, the `program.ladder.json` template, and `40_rules/rules.json`.
The validator group is determined from the path. Files without a matching validator are rejected.
Do not edit schemas, the registry, original sources, or paths outside the scope.
Do not promote `target_tested` with this tool. Use the Phase 7.4 evidence process.

## Audit Log and Rollback

Each apply operation has one shared `change_id` for all files in the transaction. Each file
has one CSV row. If multiple operations affect the same file, an empty `pointer` represents the entire file.
`old` and `new` are JSON snapshots (the value at the pointer, the `present` flag, SHA-256, and
the original UTF-8 bytes encoded as Base64). `null` means the file did not exist. `eval_result`
is left blank for entry after the eval. `validator_result=PASS` confirms only software/schema/source
checks and is not evidence that the program ran on a PLC.

`python tools/apply_proposal.py revert <change_id>` rolls back the entire transaction
if the current bytes still match the new snapshot and no later changes exist in the audit
log for those files. The tool writes a separate `REVERTED` transaction, preserves the history,
and restores the exact original bytes. The operator then updates the issue to the appropriate status.

If validation or audit logging fails, the tool restores files already written from temporary
copies. Apply/revert commands are locked across processes using the same tool. Do not run another
editing tool against the same files concurrently. Power loss or a forced process termination
mid-transaction has no automatic recovery mechanism.

## Testing

`python tools/apply_proposal.py --self-test` edits copies in a temporary directory only.
Fixtures in `tools/fixtures/proposals/` are for testing only. They are not pending proposals
and must not be applied to live data.

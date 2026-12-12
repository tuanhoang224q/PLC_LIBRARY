# PLC Verification Evidence

Verification levels are `source_checked` → `software_checked` → `target_tested`.
The `target_tested` level applies to the item and target recorded in the evidence. It does not
claim that other CPUs, firmware versions, or IDEs have also been tested.

## User-Generated Evidence

1. Select the instruction by its JSON `id` or `json_path` in
   `tracking/instructions_done.csv`. For a template, use its `template_id` in
   `tracking/templates_done.csv` or the Ladder IR JSON path.
2. Record the exact vendor, device series, and actual IDE/firmware version. For example:
   - CODESYS: create a project for the exact target, import the PLCopen XML, check the list of
     imported objects, and save the import result (`ide_import`). If you build the project,
     record the compile result separately (`ide_compile`).
   - GX Works3: create a project for the exact CPU, add the ST program to the project, check
     variable declarations, compile, and save the error/warning report.
   - Physical PLC: use a safety-controlled test setup supervised by a qualified person. Record
     the model, firmware, test conditions, results for each case, and logs/photos (`plc_run`).
   - Simulation: save the tool name and results (`simulator_run`). Simulation alone is
     insufficient for promotion. IDE import/compile evidence or a physical PLC run is required.
3. Create the directory `tracking/evidence/<evidence_id>/`. Copy logs, images, or the tested
   project into this directory. Artifact paths are relative to this directory.
   Calculate SHA-256, for example in PowerShell:

   ```powershell
   Get-FileHash -Algorithm SHA256 tracking/evidence/EV-0001/compile.log
   ```

4. Create `evidence.json` using the schema at
   `20_structured/schemas/evidence.schema.json`. See the
   [mock JSON example](_example/evidence.json). Record the actual tester, ISO date
   YYYY-MM-DD, steps performed, pass/fail results, and real artifact paths and hashes.
   The `_example` sample has `example=true` and is excluded from verification.
5. The user reviews the evidence and then runs the commands below. The tool checks structure,
   links, and hashes. The tester is responsible for confirming that the log/photos match the
   program that was tested. The agent must not create real evidence, approve it, or promote a level.

## CLI

```powershell
python tools/verification_levels.py evidence-validate EV-0001
python tools/verification_levels.py promote EV-0001 --dry-run
python tools/verification_levels.py promote EV-0001
python tools/verification_levels.py check
python tools/verification_levels.py report
python tools/verification_levels.py demote EV-0001 --reason "Bằng chứng bị thu hồi"
```

 - `evidence-validate` checks the schema, tester, subject, artifacts, and hashes,
   including failed or simulated evidence. Only `promote` evaluates promotion requirements.
 - `promote` rejects failed evidence, simulation-only evidence, mock samples, AI names,
   missing artifacts or incorrect hashes, and revoked evidence. Record `evidence=<id>` and
   `previous_verified=<previous level>` in the note column. Use only one active evidence item
   for each record. Re-running with the same ID makes no further changes.
 - `demote` accepts an evidence ID, restores the level from before promotion, and creates
   `revocation.json` with a reason. Revoked evidence cannot be reused.
 - `check` checks the full checklist, sources in the registry, page markers in extracted
   text, JSON, and test cases. The three conformance samples use `tools/evaluate_ladder.py`
   with the current checklist.
 - `report` writes `tracking/verification_report.json`. Totals count unique records.
   Vendor/family distributions for templates use the three main export profiles
   (FX3U, S7-1200, CODESYS Standard), so one template may appear multiple times.
   `target_tests` counts only the specific targets in the evidence. The previous level remains
   visible in the profile distribution. Vendor documentation alone does not count as a tested profile.
 - `--self-test` uses mock data in a temporary directory.

Do not edit the `verified` column manually. When the tested program changes,
the user must reassess the evidence and revoke it if it no longer applies.
Target verification does not replace the proposal approval workflow or the eval rerun
required by Phase 7.4.

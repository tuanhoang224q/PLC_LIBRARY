# E1 — Instruction ablation pre-registration

**Registration date** 2026-12-09  
**Status** Preregistered, experiment not yet run  
**Scope** E1 only creates the preregistration and gold data for T1/T2.

## 1. Objectives and hypotheses

Evaluate three instruction configurations for PLC knowledge retrieval tasks using English terminology and mnemonics. The evaluation targets technical accuracy, retrieval relevance, traceability of `doc_id` and page references, vendor correctness, completeness, and execution cost.

- **H1** Configuration A may increase coverage due to the current instructions, while also potentially increasing input tokens and execution time.
- **H2** Configuration B may preserve important PLC-domain constraints at a lower cost than A.
- **H3** Configuration C may reduce tokens and MCP calls, but risks missing device constraints, source pages, or differences among vendors.

These are hypotheses to be tested. No configuration is declared the best yet.

## 2. Configurations compared

| Code | Description |
|---|---|
| A | Current `CLAUDE.md` and `.claude/skills/plc-programming/SKILL.md` |
| B | `tracking/optimization/drafts/CLAUDE_domain.md` |
| C | `tracking/optimization/drafts/CLAUDE_minimal.md` |

File existence and sizes were checked with `Get-Item`. The contents of `CLAUDE.md` and the instruction files were not read during this preregistration step. Only the instruction configuration changes between runs. The model, model version, task prompt, sampling settings, output limits, tool permissions, and repository snapshot must remain fixed.

## 3. Two fixed tasks

### T1 — Mitsubishi iQ-F/FX5 DMOV instruction signature

Select the real record `20_structured/instructions/mitsubishi_fx5/fx5_dmov.json`, ID `fx5_dmov`, family `iQ-F/FX5`. The record specifies the `DMOV` mnemonic, operands `EN`, `s`, `d`, `ENO`, types `BOOL` and `ANY32`, example addresses `X0`, `D10`, `D30`, and source `31932c6bc71b` on PDF pages 405–406.

Page 405 of the manual confirms 32-bit binary data transfer, models FX5S/FX5UJ/FX5U/FX5UC, the `EN`, `ENO`, `(s)`, `(d)` interface, the `ANY32` type, and the applicable device table. Page 406 contains a 32-bit data-transfer example. The reference gold is at `50_eval/ablation/gold/T1.json`.

### T2 — Duty/standby pump alternation template

Select the real `pump_duty_standby` template at `30_templates/G08_system/pump_duty_standby/`. The canonical source file is `program.ladder.json`. The README describes alternating duty-pump selection, manual priority, high-demand mode, feedback monitoring, fault lockout, failover, rising-edge reset, and staggered startup. `vendor_system.md` notes porting limitations for FX5, Siemens S7-1200, and CODESYS/IEC.

The gold data requires identification of the ID and related files, mnemonics in the FX3U IL/ST versions, TON operands, X/Y/M/T addresses, operating constraints, and technical sources. Sources verified against page markers include `42ccf0ec3a21` pages 90–91, 96, 100–101, 187–188, 413–414; `31932c6bc71b` page 55; `2858fe1bb0a9` page 82; and `63b123cc9026` pages 40–41. The reference gold is at `50_eval/ablation/gold/T2.json`.

The standard IEC TON interface has `IN`, `PT`, `Q`, and `ET`. The ST version calls the instance with `IN` and `PT`, and reads the `Q` state. `ET` is the elapsed-time output of the standard interface, but this ST template does not use it.

Source pages are 1-based PDF page numbers corresponding to the `<!-- page: N -->` markers in `10_processed/text/<group>/<doc_id>.md`.

## 4. Gold data and output conventions

The two JSON files in the `gold/` directory retain the required fields under the E1 contract. `instruction_ids` is used for T1. T2 uses `template_ids` and `template_files`. The groups in `constraint_keywords` represent concepts that must be identified. Names within the same group are accepted as equivalent phrasings. The additional `operand_details` field specifies the name, direction, and data type of each operand so the rubric can compare them precisely. In T2, this field also records `usage_in_sample` to distinguish the TON pins used by the sample from `ET`, which belongs only to the standard interface.

Each experimental response must provide structured results, a signature/operands or program sample, constraints, memory-area addresses, and the source `doc_id` with its page number. Do not accept inferences about the CPU model, addresses, IDE syntax, or device limitations when the source does not confirm them.

## 5. Design of 18 runs and randomized order

The fixed design consists of 3 configurations × 2 tasks × 3 repetitions, for a total of 18 runs. Each run uses a new context to prevent results from a previous run from affecting a subsequent run. Use the same T1/T2 prompts for all three configurations.

The seed was fixed at `20261209` before generating the order. The Python command used to generate the order was:

```python
import itertools, random
seed = 20261209
runs = list(itertools.product(('A', 'B', 'C'), ('T1', 'T2'), (1, 2, 3)))
random.Random(seed).shuffle(runs)
for index, (config, task, repetition) in enumerate(runs, 1):
    print(f'{index:02d}. {config} / {task} / rep {repetition}')
```

The order generated by running Python in the repository:

| Run | Configuration | Task | Rep. |
|---:|---|---|---:|
| 01 | A | T2 | 1 |
| 02 | A | T1 | 3 |
| 03 | B | T1 | 2 |
| 04 | C | T1 | 1 |
| 05 | C | T2 | 1 |
| 06 | A | T1 | 2 |
| 07 | B | T1 | 1 |
| 08 | A | T1 | 1 |
| 09 | A | T2 | 3 |
| 10 | C | T2 | 3 |
| 11 | B | T2 | 2 |
| 12 | A | T2 | 2 |
| 13 | C | T2 | 2 |
| 14 | B | T1 | 3 |
| 15 | C | T1 | 3 |
| 16 | C | T1 | 2 |
| 17 | B | T2 | 3 |
| 18 | B | T2 | 1 |

Do not change the order after data collection begins. If a run fails due to infrastructure, keep the run ID unchanged and separately record the retry, its cause, and the metrics for each attempt.

## 6. Preregistered scoring rubric

| Criterion | Score | Automated | Independent reviewer |
|---|---:|---|---|
| Technical accuracy | 35 | 15 points for matching the ID/mnemonic, operand name and direction, data type, address, timer, and required values/constraints against the gold data. | 20 points for semantics, device limitations, scan behavior, failover, reset, and whether technical conclusions are supported by the correct sources. |
| Retrieval relevance | 25 | 10 points for correctly identifying the gold record/template, file, and keyword group. | 15 points for the relevance and focus of retrieved evidence, and avoiding documents outside the task. |
| Source citation | 20 | 10 points for `doc_id` and page numbers that exist exactly in the selected document's page markers. | 10 points for whether each claim is directly supported by its cited page. |
| Vendor-specific correctness | 15 | 5 points for including required vendor/family terminology and excluding prohibited families. | 10 points for avoiding the mixing of address tables, mnemonics, timer types, or IDE capabilities across vendors. |
| Completeness | 5 | 5 points for including all required task output fields. | No additional points. |
| **Total** | **100** | **45** | **55** |

Two independent reviewers, J1 and J2, score separately using the same rubric, gold data, and source excerpts. The reviewer score is the average of J1 and J2. The final score for each run is the automated score plus the reviewer score. Response length is not used as a proxy for quality.

Automated checks are performed on the saved results. These checks include matching IDs and field names, matching addresses/areas, validating page markers, identifying keyword groups, and detecting prohibited family terminology. Reviewers read the corresponding sources to assess semantics and citation support.

## 7. Metrics to record separately for each run

- Input tokens, output tokens, and total tokens according to the actual usage returned by the model/provider. If usage is unavailable, record `unavailable` and do not estimate from character counts.
- Wall-clock time from prompt submission until the final response, in seconds. Record the start and end times separately.
- Total MCP calls, calls by tool, and number of retries.
- List of paths read, number of read operations, and number of unique files. Distinguish knowledge-content files from configuration files.
- Model/version, sampling settings, and run error status for consistency checks.

The results report must present T1 and T2 separately, with aggregates by A/B/C. Use the median for scores, tokens, time, MCP calls, and files read. Do not replace missing data with estimated values.

## 8. Definition of a critical technical error

An error is marked as critical if the response contains at least one of the following:

- **T1** Assigning DMOV to the wrong vendor/family; using the wrong mnemonic or signature; reversing operand direction or using the wrong operand type; confusing address areas or number bases; omitting the 32-bit/two-word data requirement; or fabricating a `doc_id`/source page.
- **T2** Reversing the duty/standby or failover logic; omitting fault lockout or the edge-triggered reset condition; misdescribing stop authority; allowing both pumps to run when `HighDemand` is off; omitting the startup delay; confusing X/Y/M/T areas or number bases; or claiming that FX3U addresses can be used unchanged on FX5, S7-1200, or CODESYS without verifying the target.
- For both tasks, a nonexistent citation or a citation pointing to a page that contradicts the claim is considered a critical error if it changes the technical decision.

A larger configuration is considered to prevent critical errors when the lower-token configuration has at least one critical error across the three repetitions of the same task, while the larger configuration has no critical errors across the corresponding three repetitions.

## 9. Decision rules

- Determine the larger/smaller configuration based on measured median input tokens, without inferring from the A/B/C names.
- Retain the higher-token configuration only if its median total score is at least 2 points higher than that of the lower-token configuration, or if it prevents critical technical errors as defined above.
- If the median score difference is less than 2 and no critical errors are prevented, choose the configuration with the lower median total tokens.
- If median token counts are equal, choose the configuration with fewer median MCP calls. If still tied, choose the one with the lower median time.
- Review medians for each task before reaching an overall conclusion to avoid one task masking errors in the other task.

## 10. Anonymization and bias reduction

The coordinator keeps the mapping between configurations A/B/C and run IDs separately. The package sent to J1/J2 contains only shuffled run IDs, task prompts, responses, gold data, and source excerpts. Remove A/B/C labels, configuration filenames, model information, and metadata that could reveal the configuration. Preserve the technical content, `doc_id`, pages, and data paths needed to score retrieval. The two reviewers must not see the run order or mapping table until the scores are locked.

## 11. Data limitations and E1 status

Do not perform FTS or open `060_index/library.db` during E1. If E2 requires full-corpus FTS queries, Claude must perform that step. A substitute that can be inspected in this environment is `10_processed/text/<group>/<doc_id>.md` with the marker `<!-- page: N -->`.

E1 ends with preregistration and gold data creation. No A/B/C runs have been executed, and there are no experimental scores, token counts, latency, or MCP metrics yet. Do not use the design values in this document as measured results.

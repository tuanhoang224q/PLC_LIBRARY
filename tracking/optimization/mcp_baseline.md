# MCP baseline

- Tag: `baseline`
- Generated: `2026-12-12T08:28:11+07:00`
- Python: `3.14.0`
- Benchmark cases: 64
- Passed: 64  | Failed: 0  | DB skipped: 0  | Errors: 0
- Accuracy: 100.0% (SKIP_DB excluded)
- Tokenizer: chars/4 estimate
- Latency is direct imported-function execution. It excludes JSON-RPC stdio and client transport overhead.

## Results by tool

| Tool | Calls | Pass | Fail | DB skip | Accuracy | Bytes median / p90 / max | Tokens median / p90 / max | Latency ms median / p90 / max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `convert_ladder` | 5 | 5 | 0 | 0 | 100.0% | 1155 / 10822 / 10822 | 286.75 / 2703.5 / 2703.5 | 42.873 / 43.515 / 43.515 |
| `get_error_code` | 4 | 4 | 0 | 0 | 100.0% | 2293.0 / 2329 / 2329 | 571.25 / 581.25 / 581.25 | 1.009 / 1.103 / 1.103 |
| `get_instruction` | 20 | 20 | 0 | 0 | 100.0% | 1968.5 / 4276 / 11938 | 491.875 / 1069.0 / 2957.0 | 8.78 / 26.234 / 34.752 |
| `get_template` | 13 | 13 | 0 | 0 | 100.0% | 2778 / 10530 / 22198 | 694.5 / 2632.5 / 5544.75 | 2.993 / 7.965 / 26.073 |
| `list_sources` | 1 | 1 | 0 | 0 | 100.0% | 2616 / 2616 / 2616 | 654.0 / 654.0 / 654.0 | 8.706 / 8.706 / 8.706 |
| `map_address` | 13 | 13 | 0 | 0 | 100.0% | 3604 / 3913 / 3973 | 901.0 / 978.25 / 987.5 | 0.131 / 0.166 / 0.185 |
| `search_manual` | 4 | 4 | 0 | 0 | 100.0% | 7921.0 / 9335 / 9335 | 1934.75 / 2303.75 / 2303.75 | 3.146 / 3.565 / 3.565 |
| `validate_code` | 4 | 4 | 0 | 0 | 100.0% | 408.0 / 1115 / 1115 | 102.0 / 278.75 / 278.75 | 21.748 / 45.965 / 45.965 |

## Database-dependent coverage

- `search_manual`: 0 SKIP_DB calls.
- Median JSON response size: 7921.0 bytes. Median latency: 3.146 ms.
- FTS result correctness remains unmeasured until Claude can run the calls with `60_index/library.db` accessible.
- JSON database-error responses contribute bytes, characters, token estimates and latency. Raised database exceptions contribute latency only.

## Top 10 calls by JSON size

| Case | Tool | Status | Bytes | Chars | chars/4 estimate | Median ms |
|---|---|---|---:|---:|---:|---:|
| `template_all` | `get_template` | PASS | 22198 | 22179 | 5544.75 | 3.284 |
| `s7pid_pid_compact_full` | `get_instruction` | PASS | 11938 | 11828 | 2957.0 | 9.783 |
| `convert_all` | `convert_ladder` | PASS | 10822 | 10814 | 2703.5 | 43.09 |
| `template_plcopen_xml` | `get_template` | PASS | 10530 | 10530 | 2632.5 | 2.867 |
| `fts_DMOV` | `search_manual` | PASS | 9335 | 9215 | 2303.75 | 3.548 |
| `convert_plcopen_xml` | `convert_ladder` | PASS | 8981 | 8981 | 2245.25 | 42.873 |
| `fts_PID_Compact` | `search_manual` | PASS | 8608 | 8344 | 2086.0 | 3.565 |
| `fts_DRVA` | `search_manual` | PASS | 7234 | 7134 | 1783.5 | 2.744 |
| `template_ladder_ir` | `get_template` | PASS | 6327 | 6327 | 1581.75 | 2.848 |
| `template_readme` | `get_template` | PASS | 5826 | 5815 | 1453.75 | 2.993 |

## Largest repeated JSON fields

| Field path | Cumulative bytes in measured calls |
|---|---:|
| `$.results` | 120493 |
| `$.files` | 42831 |
| `$.results[].sources` | 41001 |
| `$.outputs` | 20717 |
| `$.outputs.plcopen_xml` | 17236 |
| `$.template` | 17074 |
| `$.files.plcopen_xml` | 16782 |
| `$.outputs.plcopen_xml.text` | 16782 |
| `$.results[].snippet` | 12544 |
| `$.files.ladder_ir` | 8380 |

## Repeated metadata

- Repeated metadata occurrences across measured calls: 329.

| Case | Key | Repeated value | Count |
|---|---|---|---:|
| `s71200_ton_full` | `doc_id` | `2858fe1bb0a9` | 2 |
| `s71200_ton_full` | `path` | `00_raw/03_SIEMENS/S7_1200_System_Manual.pdf` | 2 |
| `s71200_ton_compact` | `doc_id` | `2858fe1bb0a9` | 2 |
| `s71200_ton_compact` | `path` | `00_raw/03_SIEMENS/S7_1200_System_Manual.pdf` | 2 |
| `panasonic_fp0r_alt_full` | `doc_id` | `cf83f16babc5` | 2 |
| `panasonic_fp0r_alt_full` | `path` | `00_raw/09_PANASONIC/mn_fp0r_cpu_programming_pid_en_7021453eb747.pdf` | 2 |
| `panasonic_fp0r_alt_compact` | `doc_id` | `cf83f16babc5` | 2 |
| `panasonic_fp0r_alt_compact` | `path` | `00_raw/09_PANASONIC/mn_fp0r_cpu_programming_pid_en_7021453eb747.pdf` | 2 |
| `ad_dl405_absbin_full` | `doc_id` | `a2e86730511d` | 2 |
| `ad_dl405_absbin_full` | `path` | `00_raw/14_AUTOMATIONDIRECT/dl405_ibox_s_1f1dbdcad115.pdf` | 2 |
| `ad_dl405_absbin_compact` | `doc_id` | `a2e86730511d` | 2 |
| `ad_dl405_absbin_compact` | `path` | `00_raw/14_AUTOMATIONDIRECT/dl405_ibox_s_1f1dbdcad115.pdf` | 2 |
| `query_fx5_dmov` | `doc_id` | `31932c6bc71b` | 4 |
| `query_fx5_dmov` | `path` | `00_raw/02_MITSUBISHI/jy997d55801ac_0481a6a06093.pdf` | 4 |
| `query_s71200_ton` | `doc_id` | `2858fe1bb0a9` | 5 |
| `query_s71200_ton` | `path` | `00_raw/03_SIEMENS/S7_1200_System_Manual.pdf` | 5 |
| `query_omron_cp1e_mov` | `doc_id` | `a06e9257be1d` | 8 |
| `query_omron_cp1e_mov` | `path` | `00_raw/04_OMRON/CP1E_Instructions_W483.pdf` | 8 |
| `query_panasonic_fp0r_alt` | `doc_id` | `cf83f16babc5` | 2 |
| `query_panasonic_fp0r_alt` | `path` | `00_raw/09_PANASONIC/mn_fp0r_cpu_programming_pid_en_7021453eb747.pdf` | 2 |

## Baseline analysis

- Largest measured response: `template_all` from `get_template` at 22198 bytes. Inspect its top fields above to identify the dominant payload.
- Full instruction records can repeat source metadata, JSON paths, aliases and the global note across results. Compact instruction mode should be the first retrieval step.
- `get_template` and `convert_ladder` can return several large code representations in one response. Requesting one format or target at a time limits payload growth.
- `list_sources` includes a long coverage-gap narrative. Split coverage counts from detailed gap descriptions.
- `search_manual` database failures are marked SKIP_DB and excluded from accuracy. JSON error responses contribute size and latency, while raised exceptions contribute latency only. Run FTS after the database is accessible.

## Progressive disclosure proposals

- `get_instruction` — Default to `full=false`. Add `fields` to select `semantics`, `operands`, `examples`, `constraints`, `sources`; use `section` or `detail_id` for detailed mnemonic information. Always retain `id`, `doc_id`, `page_start`, `page_end`.
- `map_address` — Return `address`, `map_id`, `region.prefix`, `value`, `doc_id` and pages by default. Add `include_region_detail=false` and `fields` to retrieve only the start/end range, radix or notes as needed.
- `get_error_code` — Return the code, family/block, short description and source first. Add `fields` or `include_bit_components` to expand ErrorBits explanations; retain doc_id and pages at every level.
- `list_sources` — Return only data groups, record counts, memory maps and index status by default. Move the lengthy `not_covered_yet` section behind `include_gaps=true`, with optional filtering by `section` or `family`.
- `search_manual` — Once the database is accessible, keep the default `limit` small and add `snippet_chars`, `fields`, `offset` or `cursor`. Return doc_id/pages first and allow a follow-up call for a longer snippet from one result.
- `get_template` — Return summaries only for searches. For details, request one format via `formats` at a time or add `fields` for metadata. Avoid returning multiple code artifacts by default; support `section` for variables, assumptions, sources and tests.
- `validate_code` — Return summary fields `valid`, `ok` and error/lint/test counts first. Add `include` with `errors`, `lint`, `tests`, `diagnostics` and `max_findings`; retrieve details only on errors or request.
- `convert_ladder` — Require explicit `targets` and return only selected formats. Add `include_bindings` and `include_warnings`; provide metadata/filenames first and code in a separate call when needed.

## Measurement notes

- JSON size is measured from compact UTF-8 JSON serialization of the direct tool result.
- `chars/4` is a rough token estimate, not a tokenizer count. `tiktoken` is used for cl100k only when installed.
- Each tool call is executed three times. Latency is the median of those three direct function calls.
- Accuracy is the percentage of PASS among PASS and FAIL cases. SKIP_DB and ERROR are reported separately.
- The FX5 address-map case intentionally expects the repository's current unsupported-family response.

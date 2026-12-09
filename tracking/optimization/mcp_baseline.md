# MCP baseline

- Tag: `pre-optimization`
- Generated: `2026-12-09T22:44:33+07:00`
- Python: `3.15.2`
- Benchmark cases: 64
- Passed: 60  | Failed: 0  | DB skipped: 4  | Errors: 0
- Accuracy: 100.0% (SKIP_DB excluded)
- Tokenizer: chars/4 estimate
- Latency is direct imported-function execution. It excludes JSON-RPC stdio and client transport overhead.

## Results by tool

| Tool | Calls | Pass | Fail | DB skip | Accuracy | Bytes median / p90 / max | Tokens median / p90 / max | Latency ms median / p90 / max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `convert_ladder` | 5 | 5 | 0 | 0 | 100.0% | 1461 / 11034 / 11034 | 318.25 / 2699.25 / 2699.25 | 87.685 / 89.02 / 89.02 |
| `get_error_code` | 4 | 4 | 0 | 0 | 100.0% | 2300.0 / 2317 / 2317 | 540.25 / 549.0 / 549.0 | 2.103 / 2.201 / 2.201 |
| `get_instruction` | 20 | 20 | 0 | 0 | 100.0% | 2127.0 / 4419 / 12729 | 505.75 / 1035.75 / 2852.5 | 16.281 / 40.908 / 67.01 |
| `get_template` | 13 | 13 | 0 | 0 | 100.0% | 5798 / 10574 / 22174 | 1274.0 / 2585.5 / 5269.25 | 6.305 / 17.815 / 46.362 |
| `list_sources` | 1 | 1 | 0 | 0 | 100.0% | 6028 / 6028 / 6028 | 1448.0 / 1448.0 / 1448.0 | 19.02 / 19.02 / 19.02 |
| `map_address` | 13 | 13 | 0 | 0 | 100.0% | 4817 / 8408 / 11926 | 1093.25 / 2084.5 / 2962.75 | 0.22 / 0.288 / 0.288 |
| `search_manual` | 4 | 0 | 0 | 4 | — | 295.0 / 295 / 295 | 66.0 / 66.0 / 66.0 | 1456.235 / 1471.485 / 1471.485 |
| `validate_code` | 4 | 4 | 0 | 0 | 100.0% | 822.5 / 1464 / 1464 | 180.75 / 324.0 / 324.0 | 42.371 / 99.3 / 99.3 |

## Database-dependent coverage

- `search_manual`: 4 SKIP_DB calls.
- Median JSON response size: 295.0 bytes. Median latency: 1456.235 ms.
- FTS result correctness remains unmeasured until Claude can run the calls with `60_index/library.db` accessible.
- JSON database-error responses contribute bytes, characters, token estimates and latency. Raised database exceptions contribute latency only.

## Top 10 calls by JSON size

| Case | Tool | Status | Bytes | Chars | chars/4 estimate | Median ms |
|---|---|---|---:|---:|---:|---:|
| `template_all` | `get_template` | PASS | 22174 | 21077 | 5269.25 | 6.102 |
| `s7pid_pid_compact_full` | `get_instruction` | PASS | 12729 | 11410 | 2852.5 | 15.664 |
| `map_FP0R_DT100` | `map_address` | PASS | 11926 | 11851 | 2962.75 | 0.048 |
| `convert_all` | `convert_ladder` | PASS | 11034 | 10797 | 2699.25 | 89.02 |
| `template_plcopen_xml` | `get_template` | PASS | 10574 | 10342 | 2585.5 | 6.433 |
| `template_default` | `get_template` | PASS | 10448 | 9532 | 2383.0 | 6.083 |
| `convert_plcopen_xml` | `convert_ladder` | PASS | 9236 | 9151 | 2287.75 | 87.685 |
| `map_FP0R_R10F` | `map_address` | PASS | 8408 | 8338 | 2084.5 | 0.052 |
| `map_CP1L_D200` | `map_address` | PASS | 7940 | 7851 | 1962.75 | 0.036 |
| `template_search_axis_jog_manual` | `get_template` | PASS | 7051 | 6861 | 1715.25 | 17.815 |

## Largest repeated JSON fields

| Field path | Cumulative bytes in measured calls |
|---|---:|
| `$.results` | 137553 |
| `$.results[].sources` | 58103 |
| `$.files` | 50582 |
| `$.outputs` | 20861 |
| `$.results[].verification` | 19930 |
| `$.outputs.plcopen_xml` | 17230 |
| `$.template` | 17102 |
| `$.files.plcopen_xml` | 16782 |
| `$.outputs.plcopen_xml.text` | 16782 |
| `$.results[].verification.limitations` | 15743 |

## Repeated metadata

- Repeated metadata occurrences across measured calls: 395.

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

- Largest measured response: `template_all` from `get_template` at 22174 bytes. Inspect its top fields above to identify the dominant payload.
- Full instruction records can repeat source metadata, JSON paths, aliases and the global note across results. Compact instruction mode should be the first retrieval step.
- `get_template` and `convert_ladder` can return several large code representations in one response. Requesting one format or target at a time limits payload growth.
- `list_sources` includes a long coverage-gap narrative. Split coverage counts from detailed gap descriptions.
- `search_manual` database failures are marked SKIP_DB and excluded from accuracy. JSON error responses contribute size and latency, while raised exceptions contribute latency only. Run FTS after the database is accessible.

## Progressive disclosure proposals

- `get_instruction` — Mặc định `full=false`. Bổ sung `fields` để chọn `semantics`, `operands`, `examples`, `constraints`, `sources`; `section` hoặc `detail_id` để lấy phần sâu của một mnemonic. Luôn giữ `id`, `doc_id`, `page_start`, `page_end`.
- `map_address` — Mặc định trả `address`, `map_id`, `region.prefix`, `value`, `doc_id` và trang. Thêm `include_region_detail=false` và `fields` để chỉ lấy dải start/end, radix hoặc ghi chú khi cần.
- `get_error_code` — Trả mã, family/block, mô tả ngắn và nguồn trước. Thêm `fields` hoặc `include_bit_components` để mở rộng diễn giải ErrorBits; giữ doc_id và trang trong mọi mức.
- `list_sources` — Mặc định chỉ trả nhóm dữ liệu, số bản ghi, memory map và trạng thái index. Đưa phần `not_covered_yet` dài sang `include_gaps=true`, có thể lọc bằng `section` hoặc `family`.
- `search_manual` — Sau khi DB truy cập được, giữ `limit` nhỏ mặc định và thêm `snippet_chars`, `fields`, `offset` hoặc `cursor`. Trả doc_id/trang trước, cho phép gọi lại một kết quả để lấy snippet dài hơn.
- `get_template` — Tìm kiếm chỉ trả summary. Khi lấy chi tiết, yêu cầu một `formats` mỗi lần hoặc thêm `fields` cho metadata. Không mặc định trả nhiều nội dung code cùng lúc; hỗ trợ `section` cho variables, assumptions, sources và tests.
- `validate_code` — Trả summary `valid`, `ok`, số lỗi/lint/test trước. Thêm `include` với `errors`, `lint`, `tests`, `diagnostics` và `max_findings`; chỉ lấy chi tiết khi có lỗi hoặc được yêu cầu.
- `convert_ladder` — Yêu cầu `targets` tường minh và chỉ trả định dạng được chọn. Thêm `include_bindings` và `include_warnings`; cung cấp metadata/filename trước, nội dung code trong lần gọi riêng nếu caller cần.

## Measurement notes

- JSON size is measured from compact UTF-8 JSON serialization of the direct tool result.
- `chars/4` is a rough token estimate, not a tokenizer count. `tiktoken` is used for cl100k only when installed.
- Each tool call is executed three times. Latency is the median of those three direct function calls.
- Accuracy is the percentage of PASS among PASS and FAIL cases. SKIP_DB and ERROR are reported separately.
- The FX5 address-map case intentionally expects the repository's current unsupported-family response.
